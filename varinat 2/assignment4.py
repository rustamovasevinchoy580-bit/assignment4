def read_amount(text):
    text = text.strip()

    if not text.isdigit():
        raise ValueError("amount must be a whole number")

    amount = int(text)

    if amount < 1 or amount > 20:
        raise ValueError("amount must be from 1 to 20")

    return amount


def sell(stock, flower, amount):
    available = stock[flower]

    if amount > available:
        raise ValueError(f"only {available} left")

    stock[flower] -= amount


def handle_line(stock, line):
    if line.count(":") != 1:
        raise ValueError("use the format 'flower: amount'")

    flower, amount_text = line.split(":")

    flower = flower.strip().lower()
    amount = read_amount(amount_text)

    sell(stock, flower, amount)

    return flower, amount


stock = {
    "rose": 12,
    "tulip": 8,
    "lily": 6,
    "daisy": 10
}

sold = {}

accepted = 0
rejected = 0

while True:
    line = input("Enter a sale: ")

    if line.strip().lower() == "done":
        break

    try:
        flower, amount = handle_line(stock, line)

        sold[flower] = sold.get(flower, 0) + amount

        accepted += 1

        print(f"{line} -> sold")

    except ValueError as error:
        rejected += 1
        print(f"{line} -> {error}")

    except KeyError:
        rejected += 1
        print(f"{line} -> unknown flower")


print(f"Accepted: {accepted}")
print(f"Rejected: {rejected}")

if sold:
    print("Sold:")

    for flower, amount in sold.items():
        print(f"{flower}: {amount}")

    best_seller = max(sold, key=sold.get)
    print(f"Best seller: {best_seller}")

else:
    print("Sold: none")
    print("Best seller: none")


out_of_stock = []

for flower, amount in stock.items():
    if amount == 0:
        out_of_stock.append(flower)

if out_of_stock:
    print(f"Out of stock: {', '.join(out_of_stock)}")
else:
    print("Out of stock: none")