import sys
import os
import re
import time
import asyncio
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor, as_completed
from PyQt6.QtWidgets import (
    QApplication,
    QMainWindow,
    QWidget,
    QHBoxLayout,
    QVBoxLayout,
    QFileDialog,
    QMessageBox,
    QTreeWidgetItem,
)
from PyQt6.QtCore import QThread, pyqtSignal, QTimer, QMutex
from PyQt6.QtGui import QIcon

# Import our custom components and styles
from ui.components import StyledWidget, MainTabWidget, HeaderSection
from ui.styles import StyleManager
from utils.any_file_reader import AnyFileReader
from utils.py_file_reader import PythonFileReader
from utils.txt_file_reader import TextFileReader


def resource_path(relative_path):
    if hasattr(sys, "_MEIPASS"):
        return os.path.join(sys._MEIPASS, relative_path)
    return os.path.join(os.path.abspath("."), relative_path)


class SearchWorker(QThread):
    """Background worker thread for file searching with optimized performance."""

    progress_updated = pyqtSignal(int)
    result_found = pyqtSignal(str, int, str)
    search_completed = pyqtSignal(int, int)
    error_occurred = pyqtSignal(str)
    log_message = pyqtSignal(str)

    def __init__(self, search_params):
        super().__init__()
        self.search_params = search_params
        self.is_cancelled = False
        self.mutex = QMutex()
        self.max_workers = min(8, (os.cpu_count() or 1) + 4)

    def run(self):
        """Execute the search operation."""
        try:
            self.perform_search()
        except Exception as e:
            self.error_occurred.emit(str(e))

    def perform_search(self):
        """Perform the actual file search with optimized concurrent processing."""
        directory = self.search_params["directory"]
        file_pattern = self.search_params["file_type"] or "*.*"
        search_pattern = self.search_params["search_pattern"]
        case_sensitive = self.search_params["case_sensitive"]
        regex_mode = self.search_params["regex_mode"]
        whole_words = self.search_params["whole_words"]
        max_size_mb = self.search_params["max_size_mb"]

        if not search_pattern:
            self.error_occurred.emit("Please enter a search pattern")
            return

        self.log_message.emit(f"Starting search in: {directory}")

        # Prepare search pattern
        if regex_mode:
            try:
                pattern = re.compile(
                    search_pattern, 0 if case_sensitive else re.IGNORECASE
                )
            except re.error as e:
                self.error_occurred.emit(f"Invalid regex pattern: {e}")
                return
        else:
            if whole_words:
                search_pattern = r"\b" + re.escape(search_pattern) + r"\b"
            else:
                search_pattern = re.escape(search_pattern)
            pattern = re.compile(search_pattern, 0 if case_sensitive else re.IGNORECASE)

        # Get files to search with better filtering
        files_to_search = self.get_files_to_search_optimized(
            directory, file_pattern, max_size_mb
        )
        total_files = len(files_to_search)

        self.log_message.emit(f"Found {total_files} files to search")

        if total_files == 0:
            self.search_completed.emit(0, 0)
            return

        files_processed = 0
        total_matches = 0

        # Use ThreadPoolExecutor for concurrent file processing
        with ThreadPoolExecutor(max_workers=self.max_workers) as executor:
            # Submit all file search tasks
            future_to_file = {
                executor.submit(self.search_in_file_safe, file_path, pattern): file_path
                for file_path in files_to_search
            }

            for future in as_completed(future_to_file):
                if self.is_cancelled:
                    break

                file_path = future_to_file[future]
                try:
                    matches = future.result()
                    if matches:
                        total_matches += len(matches)

                        for line_num, line_content in matches:
                            self.result_found.emit(
                                str(file_path), line_num, line_content.strip()
                            )

                        self.log_message.emit(
                            f"Found {len(matches)} matches in {file_path.name}"
                        )

                except Exception as e:
                    self.log_message.emit(
                        f"Error processing {file_path.name}: {str(e)}"
                    )

                files_processed += 1
                progress = int((files_processed / total_files) * 100)
                self.progress_updated.emit(progress)

        self.log_message.emit(
            f"Search completed: {files_processed} files processed, {total_matches} matches found"
        )
        self.search_completed.emit(files_processed, total_matches)

    def get_files_to_search_optimized(self, directory, file_pattern, max_size_mb):
        """Get list of files matching the criteria with optimized filtering."""
        files = []
        max_size_bytes = max_size_mb * 1024 * 1024

        # Common binary file extensions to skip
        binary_extensions = {
            ".exe",
            ".dll",
            ".so",
            ".dylib",
            ".bin",
            ".obj",
            ".o",
            ".a",
            ".lib",
            ".jpg",
            ".jpeg",
            ".png",
            ".gif",
            ".bmp",
            ".ico",
            ".tiff",
            ".webp",
            ".mp3",
            ".mp4",
            ".avi",
            ".mov",
            ".wmv",
            ".flv",
            ".mkv",
            ".wav",
            ".zip",
            ".rar",
            ".7z",
            ".tar",
            ".gz",
            ".bz2",
            ".xz",
            ".pdf",
            ".doc",
            ".docx",
            ".xls",
            ".xlsx",
            ".ppt",
            ".pptx",
        }

        try:
            path = Path(directory)

            # Parse file patterns
            patterns = []
            if file_pattern and file_pattern != "*.*":
                # Handle multiple patterns separated by commas
                for pattern in file_pattern.split(","):
                    patterns.append(pattern.strip())
            else:
                patterns = ["*"]

            for pattern in patterns:
                for file_path in path.rglob(pattern):
                    if self.is_cancelled:
                        break

                    if file_path.is_file():
                        try:
                            # Skip binary files unless specifically requested
                            if (
                                file_path.suffix.lower() in binary_extensions
                                and pattern == "*"
                            ):
                                continue

                            stat_info = file_path.stat()
                            if (
                                stat_info.st_size <= max_size_bytes
                                and stat_info.st_size > 0
                            ):
                                files.append(file_path)
                        except (OSError, PermissionError):
                            continue
        except Exception:
            pass

        return files

    def search_in_file_safe(self, file_path, pattern):
        """Search for pattern in a single file with error handling."""
        matches = []

        try:
            # Use asyncio to run the async file reader
            loop = asyncio.new_event_loop()
            asyncio.set_event_loop(loop)

            try:
                # Choose appropriate reader based on file type
                file_path_str = str(file_path)
                if file_path_str.lower().endswith((".py", ".pyw", ".pyi")):
                    reader = PythonFileReader()
                elif file_path_str.lower().endswith(
                    (".txt", ".log", ".md", ".rst", ".csv", ".tsv")
                ):
                    reader = TextFileReader()
                else:
                    reader = AnyFileReader()

                result = loop.run_until_complete(
                    reader.search_in_file(
                        file_path_str,
                        pattern.pattern,
                        not (pattern.flags & re.IGNORECASE),
                    )
                )

                # Convert FileSearchResult to the expected format
                for match in result.matches:
                    if self.is_cancelled:
                        break
                    matches.append((match.line_number, match.line_content))
                    # Limit matches per file to prevent memory issues
                    if len(matches) >= 1000:
                        break

            finally:
                loop.close()

        except Exception:
            # Skip files that can't be read
            pass

        return matches

    def cancel(self):
        """Cancel the search operation."""
        self.is_cancelled = True


class FileSearchApp(QMainWindow):
    """Main application window."""

    def __init__(self):
        super().__init__()
        self.search_worker = None
        self.search_start_time = None
        self.init_ui()
        self.setup_connections()

    def init_ui(self):
        """Initialize the user interface."""
        self.setWindowTitle("File Search Assistant - Advanced File Search Tool")
        self.setGeometry(200, 100, 600, 700)
        self.setWindowIcon(QIcon(resource_path("icon.ico")))

        # Apply global stylesheet
        self.setStyleSheet(StyleManager.get_complete_stylesheet())

        # Central widget
        central_widget = StyledWidget()
        self.setCentralWidget(central_widget)

        # Main layout
        main_layout = QHBoxLayout(central_widget)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)

        # Create main content area (no sidebars)
        self.content_area = self.create_content_area()

        # Add content to layout
        main_layout.addWidget(self.content_area, 1)

    def create_content_area(self):
        """Create the main content area."""
        content_widget = QWidget()
        content_widget.setObjectName("content_area")

        layout = QVBoxLayout(content_widget)
        layout.setContentsMargins(10, 8, 10, 8)
        layout.setSpacing(6)

        # Header
        self.header = HeaderSection(
            "File Search Assistant",
            "Advanced text search across multiple files and directories",
        )
        layout.addWidget(self.header)

        # Main tab widget
        self.tab_widget = MainTabWidget()
        layout.addWidget(self.tab_widget)

        return content_widget

    def setup_connections(self):
        """Setup signal connections."""
        # Search form connections
        search_form = self.tab_widget.get_search_form()
        search_form.browse_button.clicked.connect(self.browse_directory)
        search_form.start_button.clicked.connect(self.start_search)
        search_form.cancel_button.clicked.connect(self.cancel_search)

        # Results display connections
        results_display = self.tab_widget.get_results_display()
        results_display.results_tree.itemDoubleClicked.connect(self.open_file_at_line)

    def browse_directory(self):
        """Open directory browser dialog."""
        directory = QFileDialog.getExistingDirectory(
            self, "Select Directory to Search", "", QFileDialog.Option.ShowDirsOnly
        )

        if directory:
            search_form = self.tab_widget.get_search_form()
            search_form.directory_label.setText(directory)
            search_form.directory_label.setStyleSheet(
                """
                QLabel {
                    background: rgba(79, 172, 254, 0.1);
                    border: 1px solid #4facfe;
                    border-radius: 6px;
                    padding: 4px 8px;
                    color: #ffffff;
                }
            """
            )

    def start_search(self):
        """Start the search operation."""
        search_form = self.tab_widget.get_search_form()
        params = search_form.get_search_parameters()

        # Validate parameters
        if params["directory"] == "No directory selected":
            QMessageBox.warning(self, "Warning", "Please select a directory to search.")
            return

        if not params["search_pattern"].strip():
            QMessageBox.warning(self, "Warning", "Please enter a search pattern.")
            return

        # Clear previous results
        results_display = self.tab_widget.get_results_display()
        results_display.clear_results()

        # Setup UI for search
        search_form.set_search_enabled(False)
        search_form.progress_bar.setValue(0)

        # Switch to results tab
        self.tab_widget.setCurrentIndex(1)

        # Initialize tracking variables
        self.files_processed = 0

        # Start search
        self.search_start_time = time.time()
        self.search_worker = SearchWorker(params)
        self.search_worker.progress_updated.connect(search_form.progress_bar.setValue)
        self.search_worker.result_found.connect(self.add_search_result)
        self.search_worker.search_completed.connect(self.search_finished)
        self.search_worker.error_occurred.connect(self.search_error)
        self.search_worker.log_message.connect(self.add_log_message)
        self.search_worker.start()

        # Add initial log message
        results_display.add_log("Search started...")
        results_display.update_stats()

    def cancel_search(self):
        """Cancel the current search operation."""
        if self.search_worker and self.search_worker.isRunning():
            self.search_worker.cancel()

            # Reset UI state immediately (don't wait for thread)
            search_form = self.tab_widget.get_search_form()
            search_form.set_search_enabled(True)
            search_form.progress_bar.setValue(0)

            # Add cancellation log
            results_display = self.tab_widget.get_results_display()
            results_display.add_log("❌ Search cancelled by user")
            results_display.update_stats()

            # Show cancellation dialog with partial results
            self.show_cancellation_dialog()

    def show_cancellation_dialog(self):
        """Show cancellation dialog with partial search results."""
        results_display = self.tab_widget.get_results_display()

        # Get current statistics
        files_processed = getattr(self, "files_processed", 0)
        matches_found = results_display.results_tree.topLevelItemCount()

        # Create detailed message
        msg = QMessageBox(self)
        msg.setIcon(QMessageBox.Icon.Information)
        msg.setWindowTitle("Search Cancelled")

        message_text = f"""Search operation was cancelled by user.

Partial Results:
• Files processed: {files_processed}
• Matches found: {matches_found}
• Results are displayed below

You can continue working with the partial results or start a new search."""

        msg.setText(message_text)
        msg.setStandardButtons(QMessageBox.StandardButton.Ok)
        msg.exec()

    def add_search_result(self, file_path, line_number, content):
        """Add a search result to the results display."""
        results_display = self.tab_widget.get_results_display()
        # Get search pattern from current search worker
        pattern = (
            self.search_worker.search_params.get("search_pattern", "")
            if self.search_worker
            else ""
        )
        results_display.add_result(file_path, line_number, content, pattern)

    def add_log_message(self, message):
        """Add a log message to the results display."""
        results_display = self.tab_widget.get_results_display()
        results_display.add_log(message)

    def search_finished(self, files_processed, total_matches):
        """Handle search completion."""
        # Store final statistics
        self.files_processed = files_processed

        # Reset UI state
        search_form = self.tab_widget.get_search_form()
        search_form.set_search_enabled(True)
        search_form.progress_bar.setValue(100)

        # Update final statistics
        search_time = 0
        if self.search_start_time:
            search_time = time.time() - self.search_start_time

        # Update results display with final stats
        results_display = self.tab_widget.get_results_display()
        results_display.update_stats()
        results_display.add_log(f"Search completed in {search_time:.2f} seconds")

        # Show completion dialog with detailed results
        completion_msg = (
            f"🎉 Search Completed Successfully!\n\n"
            f"📁 Files Processed: {files_processed:,}\n"
            f"🔍 Matches Found: {total_matches:,}\n"
            f"⏱️ Search Time: {search_time:.2f} seconds\n\n"
            f"Results are displayed in real-time above."
        )

        msg_box = QMessageBox(self)
        msg_box.setWindowTitle("Search Complete")
        msg_box.setText(completion_msg)
        msg_box.setIcon(QMessageBox.Icon.Information)
        msg_box.setStandardButtons(QMessageBox.StandardButton.Ok)
        msg_box.exec()

    def search_error(self, error_message):
        """Handle search errors."""
        search_form = self.tab_widget.get_search_form()
        search_form.set_search_enabled(True)
        QMessageBox.critical(
            self, "Search Error", f"An error occurred during search:\n{error_message}"
        )

    def open_file_at_line(self, item):
        """Open file at specific line when result is double-clicked."""
        file_path = item.text(0)
        line_number = item.text(1)

        try:
            # Try to open with default system editor
            if sys.platform == "win32":
                os.startfile(file_path)
            elif sys.platform == "darwin":
                os.system(f"open '{file_path}'")
            else:
                os.system(f"xdg-open '{file_path}'")
        except Exception as e:
            QMessageBox.warning(self, "Error", f"Could not open file: {e}")


def main():
    """Main application entry point."""
    app = QApplication(sys.argv)
    app.setApplicationName("File Search Assistant")
    app.setApplicationVersion("2.0")

    # Set application icon if available
    try:
        app.setWindowIcon(QIcon("icon.png"))
    except:
        pass

    window = FileSearchApp()
    window.show()

    sys.exit(app.exec())


if __name__ == "__main__":
    main()
