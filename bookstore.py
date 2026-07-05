#Creation the variable that keeps the program running
running = True

#Import the library pandas to store the dataset that contains the bookstore catalogue
import pandas as pd
library = pd.read_csv("bookstore_small_dataset.csv")
#Initiate cart variable
cart = []
#Store main menu
menu = ("""
=====================================
       ONLINE BOOKSTORE
=====================================

Please, select an option from the menu: 
            
1. Browse library
2. View Shopping Cart
3. Exit
""")

#Creating the cart and checkout function to help readability
def display_cart(cart):

    print("""
=====================================
        SHOPPING CART
=====================================
""")

    subtotal = 0

    #Is statement that sends a message when the cart is empty
    if len(cart) == 0:
        print("Your shopping cart is empty.")
        
    else:
        for i in range(len(cart)):
            print(
                i + 1,
                ".",
                cart[i]["Title"][:40],
                "- $",
                cart[i]["Price"]
            )
            subtotal = subtotal + cart[i]["Price"]

        print("\nSubtotal: $", round(subtotal, 2))

    return subtotal

#Checkout function definition
def display_checkout(cart, subtotal):

    shipping = 10

    if len(cart) >= 2:
        shipping = 0

    if len(cart) == 2:
        discount = subtotal * 0.10
    elif len(cart) >= 3:
        discount = subtotal * 0.20
    else:
        discount = 0

    total = subtotal - discount + shipping

    print("""
=====================================
        ORDER SUMMARY
=====================================
""")

    print("Subtotal:      $", round(subtotal, 2))
    print("Discount:     -$", round(discount, 2))
    print("Shipping:      $", round(shipping, 2))
    print("-------------------------------")
    print("TOTAL:         $", round(total, 2))

    print("\nThank you for shopping with us!")


#Initiating the program inside the loop
while running:
    print(menu)
    menu_option = input("Choose an option (1-3): ")

    #Input validation for a menu option
    while menu_option not in ["1", "2", "3"]:
        menu_option = input("Please select a valid option (1-3): ")

    #The user chooses to browse the library
    if menu_option == '1':
        print("""
            Category list:
                1. Art
                2. Biography
                3. Childrens
                4. Fantasy
                5. Horror
                6. Nonfiction
                7. Philosophy
                8. Romance
                9. Science
                10. Self Help
            """)
        category = input("Please, select a category (1-10): ")
        
        #Making sure we eliminate any spaces in the categories name before filtering
        library["Book_category"] = library["Book_category"].str.strip()

        categories = library["Book_category"].unique()

        #Filtering the category chosen by the user 
        selected_category = categories[int(category) - 1]

        #Filtering the books that belong to the chosen category
        filtered_library = library[library["Book_category"] == selected_category]

        print(f"\n{selected_category} books:\n")

        #Loop that helps display the list ok books and price
        for i in range(len(filtered_library)):
            print(
                i + 1, #Add reference number
                ".",
                filtered_library.iloc[i]["Title"][:40], #Abrevating the books title to 40 characters
                "- $",
                filtered_library.iloc[i]["Price"]
            )
        
        book = int(input(f"Please choose from the list of books(1-{len(filtered_library)}): "))
        selected_book = filtered_library.iloc[book - 1]
        #Printing details of the selected book
        print (f"""
            Book details
            Title: {selected_book["Title"]}
            Rating: {selected_book["Star_rating"]}
            Price: ${selected_book["Price"]}
            Stock: {selected_book["Stock"]}
            """)
        print("""
            What would you like to do? 
            1. Add to cart
            2. Keep browsing       
            """)
        
        add_to_cart = input("Choose an option (1-2): ")

        #The user chooses to add the book to their cart
        if add_to_cart == '1':
            cart.append({
            "Title": selected_book["Title"],
            "Price": selected_book["Price"],
            "Quantity": 1 #for the report assume the user will only add one book of each to their cart
            })
            
            print("Your book has been added to your cart!")

            print("""
                What would you like to do? 
                1. Go to cart
                2. Keep shopping     
                """)
        
            cart_view = input("Choose an option (1-2): ")
            #The user chooses to view their cart
            if cart_view == '1':
                #Making use of the cart display function previously created
                subtotal = display_cart(cart)

                print("""
                What would you like to do? 
                1. Go to pay
                2. Keep shopping
                """)
                #The keep shopping option will make the user go back to the menu
                checkout = input("Choose an option (1-2): ")
                
                #The user chooses to go to pay and the calculations are made through the checkout function
                if checkout == '1':
                    display_checkout(cart, subtotal)
                    running = False

                #Keep browsing the program will go back to the start of the loop
                elif checkout == '2':
                    continue 
                else:
                    checkout = input("Please, select a valid option: ")

            elif cart_view == '2':
                continue
            else:
                cart_view = input("Please, select a valid option: ")

        #The user did not add the book to their cart and chooses to keep browsing
        elif add_to_cart == '2':
            continue
        
        #The user did not choose a valid option 
        else:
            add_to_cart = input("Please, select a valid option: ")

    #Conditional when the user chooses to view their cart
    elif menu_option == '2':
        subtotal = display_cart(cart)

        #Statement that breaks the loop when the cart is empty
        if len(cart) == 0:
            input("Press Enter to return to the Main Menu...")
            continue

        print("""
            What would you like to do? 
            1. Go to pay
            2. Keep shopping     
            """)

        checkout = input("Choose an option (1-2): ")

        #The user chooses to pay, the function calculates order summary and program ends
        if checkout == "1":
            display_checkout(cart, subtotal)
            running = False

    #The user chooses to exit the program
    elif menu_option == '3':
        print("See you later!")
        running = False
