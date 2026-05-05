file_name = "Library.txt"

while True:
    print("\n=== MINI LIBRARY ===")
    print("1. Initialize Library")
    print("2. Add Book")
    print("3. Display Books")
    print("4. Update Book")
    print("5. Delete Book")
    print("6. Search Book")
    print("7. Exit")

    choice = input("Enter choice: ")

    # StudentA  - Initialize file (mode: x / w)
    if choice == "1":
        try:
            with open(file_name, "x") as f:  
                print("Library file created.")
        except FileExistsError:
            with open(file_name, "w") as f:  
                print("Library reset (cleared).")