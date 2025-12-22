import pytest
import json
from library import Library
from storage import save_library, load_library
from models.book import Book
from models.movie import Movie
from models.video_game import Game


@pytest.fixture
def temp_json_file(tmp_path):
    """Create a temporary JSON file path for testing."""
    return tmp_path / "test_library.json"


@pytest.fixture
def sample_library():
    """Create a sample library with various media items."""
    lib = Library()

    # Add a book
    book = Book(
        title="The Great Gatsby",
        release_year=1925,
        author="F. Scott Fitzgerald",
        num_pages=180,
        color="Green",
        publisher="Scribner",
        genre="Fiction"
    )
    book.update_status("completed")
    book.update_rating(5)
    lib.add_item(book)

    # Add a movie
    movie = Movie(
        title="Inception",
        release_year=2010,
        director="Christopher Nolan",
        cinematographer="Wally Pfister",
        producer="Emma Thomas",
        genre="Sci-Fi",
        runtime=148,
        rtScore=87,
        screenwriters="Christopher Nolan"
    )
    movie.update_status("in progress")
    movie.update_rating(4)
    lib.add_item(movie)

    # Add a game
    game = Game(
        title="The Legend of Zelda: Breath of the Wild",
        release_year=2017,
        dev="Nintendo EPD",
        publisher="Nintendo",
        genre="Action-adventure",
        ESRBrating="E10+",
        engine="Proprietary",
        platform="Nintendo Switch",
        price=59.99
    )
    game.update_status("planned")
    game.update_rating(None)
    lib.add_item(game)

    return lib


def test_save_library_creates_file(sample_library, temp_json_file):
    """Test that save_library creates a JSON file."""
    save_library(sample_library, temp_json_file)
    assert temp_json_file.exists()


def test_save_library_valid_json(sample_library, temp_json_file):
    """Test that save_library creates valid JSON."""
    save_library(sample_library, temp_json_file)

    with temp_json_file.open("r", encoding="utf-8") as f:
        data = json.load(f)

    assert isinstance(data, list)
    assert len(data) == 3


def test_save_library_correct_content(sample_library, temp_json_file):
    """Test that save_library saves correct content."""
    save_library(sample_library, temp_json_file)

    with temp_json_file.open("r", encoding="utf-8") as f:
        data = json.load(f)

    # Check book
    assert data[0]["type"] == "book"
    assert data[0]["title"] == "The Great Gatsby"
    assert data[0]["author"] == "F. Scott Fitzgerald"
    assert data[0]["status"] == "completed"
    assert data[0]["rating"] == 5

    # Check movie
    assert data[1]["type"] == "movie"
    assert data[1]["title"] == "Inception"
    assert data[1]["director"] == "Christopher Nolan"
    assert data[1]["status"] == "in progress"
    assert data[1]["rating"] == 4

    # Check game
    assert data[2]["type"] == "game"
    assert data[2]["title"] == "The Legend of Zelda: Breath of the Wild"
    assert data[2]["dev"] == "Nintendo EPD"
    assert data[2]["status"] == "planned"
    assert data[2]["rating"] is None


def test_load_library_nonexistent_file(temp_json_file):
    """Test that load_library returns empty library when file doesn't exist."""
    loaded_lib = load_library(temp_json_file)
    assert isinstance(loaded_lib, Library)
    assert len(loaded_lib.library_list) == 0


def test_load_library_reads_data(sample_library, temp_json_file):
    """Test that load_library reads data correctly."""
    save_library(sample_library, temp_json_file)
    loaded_lib = load_library(temp_json_file)

    assert len(loaded_lib.library_list) == 3


def test_load_library_book_data(sample_library, temp_json_file):
    """Test that load_library correctly loads book data."""
    save_library(sample_library, temp_json_file)
    loaded_lib = load_library(temp_json_file)

    book = loaded_lib.library_list[0]
    assert isinstance(book, Book)
    assert book.title == "The Great Gatsby"
    assert book.release_year == 1925
    assert book.author == "F. Scott Fitzgerald"
    assert book.num_pages == 180
    assert book.color == "Green"
    assert book.publisher == "Scribner"
    assert book.genre == "Fiction"
    assert book.status == "completed"
    assert book.rating == 5


def test_load_library_movie_data(sample_library, temp_json_file):
    """Test that load_library correctly loads movie data."""
    save_library(sample_library, temp_json_file)
    loaded_lib = load_library(temp_json_file)

    movie = loaded_lib.library_list[1]
    assert isinstance(movie, Movie)
    assert movie.title == "Inception"
    assert movie.release_year == 2010
    assert movie.director == "Christopher Nolan"
    assert movie.cinematographer == "Wally Pfister"
    assert movie.producer == "Emma Thomas"
    assert movie.genre == "Sci-Fi"
    assert movie.runtime == 148
    assert movie.rtScore == 87
    assert movie.screenwriters == "Christopher Nolan"
    assert movie.status == "in progress"
    assert movie.rating == 4


def test_load_library_game_data(sample_library, temp_json_file):
    """Test that load_library correctly loads game data."""
    save_library(sample_library, temp_json_file)
    loaded_lib = load_library(temp_json_file)

    game = loaded_lib.library_list[2]
    assert isinstance(game, Game)
    assert game.title == "The Legend of Zelda: Breath of the Wild"
    assert game.release_year == 2017
    assert game.dev == "Nintendo EPD"
    assert game.publisher == "Nintendo"
    assert game.genre == "Action-adventure"
    assert game.ESRBrating == "E10+"
    assert game.engine == "Proprietary"
    assert game.platform == "Nintendo Switch"
    assert game.price == 59.99
    assert game.status == "planned"
    assert game.rating is None


def test_round_trip_data_integrity(sample_library, temp_json_file):
    """Test that saving and loading preserves all data."""
    save_library(sample_library, temp_json_file)
    loaded_lib = load_library(temp_json_file)

    # Compare the number of items
    assert len(loaded_lib.library_list) == len(sample_library.library_list)

    # Compare each item's show_info output
    original_info = sample_library.list_items()
    loaded_info = loaded_lib.list_items()

    for orig, loaded in zip(original_info, loaded_info):
        assert orig == loaded


def test_empty_library(temp_json_file):
    """Test saving and loading an empty library."""
    empty_lib = Library()
    save_library(empty_lib, temp_json_file)

    loaded_lib = load_library(temp_json_file)
    assert len(loaded_lib.library_list) == 0


def test_library_with_none_values(temp_json_file):
    """Test that items with None values are handled correctly."""
    lib = Library()
    book = Book(title="Minimal Book", release_year=2020)
    lib.add_item(book)

    save_library(lib, temp_json_file)
    loaded_lib = load_library(temp_json_file)

    loaded_book = loaded_lib.library_list[0]
    assert isinstance(loaded_book, Book)
    assert loaded_book.title == "Minimal Book"
    assert loaded_book.release_year == 2020
    assert loaded_book.author is None
    assert loaded_book.num_pages is None
    assert loaded_book.status == "planned"
    assert loaded_book.rating is None


def test_unknown_type_in_json(temp_json_file):
    """Test that unknown item types are safely skipped."""
    # Manually create JSON with an unknown type
    data = [
        {"type": "book", "title": "Test Book", "release_year": 2020},
        {"type": "unknown_type", "title": "Unknown", "release_year": 2021},
        {"type": "movie", "title": "Test Movie", "release_year": 2022}
    ]

    with temp_json_file.open("w", encoding="utf-8") as f:
        json.dump(data, f)

    loaded_lib = load_library(temp_json_file)

    # Should only load book and movie, skipping unknown type
    assert len(loaded_lib.library_list) == 2
    assert isinstance(loaded_lib.library_list[0], Book)
    assert isinstance(loaded_lib.library_list[1], Movie)


def test_save_creates_parent_directories(tmp_path):
    """Test that save_library creates parent directories if they don't exist."""
    nested_path = tmp_path / "level1" / "level2" / "library.json"
    lib = Library()
    book = Book(title="Test", release_year=2020)
    lib.add_item(book)

    save_library(lib, nested_path)

    assert nested_path.exists()
    assert nested_path.parent.exists()