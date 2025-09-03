import ast
import re
from typing import List, Dict, Optional, Set
from pathlib import Path
from .any_file_reader import AnyFileReader, FileSearchResult, SearchMatch


class PythonFileReader(AnyFileReader):
    """Specialized file reader for Python files with syntax awareness."""
    
    def __init__(self, max_file_size: int = 100 * 1024 * 1024):
        super().__init__(max_file_size)
        self.python_keywords = {
            'False', 'None', 'True', 'and', 'as', 'assert', 'async', 'await',
            'break', 'class', 'continue', 'def', 'del', 'elif', 'else', 'except',
            'finally', 'for', 'from', 'global', 'if', 'import', 'in', 'is',
            'lambda', 'nonlocal', 'not', 'or', 'pass', 'raise', 'return',
            'try', 'while', 'with', 'yield'
        }
    
    def extract_python_elements(self, content: str) -> Dict[str, List[str]]:
        """Extract Python code elements like functions, classes, imports."""
        elements = {
            'functions': [],
            'classes': [],
            'imports': [],
            'variables': [],
            'decorators': []
        }
        
        try:
            tree = ast.parse(content)
            
            for node in ast.walk(tree):
                if isinstance(node, ast.FunctionDef):
                    elements['functions'].append(node.name)
                elif isinstance(node, ast.ClassDef):
                    elements['classes'].append(node.name)
                elif isinstance(node, ast.Import):
                    for alias in node.names:
                        elements['imports'].append(alias.name)
                elif isinstance(node, ast.ImportFrom):
                    if node.module:
                        elements['imports'].append(node.module)
                    for alias in node.names:
                        elements['imports'].append(alias.name)
                elif isinstance(node, ast.Assign):
                    for target in node.targets:
                        if isinstance(target, ast.Name):
                            elements['variables'].append(target.id)
        
        except SyntaxError:
            # If parsing fails, fall back to regex patterns
            self._extract_with_regex(content, elements)
        
        return elements
    
    def _extract_with_regex(self, content: str, elements: Dict[str, List[str]]):
        """Fallback extraction using regex patterns."""
        # Function definitions
        func_pattern = r'^\s*def\s+([a-zA-Z_][a-zA-Z0-9_]*)\s*\('
        elements['functions'].extend(re.findall(func_pattern, content, re.MULTILINE))
        
        # Class definitions
        class_pattern = r'^\s*class\s+([a-zA-Z_][a-zA-Z0-9_]*)\s*[\(:]'
        elements['classes'].extend(re.findall(class_pattern, content, re.MULTILINE))
        
        # Import statements
        import_pattern = r'^\s*(?:from\s+([a-zA-Z_][a-zA-Z0-9_.]*)\s+)?import\s+([a-zA-Z_][a-zA-Z0-9_.,\s]*)'
        imports = re.findall(import_pattern, content, re.MULTILINE)
        for from_module, import_names in imports:
            if from_module:
                elements['imports'].append(from_module)
            # Split comma-separated imports
            for name in import_names.split(','):
                clean_name = name.strip().split(' as ')[0].strip()
                if clean_name:
                    elements['imports'].append(clean_name)
        
        # Decorators
        decorator_pattern = r'^\s*@([a-zA-Z_][a-zA-Z0-9_.]*)'  
        elements['decorators'].extend(re.findall(decorator_pattern, content, re.MULTILINE))
    
    async def search_python_elements(self, file_path: str, element_type: str, 
                                   search_term: str, case_sensitive: bool = False) -> FileSearchResult:
        """Search for specific Python elements (functions, classes, etc.)."""
        try:
            content, encoding = await self.read_file_content(file_path)
            elements = self.extract_python_elements(content)
            
            matches = []
            lines = content.split('\n')
            
            # Search in the specified element type
            if element_type in elements:
                target_elements = elements[element_type]
                
                # Create pattern for searching
                if case_sensitive:
                    pattern = re.compile(re.escape(search_term))
                else:
                    pattern = re.compile(re.escape(search_term), re.IGNORECASE)
                
                # Find matching elements
                matching_elements = [elem for elem in target_elements if pattern.search(elem)]
                
                # Find line numbers for matching elements
                for element_name in matching_elements:
                    for line_num, line in enumerate(lines, 1):
                        if element_type == 'functions' and f'def {element_name}' in line:
                            match = SearchMatch(
                                line_number=line_num,
                                line_content=line.strip(),
                                match_start=line.find(element_name),
                                match_end=line.find(element_name) + len(element_name),
                                file_path=file_path
                            )
                            matches.append(match)
                        elif element_type == 'classes' and f'class {element_name}' in line:
                            match = SearchMatch(
                                line_number=line_num,
                                line_content=line.strip(),
                                match_start=line.find(element_name),
                                match_end=line.find(element_name) + len(element_name),
                                file_path=file_path
                            )
                            matches.append(match)
                        elif element_type == 'imports' and element_name in line and ('import' in line):
                            match = SearchMatch(
                                line_number=line_num,
                                line_content=line.strip(),
                                match_start=line.find(element_name),
                                match_end=line.find(element_name) + len(element_name),
                                file_path=file_path
                            )
                            matches.append(match)
            
            file_size = Path(file_path).stat().st_size
            
            return FileSearchResult(
                file_path=file_path,
                matches=matches,
                total_matches=len(matches),
                file_size=file_size,
                encoding=encoding
            )
            
        except Exception as e:
            return FileSearchResult(
                file_path=file_path,
                matches=[],
                total_matches=0,
                file_size=0,
                encoding='unknown',
                error=str(e)
            )
    
    def get_function_signature(self, content: str, function_name: str) -> Optional[str]:
        """Extract function signature for a given function name."""
        try:
            tree = ast.parse(content)
            
            for node in ast.walk(tree):
                if isinstance(node, ast.FunctionDef) and node.name == function_name:
                    # Reconstruct function signature
                    args = []
                    for arg in node.args.args:
                        args.append(arg.arg)
                    
                    # Add default arguments
                    defaults = node.args.defaults
                    if defaults:
                        num_defaults = len(defaults)
                        for i, default in enumerate(defaults):
                            arg_index = len(args) - num_defaults + i
                            if arg_index < len(args):
                                args[arg_index] += f"={ast.unparse(default)}"
                    
                    signature = f"def {function_name}({', '.join(args)})"
                    return signature
        
        except Exception:
            # Fallback to regex
            pattern = rf'^\s*def\s+{re.escape(function_name)}\s*\([^)]*\)\s*:'
            match = re.search(pattern, content, re.MULTILINE)
            if match:
                return match.group(0).strip()
        
        return None
    
    def is_python_file(self, file_path: str) -> bool:
        """Check if file is a Python file."""
        path = Path(file_path)
        return path.suffix.lower() in ['.py', '.pyw', '.pyi']
    
    async def search_with_context(self, file_path: str, pattern: str,
                                context_lines: int = 3, case_sensitive: bool = False) -> FileSearchResult:
        """Search with additional context lines around matches."""
        try:
            content, encoding = await self.read_file_content(file_path)
            
            # Compile regex pattern
            flags = 0 if case_sensitive else re.IGNORECASE
            regex_pattern = re.compile(pattern, flags)
            
            matches = []
            lines = content.split('\n')
            
            for line_num, line in enumerate(lines, 1):
                for match in regex_pattern.finditer(line):
                    # Get context lines
                    start_line = max(0, line_num - context_lines - 1)
                    end_line = min(len(lines), line_num + context_lines)
                    
                    context = '\n'.join(lines[start_line:end_line])
                    
                    search_match = SearchMatch(
                        line_number=line_num,
                        line_content=context,  # Include context
                        match_start=match.start(),
                        match_end=match.end(),
                        file_path=file_path
                    )
                    matches.append(search_match)
            
            file_size = Path(file_path).stat().st_size
            
            return FileSearchResult(
                file_path=file_path,
                matches=matches,
                total_matches=len(matches),
                file_size=file_size,
                encoding=encoding
            )
            
        except Exception as e:
            return FileSearchResult(
                file_path=file_path,
                matches=[],
                total_matches=0,
                file_size=0,
                encoding='unknown',
                error=str(e)
            )