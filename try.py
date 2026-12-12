horror_books=list()
fantasy_books=list()
borrowed_books=list()

horror_books.append(("The Shining",150))
horror_books.append(("It",200))
fantasy_books.append(("Harry Potter",300))
fantasy_books.append(("The Hobbit",250))


while True:
    user_menu_driven=int(input("Enter 1 to view horror books, 2 to view fantasy books, or 3 to add a book enter 4 to create new type of book or 5 to exit 6 to borrow a book"))
    if user_menu_driven==6:
        book_type=input("Enter the type of the book you want to borrow")
        if book_type.lower()=="horror":
            for i in range(len(horror_books)):
                print("Horror books",i+1,":",horror_books[i])
            book_index=int(input("Enter the index of the book you want to borrow"))
            borrowed_books.append(horror_books[book_index-1])
            print("You have borrowed the book:",horror_books[book_index-1])
        elif book_type.lower()=="fantasy":
            for i in range(len(fantasy_books)):
                print("Fantasy books",i+1,":",fantasy_books[i])
            book_index=int(input("Enter the index of the book you want to borrow"))
            borrowed_books.append(fantasy_books[book_index-1])
            print("You have borrowed the book:",fantasy_books[book_index-1])
        else
    if user_menu_driven==1:
        for i in range(len(horror_books)):
            print("Horror books",i+1,":",horror_books[i])
    if user_menu_driven==2:
        for i in range(len(fantasy_books)):
            print("Fantasy books",i+1,":",fantasy_books[i])   
    if user_menu_driven==3:
        book=int(input("Enter the type of the book 1 for horror, 2 for fantasy")) 
        if book==1:
            title=input("Enter the title of the horror book")
            price=int(input("Enter the price of the horror book"))
            horror_books.append((title,price))
        else:
            title=input("Enter the title of the fantasy book")
            price=int(input("Enter the price of the fantasy book"))
            fantasy_books.append((title,price))
    if user_menu_driven==4:
        book_type=input("Enter the type of the new book")
        new_book_list=list()
        print("Enter the title and price of the new book")
        while True:
            title=input("Enter the title of the new book or type 'exit' to stop adding books")
            if title.lower()=="exit":
                break
            price=int(input("Enter the price of the new book"))
            new_book_list.append((title,price))
            print("New book list:",new_book_list)
            if book_type.lower()=="horror":
                print("Horror books list exists do you want to add a book")
                exists=int(input("Enter 1 to add a book in horror books press 2 to exit"))
                if exists==1:
                    print("Enter the title and price of the new horror book")
                    title=input("Enter the title of the new horror book")
                    price=int(input("Enter the price of the new horror book")) 
                    horror_books.append((title,price))
                    print("Horror books list:",horror_books)
                    print("how was your experience with the program if good pls visit again")
                else:
                    print("Exiting the program")
                    break
