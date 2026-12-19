# books = ["Python", "MySQL"]

# option = int(input('''Enter the your choice for 
#                    1.Add Book 
#                    2.Remove a Book 
#                    3. Display a Book
#                    4.Issue a book
#                    5.Return a book
#                    '''))

# if option == 1:
#     name=input("Enter the name of the book to Update")
#     books.append(name)
#     print(books)
# elif option == 2:
#     name = input("Enter the name of the book to remove")
#     books.remove(name)
# elif option == 3:
#     print(books)
# elif option == 4:
#     name = input("Enter the name of the book to Issue")
#     for i in books:
#             if i==name:
#                 print("Book is Available")
#                 books.remove(name)
#                 print(books)
#             else:
#                 print("book is not available")
#                 print(books)
# elif option == 5:
#     name = input("Enetr the name of the returned Book")
#     books.append(name)
#     print(books)
# else:
#     print("Enter the correct Choice")


# books = []
# while 1:
#     class Library():
#         # Adding a Book
#         def update(self):
#             book = input("Enter the name of the book to Update")
#             books.append(book)
#             print("Successfully Added the book to Library")
#             print(books)
        
#         # Removing a Book
#         def delete(self):
#             book = input("Enter the book name to delete")
#             if book in books:
#                 books.remove(book)
#                 print("Successfully Removed Boook from library")
#                 print(books)
#             else:
#                 print("Book is not the Library")

#         # displaying the library books
#         def Display(self):
#             print(books)
        
#         # Issuesing the book
#         def Issue(self):
#             book = input("Enter the name of the book to Issue")
#             if book in books:
#                 print("Here is Your Book",book)
#                 books.remove(book)
#                 print(books)
#             else:
#                 print(f"The Book{book} is not available")
        
#         # Returning the book
#         def Return(self):
#             book = input("Enter the name of the book returned")
#             books.append(book)
#             print(books)


#     a=Library()
#     option = int(input('''Enter the your choice for 
#                     1.Add Book 
#                     2.Remove a Book 
#                     3.Display a Book
#                     4.Issue a book
#                     5.Return a book
#                     '''))

#     if option == 1:
#         a.update()
#     elif option == 2:
#         a.delete()
#     elif option == 3:
#         a.Display()
#     elif option == 4:
#         a.Issue()
#     elif option == 5:
#         a.Return()
#     else:
#         print("Enter the correct Choice")

books = []

class Library:

    # Adding a Book
    def update(self):
        book = input("Enter the name of the book to add: ")
        books.append(book)
        print("Successfully Added the Book to Library")
        print(books)

    # Removing a Book
    def delete(self):
        book = input("Enter the book name to delete: ")

        if book in books:
            books.remove(book)
            print("Successfully Removed Book from Library")
            print(books)
        else:
            print("Book is not in the Library")

    # Displaying Books
    def Display(self):
        print("Available Books:", books)

    # Issuing a Book
    def Issue(self):
        book = input("Enter the name of the book to issue: ")

        if book in books:
            print("Here is Your Book:", book)
            books.remove(book)
            print(books)
        else:
            print(f"The book {book} is not available")

    # Returning a Book
    def Return(self):
        book = input("Enter the name of the returned book: ")
        books.append(book)
        print("Book Returned Successfully")
        print(books)


a = Library()

while True:

    option = int(input("""
                       Enter your choice:
                       1. Add Book
                       2. Remove Book
                       3. Display Books
                       4. Issue Book
                       5. Return Book
                       6. Exit
                        """))

    if option == 1:
        a.update()

    elif option == 2:
        a.delete()

    elif option == 3:
        a.Display()

    elif option == 4:
        a.Issue()

    elif option == 5:
        a.Return()

    elif option == 6:
        print("Thank You")
        break

    else:
        print("Enter the Correct Choice")
