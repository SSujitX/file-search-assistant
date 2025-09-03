import asyncio
import aiofiles
import chardet
import re
from pathlib import Path
from typing import List, Dict, Optional, Tuple
from dataclasses import dataclass


@dataclass
class SearchMatch:
    """Represents a search match in a file."""
    line_number: int
    line_content: str
    match_start: int
    match_end: int
    file_path: str


@dataclass
class FileSearchResult:
    """Represents search results for a single file."""
    file_path: str
    matches: List[SearchMatch]
    total_matches: int
    file_size: int
    encoding: str
    error: Optional[str] = None


class AnyFileReader:
    """Async file reader that can handle any text-based file type."""
    
    def __init__(self, max_file_size: int = 100 * 1024 * 1024):  # 100MB limit
        self.max_file_size = max_file_size
        self.supported_encodings = ['utf-8', 'utf-16', 'latin-1', 'cp1252']
    
    async def detect_encoding(self, file_path: str) -> str:
        """Detect file encoding using chardet."""
        try:
            with open(file_path, 'rb') as f:
                raw_data = f.read(8192)  # Read first 8KB for detection
                result = chardet.detect(raw_data)
                encoding = result.get('encoding', 'utf-8')
                confidence = result.get('confidence', 0)
                
                # Fallback to utf-8 if confidence is too low
                if confidence < 0.7:
                    encoding = 'utf-8'
                    
                return encoding
        except Exception:
            return 'utf-8'
    
    async def read_file_content(self, file_path: str) -> Tuple[str, str]:
        """Read file content with proper encoding detection."""
        path = Path(file_path)
        
        # Check file size
        if path.stat().st_size > self.max_file_size:
            raise ValueError(f"File too large: {path.stat().st_size} bytes")
        
        # Detect encoding
        encoding = await self.detect_encoding(file_path)
        
        try:
            async with aiofiles.open(file_path, 'r', encoding=encoding) as f:
                content = await f.read()
                return content, encoding
        except UnicodeDecodeError:
            # Try alternative encodings
            for alt_encoding in self.supported_encodings:
                if alt_encoding != encoding:
                    try:
                        async with aiofiles.open(file_path, 'r', encoding=alt_encoding) as f:
                            content = await f.read()
                            return content, alt_encoding
                    except UnicodeDecodeError:
                        continue
            
            # Last resort: read as binary and decode with errors='ignore'
            async with aiofiles.open(file_path, 'rb') as f:
                raw_content = await f.read()
                content = raw_content.decode('utf-8', errors='ignore')
                return content, 'utf-8'
    
    async def search_in_file(self, file_path: str, pattern: str, 
                           case_sensitive: bool = False) -> FileSearchResult:
        """Search for pattern in a single file."""
        try:
            content, encoding = await self.read_file_content(file_path)
            
            # Compile regex pattern
            flags = 0 if case_sensitive else re.IGNORECASE
            regex_pattern = re.compile(pattern, flags)
            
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
    
    async def search_multiple_files(self, file_paths: List[str], pattern: str,
                                  case_sensitive: bool = False,
                                  max_concurrent: int = 10) -> List[FileSearchResult]:
        """Search pattern in multiple files concurrently."""
        semaphore = asyncio.Semaphore(max_concurrent)
        
        async def search_with_semaphore(file_path: str) -> FileSearchResult:
            async with semaphore:
                return await self.search_in_file(file_path, pattern, case_sensitive)
        
        tasks = [search_with_semaphore(file_path) for file_path in file_paths]
        results = await asyncio.gather(*tasks, return_exceptions=True)
        
        # Filter out exceptions and return valid results
        valid_results = []
        for result in results:
            if isinstance(result, FileSearchResult):
                valid_results.append(result)
            elif isinstance(result, Exception):
                # Create error result for failed files
                valid_results.append(FileSearchResult(
                    file_path="unknown",
                    matches=[],
                    total_matches=0,
                    file_size=0,
                    encoding='unknown',
                    error=str(result)
                ))
        
        return valid_results
    
    def is_text_file(self, file_path: str) -> bool:
        """Check if file is likely a text file based on extension and content."""
        text_extensions = {
            '.txt', '.py', '.js', '.html', '.css', '.json', '.xml', '.yaml', '.yml',
            '.md', '.rst', '.log', '.cfg', '.ini', '.conf', '.sh', '.bat', '.ps1',
            '.sql', '.csv', '.tsv', '.java', '.cpp', '.c', '.h', '.hpp', '.cs',
            '.php', '.rb', '.go', '.rs', '.swift', '.kt', '.scala', '.r', '.m',
            '.pl', '.lua', '.vim', '.tex', '.bib', '.dockerfile', '.gitignore'
        }
        
        path = Path(file_path)
        
        # Check extension
        if path.suffix.lower() in text_extensions:
            return True
        
        # For files without extension, try to detect if it's text
        if not path.suffix:
            try:
                with open(file_path, 'rb') as f:
                    chunk = f.read(1024)
                    # Check if chunk contains mostly printable characters
                    text_chars = sum(1 for byte in chunk if 32 <= byte <= 126 or byte in [9, 10, 13])
                    return text_chars / len(chunk) > 0.7 if chunk else False
            except Exception:
                return False
        
        return False