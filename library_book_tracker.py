
books = {
    "Python Basics": True,
    "Data Structures": True,
    "Machine Learning": True
}

def display_books():
    print("\n--- Library Books ---")
    for book, available in books.items():
        status = "Available" if available else "Borrowed"
        print(f"{book}: {status}")

while True:
    print("\n1. Display Books")
    print("2. Borrow Book")
    print("3. Return Book")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        display_books()

    elif choice == "2":
        book = input("Enter book name: ")

        if book in books and books[book]:
            books[book] = False
            print("Book borrowed successfully!")
        elif book in books:
            print("Book is already borrowed.")
        else:
            print("Book not found.")

    elif choice == "3":
        book = input("Enter book name: ")

        if book in books and not books[book]:
            books[book] = True
            print("Book returned successfully!")
        else:
            print("Invalid book or book is already available.")

    elif choice == "4":
        print("Thank you for using the Library Tracker!")
        break

    else:
        print("Invalid choice. Try again.")
