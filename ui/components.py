"""Reusable UI components for the File Search Assistant application."""

from PyQt6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QLabel,
    QPushButton,
    QLineEdit,
    QTextEdit,
    QCheckBox,
    QGroupBox,
    QSpinBox,
    QTreeWidget,
    QTreeWidgetItem,
    QProgressBar,
    QTabWidget,
    QFrame,
    QComboBox,
    QMenu,
    QApplication,
)
from PyQt6.QtCore import Qt, pyqtSignal
from PyQt6.QtGui import QFont, QAction
import os
import subprocess
import platform
from .styles import StyleManager


class StyledWidget(QWidget):
    """Base widget with common styling functionality."""

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setStyleSheet(StyleManager.get_complete_stylesheet())


class SidebarButton(QPushButton):
    """Styled sidebar navigation button."""

    def __init__(self, text, icon=None, parent=None):
        super().__init__(text, parent)
        self.setCheckable(True)
        self.setObjectName("sidebar_button")
        if icon:
            self.setText(f"{icon} {text}")


class StatsCard(QWidget):
    """Statistics display card component."""

    def __init__(self, label_text, initial_value="0", parent=None):
        super().__init__(parent)
        self.setProperty("class", "stats-card")
        self.init_ui(label_text, initial_value)

    def init_ui(self, label_text, initial_value):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(8, 8, 8, 8)
        layout.setSpacing(2)

        # Label
        self.label = QLabel(label_text)
        self.label.setProperty("class", "stat-label")
        layout.addWidget(self.label)

        # Value
        self.value_label = QLabel(initial_value)
        self.value_label.setProperty("class", "stat-value")
        layout.addWidget(self.value_label)

    def update_value(self, value):
        """Update the statistics value."""
        self.value_label.setText(str(value))


class SearchForm(QWidget):
    """Search form component with all search options."""

    search_requested = pyqtSignal(dict)  # Emits search parameters

    def __init__(self, parent=None):
        super().__init__(parent)
        self.init_ui()

    def init_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(10, 8, 10, 8)
        layout.setSpacing(6)

        # File selection group
        self.file_group = self.create_file_selection_group()
        layout.addWidget(self.file_group)
        layout.addSpacing(4)

        # Search options group
        self.search_group = self.create_search_options_group()
        layout.addWidget(self.search_group)
        layout.addSpacing(4)

        # Max file size
        self.size_layout = self.create_size_layout()
        layout.addLayout(self.size_layout)
        layout.addSpacing(6)

        # Buttons
        self.button_layout = self.create_button_layout()
        layout.addLayout(self.button_layout)
        layout.addSpacing(4)

        # Progress bar
        self.progress_bar = QProgressBar()
        self.progress_bar.setVisible(False)
        layout.addWidget(self.progress_bar)

        layout.addStretch()

    def create_file_selection_group(self):
        """Create the file selection group."""
        group = QGroupBox("File Selection")
        layout = QVBoxLayout(group)
        layout.setSpacing(4)
        layout.setContentsMargins(8, 6, 8, 6)

        # Directory selection
        dir_layout = QHBoxLayout()
        dir_layout.addWidget(QLabel("📁 Search Directory"))

        self.directory_label = QLabel("No directory selected")
        self.directory_label.setStyleSheet(
            """
            QLabel {
                background: rgba(255, 255, 255, 0.1);
                border: 1px solid rgba(255, 255, 255, 0.2);
                border-radius: 6px;
                padding: 4px 8px;
                color: rgba(255, 255, 255, 0.7);
            }
        """
        )

        self.browse_button = QPushButton("Browse")
        self.browse_button.setStyleSheet(
            """
            QPushButton {
                background: rgba(59, 130, 246, 0.8);
                border: 1px solid rgba(59, 130, 246, 0.9);
                border-radius: 6px;
                padding: 8px 16px;
                color: #ffffff;
                font-size: 13px;
                font-weight: 600;
                min-width: 80px;
                min-height: 32px;
            }
            QPushButton:hover {
                background: rgba(59, 130, 246, 0.9);
                border: 1px solid #3b82f6;
            }
            QPushButton:pressed {
                background: rgba(37, 99, 235, 0.9);
            }
        """
        )

        dir_layout.addWidget(self.directory_label, 1)
        dir_layout.addWidget(self.browse_button)
        layout.addLayout(dir_layout)

        # File type selection with presets
        type_layout = QVBoxLayout()
        type_layout.setSpacing(4)

        # File type preset dropdown
        preset_layout = QHBoxLayout()
        preset_layout.addWidget(QLabel("📄 File Type Preset:"))

        self.file_type_preset = QComboBox()
        self.file_type_preset.addItems(
            [
                "All Files (*.*)",
                "Text Files (*.txt, *.md, *.log)",
                "Python Files (*.py, *.pyw)",
                "Web Files (*.html, *.css, *.js, *.json)",
                "Config Files (*.ini, *.cfg, *.conf, *.yaml, *.yml)",
                "Code Files (*.py, *.js, *.java, *.cpp, *.c, *.h)",
                "Document Files (*.doc, *.docx, *.pdf, *.rtf)",
            ]
        )
        self.file_type_preset.currentTextChanged.connect(self.on_preset_changed)
        # Apply combo box style from FormStyles
        combo_style = """
            QComboBox {
                background: rgba(255, 255, 255, 0.12);
                border: 1px solid rgba(255, 255, 255, 0.25);
                border-radius: 6px;
                padding: 6px 10px;
                color: #ffffff;
                font-size: 12px;
                min-height: 18px;
                font-weight: 500;
            }
            QComboBox:focus {
                border: 2px solid #3b82f6;
                background: rgba(59, 130, 246, 0.15);
            }
            QComboBox::drop-down {
                border: none;
                width: 20px;
            }
            QComboBox QAbstractItemView {
                background: rgba(255, 255, 255, 0.95);
                border: 1px solid rgba(255, 255, 255, 0.3);
                border-radius: 6px;
                color: #1a1a1a;
                selection-background-color: #3b82f6;
                selection-color: #ffffff;
            }
        """
        self.file_type_preset.setStyleSheet(combo_style)

        preset_layout.addWidget(self.file_type_preset, 1)
        type_layout.addLayout(preset_layout)

        # Create hidden input for compatibility (used by get_search_parameters)
        self.file_type_input = QLineEdit()
        self.file_type_input.setText("*.*")  # Default to all files
        self.file_type_input.setVisible(False)  # Hide but keep for compatibility

        layout.addLayout(type_layout)

        return group

    def create_search_options_group(self):
        """Create the search options group."""
        group = QGroupBox("Search Options")
        layout = QVBoxLayout(group)
        layout.setSpacing(4)
        layout.setContentsMargins(8, 6, 8, 6)

        # Search pattern
        pattern_layout = QVBoxLayout()
        pattern_layout.addWidget(QLabel("🔍 Search Pattern"))
        self.search_input = QLineEdit()
        self.search_input.setPlaceholderText("Enter text to search for...")
        pattern_layout.addWidget(self.search_input)
        layout.addLayout(pattern_layout)

        # Search Options
        options_layout = QVBoxLayout()
        options_layout.setSpacing(8)

        # Add section label
        options_label = QLabel("⚙️ Search Options")
        options_label.setStyleSheet(
            "font-weight: bold; color: #4a90e2; margin-bottom: 4px;"
        )
        options_layout.addWidget(options_label)

        # Checkbox layout
        checkbox_layout = QHBoxLayout()
        checkbox_layout.setSpacing(20)

        self.case_sensitive_cb = QCheckBox("✓ Case Sensitive")
        self.case_sensitive_cb.setToolTip(
            "When CHECKED: 'Hello' ≠ 'hello' (exact case match)\nWhen UNCHECKED: 'Hello' = 'hello' (ignore case)"
        )

        self.whole_words_cb = QCheckBox("✓ Whole Words Only")
        self.whole_words_cb.setToolTip(
            "When CHECKED: 'cat' matches only 'cat', not 'category'\nWhen UNCHECKED: 'cat' matches anywhere in text"
        )

        # Remove regex mode as requested
        self.regex_mode_cb = QCheckBox()
        self.regex_mode_cb.setVisible(False)  # Hide but keep for compatibility

        checkbox_layout.addWidget(self.case_sensitive_cb)
        checkbox_layout.addWidget(self.whole_words_cb)
        checkbox_layout.addStretch()

        options_layout.addLayout(checkbox_layout)

        layout.addLayout(options_layout)

        return group

    def create_size_layout(self):
        """Create the max file size layout."""
        layout = QHBoxLayout()
        layout.setSpacing(8)
        layout.addWidget(QLabel("📏 Max File Size:"))

        self.max_size_spin = QSpinBox()
        self.max_size_spin.setRange(1, 500)
        self.max_size_spin.setValue(10)  # Default to 10MB (smaller size)
        self.max_size_spin.setSuffix(" MB")
        self.max_size_spin.setToolTip("Maximum file size to search within (1-500 MB)")
        self.max_size_spin.setMinimumWidth(100)

        layout.addWidget(self.max_size_spin)
        layout.addStretch()

        return layout

    def create_button_layout(self):
        """Create the button layout."""
        layout = QHBoxLayout()
        layout.setSpacing(6)

        self.start_button = QPushButton("🚀 Start Search")
        self.start_button.setStyleSheet(
            StyleManager.get_special_button_style("primary")
        )

        self.cancel_button = QPushButton("❌ Cancel Search")
        self.cancel_button.setStyleSheet(
            StyleManager.get_special_button_style("secondary")
        )
        self.cancel_button.setEnabled(False)

        layout.addWidget(self.start_button)
        layout.addWidget(self.cancel_button)
        layout.addStretch()

        return layout

    def get_search_parameters(self):
        """Get current search parameters as a dictionary."""
        return {
            "directory": self.directory_label.text(),
            "file_type": self.file_type_input.text(),
            "search_pattern": self.search_input.text(),
            "case_sensitive": self.case_sensitive_cb.isChecked(),
            "regex_mode": self.regex_mode_cb.isChecked(),
            "whole_words": self.whole_words_cb.isChecked(),
            "max_size_mb": self.max_size_spin.value(),
        }

    def on_preset_changed(self, preset_text):
        """Handle file type preset changes."""
        preset_mappings = {
            "All Files (*.*)": "*.*",
            "Text Files (*.txt, *.md, *.log)": "*.txt,*.md,*.log",
            "Python Files (*.py, *.pyw)": "*.py,*.pyw",
            "Web Files (*.html, *.css, *.js, *.json)": "*.html,*.css,*.js,*.json",
            "Config Files (*.ini, *.cfg, *.conf, *.yaml, *.yml)": "*.ini,*.cfg,*.conf,*.yaml,*.yml",
            "Code Files (*.py, *.js, *.java, *.cpp, *.c, *.h)": "*.py,*.js,*.java,*.cpp,*.c,*.h",
            "Document Files (*.doc, *.docx, *.pdf, *.rtf)": "*.doc,*.docx,*.pdf,*.rtf",
        }

        if preset_text in preset_mappings:
            self.file_type_input.setText(preset_mappings[preset_text])

    def set_search_enabled(self, enabled):
        """Enable or disable search controls."""
        self.start_button.setEnabled(enabled)
        self.cancel_button.setEnabled(not enabled)
        self.progress_bar.setVisible(not enabled)


class ResultsDisplay(QWidget):
    """Results display component with tree widget and real-time logs."""

    def __init__(self, parent=None):
        super().__init__(parent)
        self.match_count = 0
        self.search_pattern = ""
        self.init_ui()

    def init_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(10, 8, 10, 8)
        layout.setSpacing(6)

        # Statistics header
        stats_layout = QHBoxLayout()
        self.stats_label = QLabel("📊 Results: 0 matches found")
        self.stats_label.setStyleSheet(
            """
            QLabel {
                background: rgba(59, 130, 246, 0.2);
                border: 1px solid rgba(59, 130, 246, 0.4);
                border-radius: 6px;
                padding: 6px 12px;
                color: #ffffff;
                font-weight: 600;
            }
        """
        )
        stats_layout.addWidget(self.stats_label)
        stats_layout.addStretch()
        layout.addLayout(stats_layout)

        # Results tree
        self.results_tree = QTreeWidget()
        self.results_tree.setHeaderLabels(["File", "Line", "Content"])
        self.results_tree.setAlternatingRowColors(True)
        self.results_tree.setRootIsDecorated(False)
        self.results_tree.setContextMenuPolicy(Qt.ContextMenuPolicy.CustomContextMenu)
        self.results_tree.customContextMenuRequested.connect(self.show_context_menu)
        self.results_tree.itemDoubleClicked.connect(self.open_file_at_line)

        # Set column widths for better display
        self.results_tree.setColumnWidth(0, 300)  # File path
        self.results_tree.setColumnWidth(1, 60)  # Line number
        self.results_tree.setColumnWidth(2, 400)  # Content

        layout.addWidget(self.results_tree)
        
        # Content preview area
        self.content_preview = QTextEdit()
        self.content_preview.setObjectName("content_preview")
        self.content_preview.setMaximumHeight(200)
        self.content_preview.setPlaceholderText("Select a search result to view file content with highlighted matches...")
        self.content_preview.setReadOnly(True)
        self.content_preview.setStyleSheet(
            """
            QTextEdit {
                background: rgba(0, 0, 0, 0.4);
                border: 1px solid rgba(255, 255, 255, 0.3);
                border-radius: 6px;
                color: #ffffff;
                font-family: 'Consolas', 'Monaco', monospace;
                font-size: 12px;
                padding: 10px;
                line-height: 1.4;
            }
        """
        )
        
        # Connect tree selection to content preview
        self.results_tree.itemSelectionChanged.connect(self.show_content_preview)
        
        layout.addWidget(QLabel("📄 Content Preview:"))
        layout.addWidget(self.content_preview)

        # Real-time log area
        self.log_area = QTextEdit()
        self.log_area.setObjectName("logs_text")
        self.log_area.setMaximumHeight(120)
        self.log_area.setPlaceholderText("Search logs will appear here...")
        self.log_area.setStyleSheet(
            """
            QTextEdit {
                background: rgba(0, 0, 0, 0.3);
                border: 1px solid rgba(255, 255, 255, 0.2);
                border-radius: 6px;
                color: #ffffff;
                font-family: 'Consolas', 'Monaco', monospace;
                font-size: 11px;
                padding: 8px;
            }
        """
        )
        layout.addWidget(QLabel("📝 Real-time Search Logs:"))
        layout.addWidget(self.log_area)

    def clear_results(self):
        """Clear all results from the tree and logs."""
        self.results_tree.clear()
        self.log_area.clear()
        self.match_count = 0
        self.update_stats()

    def add_result(self, file_path, line_number, content, pattern=None):
        """Add a search result to the tree with highlighted matches."""
        if pattern:
            self.search_pattern = pattern

        # Highlight the matched text in content
        highlighted_content = self.highlight_matches(content, self.search_pattern)

        item = QTreeWidgetItem([file_path, str(line_number), highlighted_content])
        # Store original content and file path for context menu actions
        item.setData(0, Qt.ItemDataRole.UserRole, file_path)
        item.setData(1, Qt.ItemDataRole.UserRole, line_number)
        item.setData(2, Qt.ItemDataRole.UserRole, content)

        self.results_tree.addTopLevelItem(item)
        self.match_count += 1
        self.update_stats()

        # Add to log
        self.add_log(f"✅ Match found in {file_path}:{line_number}")

    def add_log(self, message):
        """Add a message to the real-time log."""
        from datetime import datetime

        timestamp = datetime.now().strftime("%H:%M:%S")
        self.log_area.append(f"[{timestamp}] {message}")

        # Auto-scroll to bottom
        cursor = self.log_area.textCursor()
        cursor.movePosition(cursor.MoveOperation.End)
        self.log_area.setTextCursor(cursor)

    def update_stats(self):
        """Update the statistics display."""
        self.stats_label.setText(f"📊 Results: {self.match_count} matches found")

    def log_search_start(self, directory, pattern):
        """Log search start."""
        self.add_log(f"🚀 Starting search for '{pattern}' in {directory}")

    def log_file_processing(self, file_path):
        """Log file being processed."""
        self.add_log(f"🔍 Searching in {file_path}")

    def log_search_complete(self, files_processed, total_time):
        """Log search completion."""
        self.add_log(
            f"✅ Search completed! Processed {files_processed} files in {total_time:.1f}s"
        )

    def log_error(self, error_message):
        """Log an error message."""
        self.add_log(f"❌ Error: {error_message}")

    def highlight_matches(self, content, pattern, use_html=False):
        """Highlight matched text in content with visual markers or HTML."""
        if not pattern or not content:
            return content

        try:
            import re

            # Escape special regex characters if not using regex mode
            escaped_pattern = re.escape(pattern)
            
            if use_html:
                # Use HTML highlighting with red background
                highlighted = re.sub(
                    f"({escaped_pattern})", r'<span style="background-color: #ff6b6b; color: white; font-weight: bold; padding: 1px 2px; border-radius: 2px;">\1</span>', 
                    content, flags=re.IGNORECASE
                )
            else:
                # Use text markers for plain text display
                highlighted = re.sub(
                    f"({escaped_pattern})", r"⟨\1⟩", content, flags=re.IGNORECASE
                )
            return highlighted
        except Exception:
            return content

    def show_context_menu(self, position):
        """Show context menu for results tree."""
        item = self.results_tree.itemAt(position)
        if not item:
            return

        menu = QMenu(self)

        # Get file path from item data
        file_path = item.data(0, Qt.ItemDataRole.UserRole)
        line_number = item.data(1, Qt.ItemDataRole.UserRole)

        # Open file action
        open_file_action = QAction("📄 Open File", self)
        open_file_action.triggered.connect(lambda: self.open_file_at_line(item))
        menu.addAction(open_file_action)

        # Open folder action
        open_folder_action = QAction("📁 Open Folder", self)
        open_folder_action.triggered.connect(lambda: self.open_folder(file_path))
        menu.addAction(open_folder_action)

        menu.addSeparator()

        # Copy path action
        copy_path_action = QAction("📋 Copy File Path", self)
        copy_path_action.triggered.connect(lambda: self.copy_to_clipboard(file_path))
        menu.addAction(copy_path_action)

        # Show menu
        menu.exec(self.results_tree.mapToGlobal(position))

    def open_file_at_line(self, item):
        """Open file at specific line number."""
        file_path = item.data(0, Qt.ItemDataRole.UserRole)
        line_number = item.data(1, Qt.ItemDataRole.UserRole)

        if not file_path or not os.path.exists(file_path):
            self.add_log(f"❌ File not found: {file_path}")
            return

        try:
            system = platform.system()
            if system == "Windows":
                # Try to open with default text editor
                os.startfile(file_path)
            elif system == "Darwin":  # macOS
                subprocess.run(["open", file_path])
            else:  # Linux
                subprocess.run(["xdg-open", file_path])

            self.add_log(f"📄 Opened file: {os.path.basename(file_path)}")
        except Exception as e:
            self.add_log(f"❌ Failed to open file: {str(e)}")

    def open_folder(self, file_path):
        """Open folder containing the file and select it."""
        if not file_path or not os.path.exists(file_path):
            self.add_log(f"❌ File not found: {file_path}")
            return

        try:
            system = platform.system()
            if system == "Windows":
                # Use /select to highlight the file in Windows Explorer
                subprocess.run(["explorer", "/select,", file_path])
            elif system == "Darwin":  # macOS
                # Use -R to reveal the file in Finder
                subprocess.run(["open", "-R", file_path])
            else:  # Linux
                # For Linux, open the folder (file selection varies by file manager)
                folder_path = os.path.dirname(file_path)
                subprocess.run(["xdg-open", folder_path])

            self.add_log(
                f"📁 Opened folder and selected: {os.path.basename(file_path)}"
            )
        except Exception as e:
            self.add_log(f"❌ Failed to open folder: {str(e)}")

    def copy_to_clipboard(self, text):
        """Copy text to clipboard."""
        try:
            clipboard = QApplication.clipboard()
            clipboard.setText(text)
            self.add_log(f"📋 Copied to clipboard: {text[:50]}...")
        except Exception as e:
            self.add_log(f"❌ Failed to copy to clipboard: {str(e)}")
    
    def show_content_preview(self):
        """Show content preview for selected result."""
        selected_items = self.results_tree.selectedItems()
        if not selected_items:
            self.content_preview.clear()
            return
            
        item = selected_items[0]
        file_path = item.data(0, Qt.ItemDataRole.UserRole)
        line_number = item.data(0, Qt.ItemDataRole.UserRole + 1)
        
        if not file_path or not os.path.exists(file_path):
            self.content_preview.setPlainText("❌ File not found or inaccessible")
            return
            
        try:
            # Read file content
            with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
                lines = f.readlines()
            
            # Get cursor for positioning
            cursor = self.content_preview.textCursor()
            
            if line_number is not None:
                # Show context around the matched line (±5 lines)
                start_line = max(0, line_number - 6)
                end_line = min(len(lines), line_number + 5)
                
                preview_lines = []
                for i in range(start_line, end_line):
                    line_num = i + 1
                    line_content = lines[i].rstrip()
                    
                    # Highlight the matched line and apply pattern highlighting
                    if line_num == line_number:
                        if hasattr(self, 'search_pattern') and self.search_pattern:
                            line_content = self.highlight_matches(line_content, self.search_pattern, use_html=True)
                        preview_lines.append(f"<a name='matched_line'></a><span style='color: #4CAF50; font-weight: bold; background-color: #e8f5e8; padding: 2px;'>>>> {line_num:4d}: {line_content}</span>")
                    else:
                        if hasattr(self, 'search_pattern') and self.search_pattern:
                            line_content = self.highlight_matches(line_content, self.search_pattern, use_html=True)
                        preview_lines.append(f"    {line_num:4d}: {line_content}")
                        
                preview_text = "<pre style='font-family: monospace; line-height: 1.4;'>" + "\n".join(preview_lines) + "</pre>"
                self.content_preview.setHtml(preview_text)
                
                # Force scroll to the matched line using anchor with a small delay
                from PyQt6.QtCore import QTimer
                QTimer.singleShot(50, lambda: self.content_preview.scrollToAnchor('matched_line'))
            else:
                # Show entire file content with highlighted matches when line number is not available
                preview_lines = []
                for i, line in enumerate(lines[:100]):  # Limit to first 100 lines for performance
                    line_num = i + 1
                    line_content = line.rstrip()
                    
                    # Apply pattern highlighting to all lines
                    if hasattr(self, 'search_pattern') and self.search_pattern:
                        line_content = self.highlight_matches(line_content, self.search_pattern, use_html=True)
                    
                    preview_lines.append(f"    {line_num:4d}: {line_content}")
                
                if len(lines) > 100:
                    preview_lines.append(f"\n<span style='color: #888;'>... ({len(lines) - 100} more lines)</span>")
                    
                preview_text = "<pre style='font-family: monospace; line-height: 1.4;'>" + "\n".join(preview_lines) + "</pre>"
                self.content_preview.setHtml(preview_text)
            
        except Exception as e:
            self.content_preview.setHtml(f"<span style='color: #f44336;'>❌ Error reading file: {str(e)}</span>")


class HeaderSection(QWidget):
    """Header section with title and description."""

    def __init__(self, title, subtitle, parent=None):
        super().__init__(parent)
        self.setObjectName("header")
        self.init_ui(title, subtitle)

    def init_ui(self, title, subtitle):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(15, 15, 15, 15)
        layout.setSpacing(4)

        # Title
        title_label = QLabel(title)
        title_label.setProperty("class", "title")
        layout.addWidget(title_label)

        # Subtitle
        subtitle_label = QLabel(subtitle)
        subtitle_label.setProperty("class", "subtitle")
        layout.addWidget(subtitle_label)


class Sidebar(QWidget):
    """Left sidebar navigation component."""

    navigation_changed = pyqtSignal(str)  # Emits the selected navigation item

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setObjectName("sidebar")
        self.setFixedWidth(180)
        self.init_ui()

    def init_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(8, 15, 8, 15)
        layout.setSpacing(4)

        # Title
        title = QLabel("File Search Assistant")
        title.setProperty("class", "section-title")
        layout.addWidget(title)

        # Navigation buttons
        self.nav_buttons = []
        nav_items = [
            ("🔍", "Text Search"),
            ("📁", "File Explorer"),
            ("⚙️", "Settings"),
            ("📊", "Statistics"),
            ("🕒", "Recent Searches"),
        ]

        for icon, text in nav_items:
            button = SidebarButton(text, icon)
            button.clicked.connect(
                lambda checked, t=text: self.navigation_changed.emit(t)
            )
            self.nav_buttons.append(button)
            layout.addWidget(button)

        # Set first button as checked by default
        if self.nav_buttons:
            self.nav_buttons[0].setChecked(True)

        layout.addStretch()

    def set_active_navigation(self, nav_text):
        """Set the active navigation button."""
        for button in self.nav_buttons:
            button.setChecked(button.text().split(" ", 1)[1] == nav_text)


class RightPanel(QWidget):
    """Right panel with statistics and controls."""

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setObjectName("right_panel")
        self.setFixedWidth(160)
        self.init_ui()

    def init_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(8, 15, 8, 15)
        layout.setSpacing(8)

        # Title
        title = QLabel("SEARCH STATISTICS")
        title.setProperty("class", "section-title")
        layout.addWidget(title)

        # Statistics cards
        self.stats_cards = {
            "files_scanned": StatsCard("📄 Files Scanned", "0"),
            "matches_found": StatsCard("🎯 Matches Found", "0"),
            "search_time": StatsCard("⏱️ Search Time", "0s"),
            "success_rate": StatsCard("✅ Success Rate", "0%"),
        }

        for card in self.stats_cards.values():
            layout.addWidget(card)

        layout.addStretch()

    def update_stat(self, stat_name, value):
        """Update a specific statistic."""
        if stat_name in self.stats_cards:
            self.stats_cards[stat_name].update_value(value)


class MainTabWidget(QTabWidget):
    """Main content area with tabs."""

    def __init__(self, parent=None):
        super().__init__(parent)
        self.init_ui()

    def init_ui(self):
        # Search tab
        self.search_form = SearchForm()
        self.addTab(self.search_form, "🔍 Search")

        # Results tab
        self.results_display = ResultsDisplay()
        self.addTab(self.results_display, "📋 Results")

    def get_search_form(self):
        """Get the search form component."""
        return self.search_form

    def get_results_display(self):
        """Get the results display component."""
        return self.results_display
