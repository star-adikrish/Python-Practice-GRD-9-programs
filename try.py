#This is a simple library management system that allows multiple users to borrow and return books. it does not store your information and is not connected to any database. If exited the program will not save your information. Please use it responsibly.
horror_books=list()
fantasy_books=list()
borrowed_books=list()

horror_books.append(("The Shining",150))
horror_books.append(("It",200))
fantasy_books.append(("Harry Potter",300))
fantasy_books.append(("The Hobbit",250))
horror_books.append(("The Exorcist",180))
horror_books.append(("The Silence of the Lambs",220))
fantasy_books.append(("The Lord of the Rings",400))
fantasy_books.append(("Eragon",350))
fantasy_books.append(("The eye of the world",300))
fantasy_books.append(("The life of pi",250))
horror_books.append(("The Haunting of Hill House",200))
horror_books.append(("The Amityville Horror",180))

while True:
                print("Enter 1 to view horror books")
                print("Enter 2 to view fantasy books")
                print("Enter 3 to add a book")
                print("Enter 4 to create new type of book list")
                print("Enter 5 to borrow a book")
                print("Enter 6 to return a book")
                print("Enter 8 to view borrowed books")
                print("Enter 9 to view all books")
                print("Enter 0 to exit")
                user_menu_driven=int(input("Enter your choice: "))

                if user_menu_driven==6:
                    if len(borrowed_books)==0:
                        print("You have not borrowed any books")
                    else:
                        print("You have borrowed the following books:")
                        for i in range(len(borrowed_books)):
                            print(i+1,":",borrowed_books[i])
                        book_index=int(input("Enter the index of the book you want to return"))
                        returned_book=borrowed_books.pop(book_index-1)
                        print("You have returned the book:",returned_book)
                elif user_menu_driven==5:
                    book_type=input("Enter the type of the book you want to borrow type new if you want to add in the new list if created")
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
                    elif book_type.lower()=="new":
                        for i in range(len(new_book_list)):
                            print("New books",i+1,":",new_book_list[i])
                        new_book_index=int(input("Enter the index of the book you want to borrow"))
                        borrowed_books.append(new_book_list[new_book_index-1])
                        print("You have borrowed the book:",borrowed_books)
                    else:
                        print("Invalid book type")
                elif user_menu_driven==1:
                    for i in range(len(horror_books)):
                        print("Horror books",i+1,":",horror_books[i])
                elif user_menu_driven==2:
                    for i in range(len(fantasy_books)):
                            print("Fantasy books",i+1,":",fantasy_books[i])   
                elif user_menu_driven==3:
                    book=int(input("Enter the type of the book 1 for horror, 2 for fantasy")) 
                    if book==1:
                        title=input("Enter the title of the horror book")
                        price=int(input("Enter the price of the horror book"))
                        horror_books.append((title,price))
                    else:
                        title=input("Enter the title of the fantasy book")
                        price=int(input("Enter the price of the fantasy book"))
                        fantasy_books.append((title,price))
                elif user_menu_driven==4:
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
                elif user_menu_driven==8:
                    print("You have borrowed the following books:")
                    for i in range(len(borrowed_books)):
                         if i==0:
                            print("You have not borrowed any books")
                         else:
                            print(i+1,":",borrowed_books[i])
                elif user_menu_driven==9:
                    print("Horror books list:",horror_books)
                    print("Fantasy books list:",fantasy_books)
                elif user_menu_driven==0:
                    print("Thank you exiting the program")       
                    break
        
#new list funtion 
#if while using list of new books you can add a new book to the list and it will be added to the list of new books and you can borrow it from the list of new books.
