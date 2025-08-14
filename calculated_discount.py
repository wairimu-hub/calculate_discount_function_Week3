#Creating the calculate_discount(price,discount_percent) function
def calculate_discount(price, discount_percent):
    if discount_percent >= 20:
       total_discount= price*(discount_percent/100)
       final_price= price- total_discount
       return final_price
    else:
       return price #Original price without discount

#User input prompts
price=float(input("Enter the original price of the item here:"))
discount_percent=float(input("Enter the discount percentage here:"))

#calculations
final_price = calculate_discount(price, discount_percent)

#Output  results
if discount_percent >= 20:
    print(f"Final price after discount of item is:{final_price:.2f}")
else:
    print(f"No discount was applied to item. Original price is:{final_price:.2f}")








