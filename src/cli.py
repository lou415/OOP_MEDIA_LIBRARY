from library import Library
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
            pass
        case "2":
            for item in media_library.list_items():
                print(item)
        case "3":
            pass
        case "4":
            exit = True
            print("*** YOU HAVE EXITED THE PROGRAM ***")