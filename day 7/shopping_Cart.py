Products = { #Product = {   laptop : {k1:v1,k2:v2} , mouse : {k1:v1,k2:v2}, keyboard : {k1:v1,k2:v2}    }
    'Laptop' :{
        "brand" : "Dell Laptop",
        "price" : 50000,
        "quantity" : 10
    },

    'Mouse':{
        "brand" : "Logitech Mouse",
        "price" : 1500,
        "quantity" : 50
    }
,
    'Keyboard':{
        "brand" : "HP Keyboard",
        "price" : 2000,
        "quantity" : 30}

    
}

def display_products():
    print("Available Products : \n")
    for products,details in Products.items():
        print(f"Product : {products} \nBrand: {details['brand']} \nPrice: {details['price']} \nQuantity: {details['quantity']}\n")





balance = 1000000
user_cart = {}  # Initialize the user_cart list outside the buy_product function
while True:
    
    
    user_input = input("Press 1-Show Products \n Press 2-Buy Products \n Press 3-Show Cart \n Press 4-Print Bill \n press 5-Exit :")
    def buy_product():
            global balance
            global user_cart 
          
            ask = input("Press A to Buy Laptop \nPress B to Buy Mouse \nPress C to Buy Keyboard \nPress D to Exit \n")
    
            

            if(ask == "A" or ask == "a"):
                user_quant = int(input("\nEnter the quantity of Laptop you want to buy: "))
                user_cart[Products['Laptop']['brand']] = {
                    "name": Products['Laptop']['brand'],
                    "quantity": user_quant,
                    "Total Price": user_quant * Products['Laptop']['price']
                }
                balance -= Products['Laptop']['price']
                Products['Laptop']['quantity'] -= user_quant
            elif(ask == "B" or ask == "b"):
                user_quant = int(input("\nEnter the quantity of Mouse you want to buy: "))
                user_cart[Products['Mouse']['brand']] = {
                    "name": Products['Mouse']['brand'],
                    "quantity": user_quant,
                    "Total Price": user_quant * Products['Mouse']['price']
                }
                balance -= Products['Mouse']['price']
                Products['Mouse']['quantity'] -= user_quant
            elif(ask == "C" or ask == "c"):
                user_quant = int(input("\nEnter the quantity of Keyboard you want to buy: "))
                user_cart[Products['Keyboard']['brand']] = {
                    "name": Products['Keyboard']['brand'],
                    "quantity": user_quant,
                    "Total Price": user_quant * Products['Keyboard']['price']
                }
                balance -= Products['Keyboard']['price']
                Products['Keyboard']['quantity'] -= user_quant
            else:
                print("Exiting the shopping cart.")
                exit()
    def show_cart():
        print("Your Shopping Cart:")
        for item in user_cart:
            print(f"- {item}")
        print(f"Remaining Balance: {balance}")
    def print_bill():
        final_bill = 0

        print("\n-----Your Final Bill:------\n")

        for item in user_cart:
            print(f"- {item} : {user_cart[item]['quantity']} "
            f"-- {user_cart[item]['Total Price']}")

            final_bill += user_cart[item]['Total Price']

        print(f"----Total Bill Amount: {final_bill}----")
    
    match user_input:
        case "1":
            display_products()
        case "2":
            buy_product()
        case "3":
            show_cart()
        case "4":
            print_bill()
        case "5":
            exit()    
        case default:
            print("Invalid input. Please try again.")

    


        


