# Python Media Library

A command-line application for managing your personal media collection including books, movies, and video games. Built with Python to demonstrate clean object-oriented programming principles and professional software architecture.

## Table of Contents
- [Overview](#overview)
- [Features](#features)
- [Project Structure](#project-structure)
- [Installation](#installation)
- [Usage](#usage)
- [OOP Concepts Demonstrated](#oop-concepts-demonstrated)
- [Data Persistence](#data-persistence)
- [Testing](#testing)
- [Technical Details](#technical-details)
- [Contributing](#contributing)
- [Contact](#contact)

## Overview

This project serves as both a functional media tracking application and an educational resource for learning object-oriented programming in Python. It showcases professional development practices including:

- Clean architecture with separation of concerns
- Comprehensive test coverage (13 passing test cases)
- Type hints and static type checking
- JSON-based data persistence
- Interactive command-line interface
- Input validation and error handling

Perfect for beginner-to-intermediate Python developers looking to understand how OOP principles are applied in real-world applications.

## Features

### Core Functionality
- **Multiple Media Types**: Track books, movies, and video games with type-specific attributes
- **Status Tracking**: Monitor your progress with three status levels:
  - Planned
  - In Progress
  - Completed
- **Rating System**: Rate items on a 1-5 scale
- **Search Capability**: Find items by title with case-insensitive partial matching
- **Data Persistence**: Automatic save/load using JSON file storage
- **Extensible Design**: Easy to add new media types

### Media Type Details

**Books**
- Author, publisher, genre
- Number of pages
- Color (cover)

**Movies**
- Director, producer, cinematographer
- Screenwriters, genre, runtime
- Rotten Tomatoes score

**Video Games**
- Developer, publisher, platform
- Game engine, ESRB rating
- Genre, price

## Project Structure

```
media_library/
│
├── src/
│   ├── __init__.py
│   ├── cli.py                    # Command-line interface and main program
│   ├── library.py                # Library manager class
│   ├── storage.py                # JSON persistence layer
│   └── models/
│       ├── __init__.py
│       ├── media_item.py         # Abstract base class for all media
│       ├── book.py               # Book model with specific attributes
│       ├── movie.py              # Movie model with specific attributes
│       └── video_game.py         # Video game model with specific attributes
│
├── tests/
│   ├── __init__.py
│   ├── conftest.py               # Pytest fixtures and configuration
│   └── test_persistance.py       # Comprehensive persistence tests (13 cases)
│
├── data/
│   └── library.json              # JSON data storage (auto-generated)
│
├── pyrightconfig.json            # Pyright type checker configuration
├── requirements.txt              # Python dependencies
├── .gitignore                    # Git ignore patterns
└── README.md                     # This file
```

## Installation

### Prerequisites
- Python 3.13 or higher
- Git

### Setup Instructions

1. **Clone the repository**
   ```bash
   git clone https://github.com/lou415/media_library.git
   cd media_library
   ```

2. **Create a virtual environment** (recommended)
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies** (optional for development)
   ```bash
   pip install pytest  # For running tests
   ```

## Usage

### Running the Application

Start the interactive CLI:
```bash
python3 src/cli.py
```

### Main Menu Options

```
--- Media Library Menu ---
1. Add a new item
2. List all items
3. Search for an item by title
4. Exit
```

### Adding Media

When selecting "Add a new item", you'll choose the media type:
1. Book
2. Movie
3. Video Game

You'll then be prompted for type-specific information. Press Enter to skip optional fields.

### Example Workflow

```bash
$ python3 src/cli.py

--- Media Library Menu ---
1. Add a new item
2. List all items
3. Search for an item by title
4. Exit
Enter your choice: 1

Which type of item do you want to add?
1. Book
2. Movie
3. Video Game
Enter your choice: 1

Enter the title: The Hobbit
Enter the release year: 1937
Enter the author: J.R.R. Tolkien
Enter the number of pages: 310
...
Book added successfully!
```

### Searching Items

```bash
Enter your choice: 3
Enter the title (or part of it) to search: hobbit

Found 1 item(s):
Book: "The Hobbit" by J.R.R. Tolkien (1937)
  Status: completed | Rating: 5/5
  Pages: 310 | Genre: Fantasy
```

### Data Persistence

Your library is automatically saved to `data/library.json` when you exit the application. It will be loaded automatically the next time you run the program.

## OOP Concepts Demonstrated

### 1. Inheritance
All media types extend the `MediaItem` base class, inheriting common functionality:
```python
class MediaItem:  # Base class
    def __init__(self, title, release_year):
        self.title = title
        self.release_year = release_year

class Book(MediaItem):  # Inherits from MediaItem
    def __init__(self, title, release_year, author, ...):
        super().__init__(title, release_year)
        self.author = author
```

### 2. Encapsulation
Attributes are protected with validation methods:
```python
def update_status(self, new_status: str) -> None:
    valid_statuses = ["planned", "in progress", "completed"]
    if new_status not in valid_statuses:
        raise ValueError(f"Status must be one of {valid_statuses}")
    self.status = new_status
```

### 3. Polymorphism
Each media type implements shared interfaces differently:
```python
# Each subclass provides its own implementation
book.show_info()   # Shows book-specific details
movie.show_info()  # Shows movie-specific details
game.show_info()   # Shows game-specific details
```

### 4. Composition
The `Library` class manages collections of `MediaItem` objects:
```python
class Library:
    def __init__(self):
        self.items = []  # Composed of MediaItem objects

    def add_item(self, item: MediaItem):
        self.items.append(item)
```

### 5. Abstraction
Complex operations are hidden behind simple interfaces:
```python
# Simple interface hides complex JSON serialization
save_library(media_library, "data/library.json")
```

### 6. Type Hints
Full type annotations throughout the codebase:
```python
def find_by_title(self, text: str) -> list[MediaItem]:
    return [item for item in self.items
            if text.lower() in item.title.lower()]
```

## Data Persistence

### Storage Format
Data is stored in JSON format at `data/library.json`:

```json
[
  {
    "title": "The Hobbit",
    "release_year": 1937,
    "status": "completed",
    "rating": 5,
    "type": "book",
    "author": "J.R.R. Tolkien",
    "num_pages": 310,
    "genre": "Fantasy"
  }
]
```

### Features
- **Polymorphic Deserialization**: Automatically reconstructs the correct media type from JSON
- **Graceful Error Handling**: Creates empty library if file doesn't exist
- **Automatic Directory Creation**: Creates parent directories as needed
- **Type Safety**: Validates data during load/save operations

## Testing

### Running Tests

```bash
pytest tests/
```

### Test Coverage

The project includes 13 comprehensive test cases covering:

1. **File Operations**
   - File creation
   - JSON validity
   - Directory creation

2. **Data Integrity**
   - Correct content serialization
   - Round-trip data preservation
   - Empty library handling

3. **Type-Specific Tests**
   - Book serialization/deserialization
   - Movie serialization/deserialization
   - Game serialization/deserialization

4. **Error Handling**
   - Non-existent file handling
   - Unknown type handling
   - Null value management

**Current Status**: All 13 tests passing

### Test Fixtures

Located in `tests/conftest.py`:
- `temp_json_file`: Provides temporary file paths for isolated testing
- `sample_library`: Pre-populated library with sample data

## Technical Details

### Dependencies
- **Python Standard Library**: json, pathlib
- **Development**: pytest (for testing)

### Configuration
- **Python Version**: 3.13+
- **Type Checking**: Pyright (basic mode)
- **Testing Framework**: pytest

### Architecture Patterns
- **Separation of Concerns**: Models, storage, and UI are in separate modules
- **Single Responsibility**: Each class has one clear purpose
- **DRY Principle**: Shared functionality in base class
- **Factory Pattern**: `from_dict()` class methods for object construction

## Contributing

Contributions are welcome! This project is designed to be educational, so improvements that enhance learning value are especially appreciated.

### Areas for Enhancement
- Additional media types (TV shows, podcasts, music albums)
- Advanced search filters (by genre, rating, status)
- Export functionality (CSV, HTML reports)
- GUI interface
- Database backend option
- User authentication for shared libraries

### How to Contribute
1. Fork the repository
2. Create a feature branch (`git checkout -b feature/new-media-type`)
3. Write tests for your changes
4. Ensure all tests pass (`pytest tests/`)
5. Commit your changes (`git commit -m 'Add new media type'`)
6. Push to your branch (`git push origin feature/new-media-type`)
7. Open a Pull Request

## License

This project is open source and available for educational purposes.

## Contact

**Luis Ortega**
- GitHub: [@lou415](https://github.com/lou415?tab=repositories)
- LinkedIn: [luisortega415](https://linkedin.com/in/luisortega415)

---

**Happy Coding!** If you found this project helpful, please consider giving it a star on GitHub.
