inventory = {
    "apples": 50,
    "bananas": 30,
    "oranges": 20,
    "grapes": 15
}

def display_inventory():
    for item, qty in inventory.items():
        print(f"{item}: {qty}")

def add_item(item, qty):
    inventory[item] = qty
    print(f"Added {item}: {qty}")

display_inventory()
