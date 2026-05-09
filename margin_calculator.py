cost = float(input("Enter product cost: "))
margin_percent = float(input("Enter desired margin %: "))

selling_price = cost / (1 - (margin_percent / 100))
profit = selling_price - cost

print("Selling Price:", round(selling_price, 2))
print("Profit:", round(profit, 2))
print("Margin:", margin_percent, "%")