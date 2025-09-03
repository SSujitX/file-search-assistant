"""Stylesheet definitions for the File Search Assistant application."""


class AppStyles:
    """Main application styles organized by component."""

    @staticmethod
    def get_main_window_style():
        """Returns the main window styling."""
        return """
            QMainWindow {
                background-color: #1a1f2e;
                min-width: 1200px;
                min-height: 800px;
                color: #e8eaed;
            }
        """

    @staticmethod
    def get_sidebar_style():
        """Returns the sidebar styling."""
        return """
            QWidget#sidebar {
                background-color: #252b3d;
                border-right: 1px solid #3a4356;
                min-width: 320px;
                max-width: 320px;
                padding: 16px;
            }
            QWidget#sidebar QPushButton {
                text-align: left;
                color: #b8c5d6;
                background-color: transparent;
                border: none;
                padding: 12px 16px;
                font-size: 14px;
                font-weight: 500;
                border-radius: 8px;
                margin: 2px 0;
            }
            QWidget#sidebar QPushButton:hover {
                background-color: #2d3548;
                color: #e8eaed;
            }
            QWidget#sidebar QPushButton:pressed {
                background-color: #1e2332;
            }
            QWidget#sidebar QPushButton:checked {
                background-color: #4a90e2;
                color: #ffffff;
                font-weight: 600;
            }
        """

    @staticmethod
    def get_content_area_style():
        """Returns the main content area styling."""
        return """
            QWidget#content_area {
                background-color: #1a1f2e;
                padding: 24px;
            }
        """

    @staticmethod
    def get_right_panel_style():
        """Returns the right panel styling."""
        return """
            QWidget#right_panel {
                background: rgba(0, 0, 0, 0.2);
                border-left: 1px solid rgba(255, 255, 255, 0.1);
                border-radius: 8px;
            }
        """

    @staticmethod
    def get_header_style():
        """Returns the header section styling."""
        return """
            QWidget#header {
                background-color: #252b3d;
                border-bottom: 1px solid #3a4356;
                padding: 20px 24px;
                min-height: 80px;
            }
            QLabel#title {
                font-size: 24px;
                font-weight: 700;
                color: #e8eaed;
                margin: 0;
            }
            QLabel#subtitle {
                font-size: 14px;
                color: #b8c5d6;
                margin: 4px 0 0 0;
            }
        """

    @staticmethod
    def get_tab_widget_style():
        """Returns the tab widget styling."""
        return """
            QTabWidget::pane {
                border: 1px solid #3a4356;
                border-radius: 12px;
                background-color: #252b3d;
                padding: 8px;
                margin-top: 4px;
            }
            QTabBar::tab {
                background-color: #1a1f2e;
                color: #b8c5d6;
                padding: 12px 20px;
                margin-right: 4px;
                border-top-left-radius: 8px;
                border-top-right-radius: 8px;
                font-weight: 500;
                font-size: 14px;
                border: 1px solid #3a4356;
                border-bottom: none;
                min-width: 100px;
            }
            QTabBar::tab:selected {
                background-color: #252b3d;
                color: #4a90e2;
                font-weight: 600;
                border-bottom: 2px solid #4a90e2;
            }
            QTabBar::tab:hover {
                background-color: #2d3548;
                color: #e8eaed;
            }
            QTabBar::tab:!selected {
                margin-top: 2px;
            }
        """


class FormStyles:
    """Form element styles."""

    @staticmethod
    def get_button_style():
        """Returns the button styling."""
        return """
            QPushButton {
                background-color: #4a90e2;
                color: #ffffff;
                border: none;
                border-radius: 8px;
                padding: 10px 20px;
                font-size: 14px;
                font-weight: 500;
                min-width: 100px;
                min-height: 36px;
            }
            QPushButton:hover {
                background-color: #357abd;
                color: #ffffff;
            }
            QPushButton:pressed {
                background-color: #2a5d8f;
            }
            QPushButton:disabled {
                background-color: #3a4356;
                color: #6c757d;
            }
            QPushButton#cancel_button {
                background-color: #5a6c7d;
                color: #ffffff;
            }
            QPushButton#cancel_button:hover {
                background-color: #495663;
            }
            QPushButton#cancel_button:pressed {
                background-color: #3a4356;
            }
        """

    @staticmethod
    def get_input_style():
        """Returns the input field styling."""
        return """
            QLineEdit {
                background-color: #2d3548;
                border: 1px solid #3a4356;
                border-radius: 8px;
                padding: 12px 16px;
                font-size: 14px;
                color: #e8eaed;
                selection-background-color: #4a90e2;
            }
            QLineEdit:focus {
                border: 2px solid #4a90e2;
                outline: none;
                background-color: #252b3d;
            }
            QLineEdit:hover {
                border: 1px solid #5a6c7d;
                background-color: #252b3d;
            }
            QSpinBox {
                background-color: #2d3548;
                border: 1px solid #3a4356;
                border-radius: 8px;
                padding: 8px 12px;
                font-size: 14px;
                color: #e8eaed;
            }
            QSpinBox:focus {
                border: 2px solid #4a90e2;
                background-color: #252b3d;
            }
        """

    @staticmethod
    def get_textarea_style():
        """Returns the textarea styling."""
        return """
            QTextEdit {
                background: rgba(255, 255, 255, 0.95);
                border: 1px solid rgba(255, 255, 255, 0.3);
                border-radius: 6px;
                padding: 8px;
                color: #1a1a1a;
                font-size: 11px;
                font-family: 'Consolas', 'Monaco', monospace;
                selection-background-color: #3b82f6;
                selection-color: #ffffff;
            }
            QTextEdit:focus {
                border: 2px solid #3b82f6;
                background: rgba(255, 255, 255, 0.98);
            }
            QTextEdit[objectName="logs_text"] {
                background: rgba(0, 0, 0, 0.8);
                color: #00ff00;
                font-family: 'Consolas', 'Monaco', monospace;
                font-size: 10px;
                border: 1px solid rgba(255, 255, 255, 0.2);
            }
        """

    @staticmethod
    def get_checkbox_style():
        """Returns the checkbox styling."""
        return """
            QCheckBox {
                color: #e8eaed;
                font-size: 14px;
                font-weight: 500;
                spacing: 12px;
                padding: 4px;
            }
            QCheckBox::indicator {
                width: 20px;
                height: 20px;
                border: 2px solid #4a90e2;
                border-radius: 6px;
                background-color: #2d3548;
            }
            QCheckBox::indicator:checked {
                background-color: #4a90e2;
                border: 2px solid #4a90e2;
                image: url(data:image/svg+xml;base64,PHN2ZyB3aWR0aD0iMTYiIGhlaWdodD0iMTYiIHZpZXdCb3g9IjAgMCAxNiAxNiIgZmlsbD0ibm9uZSIgeG1sbnM9Imh0dHA6Ly93d3cudzMub3JnLzIwMDAvc3ZnIj4KPHBhdGggZD0iTTEzIDRMNiAxMUwzIDgiIHN0cm9rZT0iI2ZmZmZmZiIgc3Ryb2tlLXdpZHRoPSIyLjUiIHN0cm9rZS1saW5lY2FwPSJyb3VuZCIgc3Ryb2tlLWxpbmVqb2luPSJyb3VuZCIvPgo8L3N2Zz4K);
            }
            QCheckBox::indicator:hover {
                border: 2px solid #5ba3f5;
                background-color: #3a4356;
            }
            QCheckBox::indicator:checked:hover {
                background-color: #5ba3f5;
                border: 2px solid #5ba3f5;
            }
        """

    @staticmethod
    def get_combobox_style():
        """Returns the combo box styling."""
        return """
            QComboBox {
                background-color: #2d3548;
                border: 1px solid #3a4356;
                border-radius: 8px;
                padding: 8px 12px;
                font-size: 14px;
                color: #e8eaed;
                min-width: 120px;
            }
            QComboBox:hover {
                border-color: #5a6c7d;
                background-color: #252b3d;
            }
            QComboBox:focus {
                border-color: #4a90e2;
                outline: none;
                background-color: #252b3d;
            }
            QComboBox::drop-down {
                border: none;
                width: 20px;
            }
            QComboBox::down-arrow {
                image: url(data:image/svg+xml;base64,PHN2ZyB3aWR0aD0iMTIiIGhlaWdodD0iOCIgdmlld0JveD0iMCAwIDEyIDgiIGZpbGw9Im5vbmUiIHhtbG5zPSJodHRwOi8vd3d3LnczLm9yZy8yMDAwL3N2ZyI+CjxwYXRoIGQ9Ik0xIDFMNiA2TDExIDEiIHN0cm9rZT0iI2U4ZWFlZCIgc3Ryb2tlLXdpZHRoPSIyIiBzdHJva2UtbGluZWNhcD0icm91bmQiIHN0cm9rZS1saW5lam9pbj0icm91bmQiLz4KPC9zdmc+Cg==);
                width: 12px;
                height: 8px;
            }
            QComboBox QAbstractItemView {
                background-color: #252b3d;
                border: 1px solid #3a4356;
                border-radius: 8px;
                selection-background-color: #4a90e2;
                selection-color: #ffffff;
                color: #e8eaed;
                outline: none;
            }
        """

    @staticmethod
    def get_groupbox_style():
        """Returns the group box styling."""
        return """
            QGroupBox {
                font-size: 16px;
                font-weight: 600;
                color: #b8c5d6;
                border: 1px solid #3a4356;
                border-radius: 12px;
                margin: 8px;
                padding: 16px;
                background-color: #252b3d;
            }
            QGroupBox::title {
                subcontrol-origin: margin;
                left: 12px;
                padding: 0 8px;
                color: #e8eaed;
                font-weight: 600;
                font-size: 14px;
                background-color: #252b3d;
            }
        """

    @staticmethod
    def get_spinbox_style():
        """Returns the spinbox styling."""
        return """
            QSpinBox {
                background: rgba(255, 255, 255, 0.1);
                border: 1px solid rgba(255, 255, 255, 0.2);
                border-radius: 6px;
                padding: 4px 8px;
                color: #ffffff;
                font-size: 12px;
                min-height: 16px;
            }
            QSpinBox:focus {
                border: 2px solid #4facfe;
                background: rgba(79, 172, 254, 0.1);
            }
        """


class ComponentStyles:
    """Specialized component styles."""

    @staticmethod
    def get_tree_widget_style():
        """Returns the tree widget styling."""
        return """
            QTreeWidget {
                background: rgba(255, 255, 255, 0.95);
                border: 1px solid rgba(255, 255, 255, 0.3);
                border-radius: 8px;
                color: #1a1a1a;
                font-size: 12px;
                selection-background-color: #3b82f6;
                selection-color: #ffffff;
                alternate-background-color: rgba(0, 0, 0, 0.02);
            }
            QTreeWidget::item {
                padding: 4px;
                border-bottom: 1px solid rgba(0, 0, 0, 0.05);
            }
            QTreeWidget::item:hover {
                background: rgba(59, 130, 246, 0.1);
            }
            QTreeWidget::item:selected {
                background: #3b82f6;
                color: #ffffff;
            }
        """

    @staticmethod
    def get_progress_bar_style():
        """Returns the progress bar styling."""
        return """
            QProgressBar {
                border: 1px solid rgba(255, 255, 255, 0.2);
                border-radius: 8px;
                background: rgba(255, 255, 255, 0.1);
                text-align: center;
                color: #ffffff;
                font-weight: 600;
            }
            QProgressBar::chunk {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                    stop:0 #4facfe, stop:1 #00f2fe);
                border-radius: 7px;
            }
        """

    @staticmethod
    def get_stats_card_style():
        """Returns the statistics card styling."""
        return """
            QWidget.stats-card {
                background: rgba(255, 255, 255, 0.95);
                border: 1px solid rgba(255, 255, 255, 0.3);
                border-radius: 8px;
                padding: 8px;
            }
            QWidget.stats-card QLabel {
                color: #1a1a1a;
            }
            QWidget.stats-card QLabel.stat-label {
                font-size: 10px;
                font-weight: 500;
                margin-bottom: 2px;
                color: #666666;
            }
            QWidget.stats-card QLabel.stat-value {
                font-size: 14px;
                font-weight: 700;
                color: #3b82f6;
                margin-top: 2px;
            }
        """

    @staticmethod
    def get_results_style():
        """Returns the results display styling."""
        return """
            QTextEdit {
                background-color: #252b3d;
                border: 1px solid #3a4356;
                border-radius: 12px;
                padding: 16px;
                font-family: 'Segoe UI', 'Arial', sans-serif;
                font-size: 13px;
                color: #e8eaed;
                selection-background-color: #4a90e2;
            }
            QTextEdit[objectName="logs_text"] {
                background-color: #1a1f2e;
                color: #68d391;
                border: 1px solid #3a4356;
                font-family: 'Consolas', 'Monaco', monospace;
            }
            QTreeWidget {
                background-color: #252b3d;
                border: 1px solid #3a4356;
                border-radius: 12px;
                alternate-background-color: #2d3548;
                selection-background-color: #4a90e2;
                font-size: 13px;
                color: #b8c5d6;
                padding: 8px;
            }
            QTreeWidget::item {
                padding: 8px;
                border-bottom: 1px solid #3a4356;
            }
            QTreeWidget::item:selected {
                background-color: #4a90e2;
                color: #ffffff;
            }
            QWidget.stats-card {
                background-color: #252b3d;
                border: 1px solid #3a4356;
                border-radius: 12px;
                padding: 16px;
                margin: 6px;
            }
        """


class LabelStyles:
    """Label-specific styles."""

    @staticmethod
    def get_label_style():
        """Returns the label styling."""
        return """
            QLabel {
                color: #b8c5d6;
                font-size: 14px;
                font-weight: 500;
                margin-bottom: 6px;
            }
        """

    @staticmethod
    def get_title_style():
        """Returns the title label styling."""
        return """
            QLabel.title {
                font-size: 24px;
                font-weight: 700;
                color: #e8eaed;
                margin-bottom: 4px;
            }
        """

    @staticmethod
    def get_subtitle_style():
        """Returns the subtitle label styling."""
        return """
            QLabel.subtitle {
                font-size: 13px;
                color: #b8c5d6;
                font-weight: 400;
                margin-bottom: 8px;
            }
        """

    @staticmethod
    def get_section_title_style():
        """Returns the section title styling."""
        return """
            QLabel.section-title {
                font-size: 14px;
                font-weight: 600;
                color: #4a90e2;
                margin-bottom: 6px;
            }
        """


class DialogStyles:
    """Dialog and popup styles."""

    @staticmethod
    def get_message_box_style():
        """Returns the message box styling."""
        return """
            QMessageBox {
                background-color: #252b3d;
                color: #e8eaed;
                border: 1px solid #3a4356;
                border-radius: 12px;
                min-width: 400px;
                max-width: 600px;
            }
            QMessageBox QLabel {
                color: #e8eaed;
                font-size: 14px;
                padding: 8px;
                background-color: transparent;
            }
            QMessageBox QPushButton {
                background-color: #4a90e2;
                color: #ffffff;
                border: none;
                border-radius: 8px;
                padding: 8px 16px;
                font-size: 14px;
                font-weight: 500;
                min-width: 80px;
                min-height: 32px;
            }
            QMessageBox QPushButton:hover {
                background-color: #357abd;
            }
            QMessageBox QPushButton:pressed {
                background-color: #2a5d8f;
            }
            QMessageBox QFrame {
                background-color: #252b3d;
                border: none;
            }
        """


class StyleManager:
    """Main style manager that combines all styles."""

    @staticmethod
    def get_complete_stylesheet():
        """Returns the complete application stylesheet."""
        styles = []

        # App styles
        styles.append(AppStyles.get_main_window_style())
        styles.append(AppStyles.get_sidebar_style())
        styles.append(AppStyles.get_content_area_style())
        styles.append(AppStyles.get_right_panel_style())
        styles.append(AppStyles.get_header_style())
        styles.append(AppStyles.get_tab_widget_style())

        # Form styles
        styles.append(FormStyles.get_button_style())
        styles.append(FormStyles.get_input_style())
        styles.append(FormStyles.get_textarea_style())
        styles.append(FormStyles.get_checkbox_style())
        styles.append(FormStyles.get_combobox_style())
        styles.append(FormStyles.get_groupbox_style())
        styles.append(FormStyles.get_spinbox_style())

        # Component styles
        styles.append(ComponentStyles.get_tree_widget_style())
        styles.append(ComponentStyles.get_progress_bar_style())
        styles.append(ComponentStyles.get_stats_card_style())
        styles.append(ComponentStyles.get_results_style())

        # Label styles
        styles.append(LabelStyles.get_label_style())
        styles.append(LabelStyles.get_title_style())
        styles.append(LabelStyles.get_subtitle_style())
        styles.append(LabelStyles.get_section_title_style())

        # Dialog styles
        styles.append(DialogStyles.get_message_box_style())

        return "\n".join(styles)

    @staticmethod
    def get_special_button_style(button_type):
        """Returns special button styles for specific use cases."""
        if button_type == "primary":
            return """
                QPushButton {
                    background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                        stop:0 #4facfe, stop:1 #00f2fe);
                    color: white;
                    font-weight: 700;
                    min-width: 150px;
                    min-height: 32px;
                    border-radius: 8px;
                }
                QPushButton:hover {
                    background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                        stop:0 #667eea, stop:1 #764ba2);
                }
            """
        elif button_type == "secondary":
            return """
                QPushButton {
                    background: rgba(255, 255, 255, 0.1);
                    border: 1px solid rgba(255, 255, 255, 0.3);
                    color: white;
                    font-weight: 700;
                    min-width: 150px;
                    min-height: 32px;
                    border-radius: 8px;
                }
                QPushButton:hover {
                    background: rgba(255, 255, 255, 0.2);
                }
            """
        return FormStyles.get_button_style()
