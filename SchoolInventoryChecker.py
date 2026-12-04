items = ["pencil", "eraser", "notebook", "shsrpener", "glue"]
stock_count = [12, 0, 8, 5, 3]
inventory = {items : count for items, count in zip(items, stock_count)} 
print("Full inventory", inventory)
in_stock_items = [item for item in items if inventory[item] > 0]
print("Items in stock : ", in_stock_items)
chosen_item = input("which item do you want to buy?: ")
if chosen_item if chosen_item not in inventory or inventory[chosen_item] == 0:
    print("Chosen Item is out of stock!")