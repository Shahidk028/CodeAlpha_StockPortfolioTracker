prices = {"AAPL": 180, "TSLA": 250, "GOOGL": 140, "MSFT": 330, "AMZN": 150}

print("Available stocks:", ", ".join(prices))
portfolio = {}

while True:
    name = input("Stock ka naam (khatam karne ke liye 'done'): ").upper().strip()
    if name == "DONE":
        break
    if name not in prices:
        print("Ye stock list me nahi hai.")
        continue
    try:
        qty = int(input("Quantity: "))
        if qty <= 0:
            raise ValueError
    except ValueError:
        print("Sahi quantity daalo (positive number).")
        continue
    portfolio[name] = portfolio.get(name, 0) + qty

total = 0
lines = []
for stock, qty in portfolio.items():
    value = prices[stock] * qty
    total += value
    lines.append(f"{stock}: {qty} x ${prices[stock]} = ${value}")

lines.append(f"Total investment: ${total}")
print("\n" + "\n".join(lines))

with open("portfolio.txt", "w") as f:
    f.write("\n".join(lines))
print("portfolio.txt me save ho gaya.")