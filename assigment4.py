stock = {"green": 4, "black": 4, "herbal": 3, "fruit": 6}  

def read_amount(text):
       text = text.strip()  

       if not text.isdigit():
           raise ValueError ("Amount must be a whole number")
       
       amount = int(text)

       if 1 > amount or amount > 6:
          raise ValueError ("Amount must be from 1 to 6")   
       return amount 

assert read_amount(" 3 ") == 3
assert read_amount("6") == 6

def sell(stock, tea, amount):
     left = stock[tea]
     
     if amount > left:
          raise ValueError (f"Only {left} left.")
     
     stock[tea] = stock[tea] - amount

test = {"green": 4, "black": 4}
sell(test, "green", 2)
assert test == {"green": 2, "black": 4}

def handle_line(stock, line):
     if line.count(":") != 1: 
          raise ValueError ("Use the format  'tea: amount'")

     tea_part, amount_part = line.split(":")
     tea = tea_part.strip().lower()

     amount = read_amount(amount_part)
     sell(stock, tea, amount)

     sale_record = (tea, amount)
     return sale_record

test = {"green": 4, "black": 4}
assert handle_line(test, " Green : 3") == ("green", 3)
assert test == {"green": 1, "black": 4}

sold = {}
accepted = 0
rejected = 0

sale = input("Enter a sale: ").strip().lower()

while sale != "done":
     try:
          sale_record = handle_line(stock, sale)
          tea, amount = sale_record

          sold[tea] = sold.get(tea, 0) + amount
          accepted += 1

          print(f"{sale} -> sold ")

     except ValueError as error:
          rejected += 1
          print(f"{sale} -> {error}")

     except KeyError as error:
          rejected += 1
          print(f"{sale} -> unknown tea {error}")

     sale = input("Enter a sale: ").strip().lower()

print(f"Accepted sales: {accepted}")
print(f"Rejected sales: {rejected}")

if sold:
     print("Sold: ")
     for tea, amount in sold.items():
          print(f"{tea}: {amount}")

     best_seller = max(sold, key=sold.get)
     print(f"Best seller: {best_seller} ({sold[best_seller]} boxes)")

else:
     print("Sold: none")

out_of_stock = []

for tea, amount in stock.items():
    if amount == 0:
        out_of_stock.append(tea)

if out_of_stock:
    print(f"Out of stock: {", ".join(out_of_stock)}")
else:
    print("Out of stock: none")

    

