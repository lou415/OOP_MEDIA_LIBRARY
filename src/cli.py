from library import Library
from models.book import Book
from models.movie import Movie
from models.video_game import Game
from models.media_item import MediaItem

# ==================== HELPER FUNCTIONS ====================

def get_optional_int(prompt):
    """Get an optional integer input from user with error handling."""
    while True:
        value = input(prompt)
        if value == "":
            return None
        try:
            return int(value)
        except ValueError:
            print("Invalid input. Please enter a number or press Enter to skip.")

def get_required_int(prompt):
    """Get a required integer input from user with error handling."""
    while True:
        value = input(prompt)
        try:
            return int(value)
        except ValueError:
            print("Invalid input. Please enter a valid number.")

def get_optional_string(prompt):
    """Get an optional string input from user."""
    value = input(prompt)
    return value if value else None

def get_valid_status():
    """Get a valid status from user with validation."""
    valid_statuses = ['planned', 'in progress', 'completed']
    print(f"Valid status options: {', '.join(valid_statuses)}")

    while True:
        status = input("Status: ").lower()
        if status in valid_statuses:
            return status
        print(f"Invalid status. Please choose from: {', '.join(valid_statuses)}")

def get_rating():
    """Get a valid rating (1-5) from user with validation."""
    while True:
        rating_input = input("Rating (1-5) or press Enter to skip: ")
        if rating_input == "":
            return None
        try:
            rating = int(rating_input)
            if 1 <= rating <= 5:
                return rating
            print("Rating must be between 1 and 5.")
        except ValueError:
            print("Invalid input. Please enter a number between 1 and 5.")

def add_book_to_library(media_library):
    """Handle the process of adding a book to the library."""
    try:
        title = input("Title: ")
        release_year = get_required_int("Release year: ")
        status = get_valid_status()
        rating = get_rating()
        author = input("Author: ")
        number_of_pages = get_optional_int("Number of pages (press Enter to skip): ")
        color = get_optional_string("Color (press Enter to skip): ")
        publisher = get_optional_string("Publisher (press Enter to skip): ")
        genre = get_optional_string("Genre (press Enter to skip): ")

        new_book = Book(
            title=title,
            release_year=release_year,
            author=author,
            publisher=publisher,
            color=color,
            num_pages=number_of_pages,
            genre=genre
        )

        new_book.update_status(status)
        new_book.update_rating(rating)

        media_library.add_item(new_book)
        print("Book added to your library!")
    except KeyboardInterrupt:
        print("\nBook creation cancelled.")

def add_movie_to_library(media_library):
    """Handle the process of adding a movie to the library."""
    try:
        title = input("Title: ")
        release_year = get_required_int("Release year: ")
        status = get_valid_status()
        rating = get_rating()
        director = input("Director: ")
        cinematographer = input("Cinematographer: ")
        producer = input("Producer: ")
        genre = input("Genre: ")
        runtime = get_optional_int("Runtime (minutes) (press Enter to skip): ")
        rtScore = get_optional_int("Rotten Tomatoes score (press Enter to skip): ")
        screenwriters = input("Screenwriter(s): ")

        new_movie = Movie(
            title=title,
            release_year=release_year,
            director=director,
            cinematographer=cinematographer,
            producer=producer,
            genre=genre,
            runtime=runtime,
            rtScore=rtScore,
            screenwriters=screenwriters
        )

        new_movie.update_rating(rating)
        new_movie.update_status(status)

        media_library.add_item(new_movie)
        print("Movie added to your media library!")
    except KeyboardInterrupt:
        print("\nMovie creation cancelled.")
        
def add_game_to_library(media_library):
    """Handle the process of adding a new video game to the library."""
    try:
        title = input("Title: ")
        release_year = get_required_int("Release year: ")
        status = get_valid_status()
        rating = get_rating()
        dev = get_optional_string("Developer (press Enter to skip): ")
        publisher = get_optional_string("Publisher (press Enter to skip): ")
        genre = get_optional_string("Genre (press Enter to skip): ")
        ESRBrating = get_optional_string("ESRB Rating (press Enter to skip): ")
        engine = get_optional_string("Engine (press Enter to skip): ")
        platform = get_optional_string("Platform (press Enter to skip): ")
        price = get_optional_int("Price (press Enter to skip): ")

        new_game = Game(
            title=title,
            release_year=release_year,
            dev=dev,
            publisher=publisher,
            genre=genre,
            ESRBrating=ESRBrating,
            engine=engine,
            platform=platform,
            price=price
        )

        new_game.update_rating(rating)
        new_game.update_status(status)

        media_library.add_item(new_game)
        print("Video game added to your media library!")
    except KeyboardInterrupt:
        print("\nVideo game creation cancelled.")

# ==================== MAIN PROGRAM ====================
from storage import load_library, save_library
media_library = load_library()
# media_library = Library

running = True
while running:
    print("*** WELCOME TO YOUR MEDIA LIBRARY***")
    print("1. Add new item")
    print("2. List all items")
    print("3. Search items by title")
    print("4. Exit")

    user_input = input("What's your choice (1-4)? ")

    match user_input:
        case "1":
            print("What type of item would you like to add?")
            print("1. Book")
            print("2. Movie")
            print("3. Video Game")
            item_choice = input("Choose an option (1-3): ")

            if item_choice == "1":
                add_book_to_library(media_library)
            elif item_choice == "2":
                add_movie_to_library(media_library)
            elif item_choice == "3":
                add_game_to_library(media_library)
            else:
                print("Invalid option.")

        case "2":
            for item in media_library.list_items():
                print(item)

        case "3":
            prompt = input("Type the name of the item you'd like to search: ").strip()
            
            if not prompt:
                print("Please enter a title to look for: ")
                continue
            
            result = media_library.find_by_title(prompt)
            if not result:
                print("No matches were found")
            else:
                for item in result:
                    print(item)
                
        case "4":
            save_library(media_library)
            running = False
            print("*** YOU HAVE EXITED THE PROGRAM ***")