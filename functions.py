# Function to calculate discount.
def calculate_discount(price,discount_percent):
    if discount_percent >= 20:
     discount_amount = (discount_percent / 100 ) * price
     return price - discount_amount
    else:
       return price
    try:
        #get input from user
        price = f(input("enter the original price of the item: "))

        #call the function
        final_price = calculate_discount(price,price_percent)

        #print result
        if discount_percent >= 20:
            print(f"final price after{discount_percent}% discount : {final_price}")
        else:
            print(f"No discount applied.the price remains: {final_price}")
        
    except ValueError:

        print("please enter valid numeric values for price and discount percentage.")

calculate_discount(discount_percent=20, price=200)