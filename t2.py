# 🚀 PROJECT: Personal Library & Book Borrowing Management System
def add_item(bill, name, price, quantity=1):
    try:
        price = int(price)
        quantity = int(quantity)
    except:
        print("price and quantity need to be integers")
    else:
        newItem = {
            "name":name,
            "Price":price,
            "quantity":quantity
        }
        bill.append(newItem)
        return bill


def calculate_subtotal(bill):
    total_bill=0
    # Check whether bill is empty
    if(len(bill)==0):
        return 0
    else:

        for item in bill:
            total_bill+=item["Price"] * item["quantity"]
        return total_bill
        
def apply_discount(subtotal, discount_rate=0):
    try:
        discount_rate=int(discount_rate)
    except:
        print("discount need to be an intager")
        return 0;
    else:
        if(discount_rate<0):
            print("Cant be less than 0")
            return 0
        elif discount_rate >100:
            print("Cant be more than 100")
            return 0
        else:
            rate=(100-discount_rate)/100
            return rate * subtotal

def apply_tax(amount, tax_rate=16):
    try:
        amount = float(amount)
        tax_rate=float(tax_rate)
    except:
        print("tax and amount must be greater an integer")
    else:
        if(tax_rate<0):
            print("tax rate need to be greater than 0")
            return 0
        elif(tax_rate>100):
            print("tax rate need to be less than 100")
            return 0;
        else:
            tax_Incured = (tax_rate/100) * amount
            return amount-tax_Incured


def print_bill(bill, total):
    print("----------------bill---------------")
    print("""item   Qty    Price""")
    for item in bill:
        print(f"{item["name"]}     {item["quantity"]}     {item["Price"]}")
    print("----------------------------------")
    subtotal = calculate_subtotal(bill)
    print(f"Subtotal: {subtotal}")
            
    



bill = add_item([],"Soda","30","1")
bill = add_item(bill,"Apple","60","1")
# total_bill = calculate_subtotal(bill)
# print(total_bill)
print_bill(bill,200)
