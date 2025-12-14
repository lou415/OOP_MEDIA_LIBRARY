from library import Library
from models.book import Book
from models.movie import Movie
media_library = Library()

exit = False
while(not exit):
    print("*** WELCOME TO YOUR MEDIA LIBRARY***")
    print("1. Add new item")
    print("2. List all items")
    print("3. Search items by title")
    print("4. Exit")
    
    user_input = input("What's your choice (1-4)? ")
    # update with a match case statement for better readability
    match user_input:
        case "1":
            valid_items = ["Book", "Movie", "Video Game"]
            print("What type of item would you like to add?")
            print("1. Book")
            print("2. Movie")
            print("3. Video Game")
            item_choice = input("Choose and option (1-3): ")
            
            if item_choice == "1":
                title = input("Title: ")
                release_year_input = input("Release year: ")
                release_year = int(release_year_input)
                
                print("Here are the valid status': planned, in progress, or completed")
                status = input("Status: ")
                
                rating_input = input("Rate book 1-5, or leave blank by pressing Enter: ")
                if rating_input == "":
                    rating = None
                else:
                    rating = int(rating_input)
                    
                author = input("Author: ")

                pages_input = input("Number of pages (press Enter to skip): ")
                if pages_input == "":
                    number_of_pages = None
                else:
                    number_of_pages = int(pages_input)

                color_input = input("Color (press Enter to skip): ")
                if color_input == "":
                    color = None
                else:
                    color = color_input

                publisher_input = input("Publisher (press Enter to skip): ")
                if publisher_input == "":
                    publisher = None
                else:
                    publisher = publisher_input

                genre_input = input("Genre (press Enter to skip): ")
                if genre_input == "":
                    genre = None
                else:
                    genre = genre_input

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
                
# -------------------------MOVIE MEDIA ITEM----------------------------------------------------------------------- 

            elif item_choice == "2":
                title = input("Title: ")
                release_year_input_movie = input("Release year: ")
                release_year_movie = int(release_year_input_movie)
                
                print("Here are the valid status': planned, in progress, completed")
                status = input("Status: ")
                
                movie_rating_input = input("Movie rating (1-5) (press Enter to skip): ")
                if movie_rating_input == "":
                    movie_rating = None
                else:
                    movie_rating = int(movie_rating_input)
                    
                director = input("Director: ")
                
                cinematographer = input("Cinematographer: ")
                
                producer = input("Producer: ")
                
                movie_genre = input("Movie genre: ")
                
                runtime_input = input("Runtime: ")
                if runtime_input == "":
                    runtime = None
                else:
                    runtime = int(runtime_input)
                    
                rtScore_input = input("Rotten Tomato score: ")
                if rtScore_input == "":
                    rtScore = None
                else:
                    rtScore = int(rtScore_input)
                    
                screenwriters = input("Screenwriter(s): ")
                
                new_movie = Movie(
                    title=title,
                    release_year=release_year_movie,
                    status=status,
                    rating=movie_rating,
                    director=director,
                    cinematographer=cinematographer,
                    producer=producer,
                    genre=movie_genre,
                    runtime=runtime,
                    rtScore=rtScore,
                    screenwriters=screenwriters
                )
                
                new_movie.update_rating(movie_rating)
                new_movie.update_status(status)
                
                media_library.add_item(new_movie)
                print("Movie added to your media library!")
        case "2":
            for item in media_library.list_items():
                print(item)
        case "3":
            pass
        case "4":
            exit = True
            print("*** YOU HAVE EXITED THE PROGRAM ***")