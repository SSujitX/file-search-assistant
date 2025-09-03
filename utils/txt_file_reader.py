import re
from typing import List, Dict, Optional
from pathlib import Path
from .any_file_reader import AnyFileReader, FileSearchResult, SearchMatch


class TextFileReader(AnyFileReader):
    """Specialized file reader for plain text files with enhanced text processing."""
    
    def __init__(self, max_file_size: int = 100 * 1024 * 1024):
        super().__init__(max_file_size)
        self.text_extensions = {'.txt', '.log', '.md', '.rst', '.csv', '.tsv'}
    
    async def search_whole_words(self, file_path: str, pattern: str,
                               case_sensitive: bool = False) -> FileSearchResult:
        """Search for whole words only (word boundaries)."""
        try:
            content, encoding = await self.read_file_content(file_path)
            
            # Add word boundaries to pattern
            word_pattern = rf'\b{re.escape(pattern)}\b'
            flags = 0 if case_sensitive else re.IGNORECASE
            regex_pattern = re.compile(word_pattern, flags)
            
            matches = []
            lines = content.split('\n')
            
            for line_num, line in enumerate(lines, 1):
                for match in regex_pattern.finditer(line):
                    search_match = SearchMatch(
                        line_number=line_num,
                        line_content=line.strip(),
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
    
    async def search_line_starts_with(self, file_path: str, pattern: str,
                                    case_sensitive: bool = False) -> FileSearchResult:
        """Search for lines that start with the given pattern."""
        try:
            content, encoding = await self.read_file_content(file_path)
            
            # Pattern for line start
            line_pattern = rf'^\s*{re.escape(pattern)}'
            flags = re.MULTILINE
            if not case_sensitive:
                flags |= re.IGNORECASE
            
            regex_pattern = re.compile(line_pattern, flags)
            
            matches = []
            lines = content.split('\n')
            
            for line_num, line in enumerate(lines, 1):
                match = regex_pattern.search(line)
                if match:
                    search_match = SearchMatch(
                        line_number=line_num,
                        line_content=line.strip(),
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
    
    async def search_line_ends_with(self, file_path: str, pattern: str,
                                  case_sensitive: bool = False) -> FileSearchResult:
        """Search for lines that end with the given pattern."""
        try:
            content, encoding = await self.read_file_content(file_path)
            
            # Pattern for line end
            line_pattern = rf'{re.escape(pattern)}\s*$'
            flags = re.MULTILINE
            if not case_sensitive:
                flags |= re.IGNORECASE
            
            regex_pattern = re.compile(line_pattern, flags)
            
            matches = []
            lines = content.split('\n')
            
            for line_num, line in enumerate(lines, 1):
                match = regex_pattern.search(line)
                if match:
                    search_match = SearchMatch(
                        line_number=line_num,
                        line_content=line.strip(),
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
    
    def get_text_statistics(self, content: str) -> Dict[str, int]:
        """Get basic text statistics."""
        lines = content.split('\n')
        words = content.split()
        
        return {
            'total_lines': len(lines),
            'non_empty_lines': len([line for line in lines if line.strip()]),
            'total_words': len(words),
            'total_characters': len(content),
            'total_characters_no_spaces': len(content.replace(' ', ''))
        }
    
    async def search_with_line_numbers(self, file_path: str, start_line: int, end_line: int,
                                     pattern: str, case_sensitive: bool = False) -> FileSearchResult:
        """Search within specific line number range."""
        try:
            content, encoding = await self.read_file_content(file_path)
            
            flags = 0 if case_sensitive else re.IGNORECASE
            regex_pattern = re.compile(pattern, flags)
            
            matches = []
            lines = content.split('\n')
            
            # Ensure line numbers are within bounds
            start_line = max(1, start_line)
            end_line = min(len(lines), end_line)
            
            for line_num in range(start_line, end_line + 1):
                if line_num <= len(lines):
                    line = lines[line_num - 1]  # Convert to 0-based index
                    for match in regex_pattern.finditer(line):
                        search_match = SearchMatch(
                            line_number=line_num,
                            line_content=line.strip(),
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
    
    def is_text_file(self, file_path: str) -> bool:
        """Check if file is a plain text file."""
        path = Path(file_path)
        return path.suffix.lower() in self.text_extensions
    
    async def search_empty_lines(self, file_path: str) -> FileSearchResult:
        """Find all empty or whitespace-only lines."""
        try:
            content, encoding = await self.read_file_content(file_path)
            
            matches = []
            lines = content.split('\n')
            
            for line_num, line in enumerate(lines, 1):
                if not line.strip():  # Empty or whitespace-only
                    search_match = SearchMatch(
                        line_number=line_num,
                        line_content="[Empty Line]",
                        match_start=0,
                        match_end=len(line),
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