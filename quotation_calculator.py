project_name = input("Enter project name: ")

number_of_items = int(input("How many items? "))

grand_total_cost = 0
grand_total_selling = 0

margin_percent = float(input("Enter desired margin %: "))

print("\n--- ITEMS ---")

for i in range(number_of_items):
    print("\nItem", i + 1)

    item_name = input("Enter item name: ")
    unit_cost = float(input("Enter unit cost: "))
    quantity = int(input("Enter quantity: "))

    unit_selling_price = unit_cost / (1 - (margin_percent / 100))

    total_cost = unit_cost * quantity
    total_selling_price = unit_selling_price * quantity
    profit = total_selling_price - total_cost

    grand_total_cost += total_cost
    grand_total_selling += total_selling_price

    print("\nItem Summary:")
    print("Item:", item_name)
    print("Unit Cost:", round(unit_cost, 2))
    print("Unit Selling Price:", round(unit_selling_price, 2))
    print("Quantity:", quantity)
    print("Total Selling Price:", round(total_selling_price, 2))
    print("Profit:", round(profit, 2))

print("\n--- QUOTATION SUMMARY ---")
print("Project:", project_name)
print("Grand Total Cost:", round(grand_total_cost, 2))
print("Grand Total Selling:", round(grand_total_selling, 2))