# File Search Assistant

A powerful file search tool that allows you to search for content within various file types including Python files, text files, and more.

## Features

- Search content within multiple file formats
- User-friendly interface
- Fast and efficient file processing
- Support for Python files, text files, and other formats

## Installation

### Prerequisites

- Python 3.8 or higher
- uv package manager

### Setup

1. Clone or download this repository
2. Navigate to the project directory
3. Install dependencies using uv:

```bash
uv sync
```

## Usage

### Running the Application

```bash
uv run app.py
```

### Creating an Executable

To create a standalone executable file:

```bash
uv run python -m PyInstaller --noconfirm --windowed --onefile --icon "icon.ico" --add-data "icon.ico;." --name "File Search Assistant" app.py
```

Find your executable in the `dist/` folder after the build process completes.

## Project Structure

```
file-search-assistant/
├── app.py              # Main application file
├── requirements.txt    # Python dependencies
├── pyproject.toml     # Project configuration
├── ui/                # User interface components
│   ├── components.py  # UI components
│   └── styles.py      # Styling definitions
└── utils/             # Utility modules
    ├── any_file_reader.py  # Generic file reader
    ├── py_file_reader.py   # Python file reader
    └── txt_file_reader.py  # Text file reader
```

## Development

### Dependencies

This project uses uv for dependency management. All dependencies are defined in `pyproject.toml`.

### Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## License

This project is open source. Please check the license file for more details.
