inventory = {
    "apples": 50,
    "bananas": 30,
    "oranges": 20
}

def display_inventory():
    for item, qty in inventory.items():
        print(f"{item}: {qty}")

display_inventory()
