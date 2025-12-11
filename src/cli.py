# when we open the cli program, what should we expect?
# 1) add item, list all items, search by title, and quit the program.
# 2) we should also be met with an option to choose these items
quit = False
while(quit is not True):
    print("*** WELCOME TO YOUR MEDIA LIBRARY***")
    print("1. Add new item")
    print("2. List all items")
    print("3. Search items by title")
    print("4. Quit")
    user_input = input("What's your choice (1-4)? ")
    if user_input == "4":
        quit = True