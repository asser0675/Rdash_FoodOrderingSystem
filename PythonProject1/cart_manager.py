cart = []


def add_to_cart(item):
    """Adds an item to the cart. Normalizes keys for consistency."""
    if not item:
        return

    # Normalize key names (so both MenuItemID and id will work)
    item_id = item.get("id") or item.get("MenuItemID")
    item_name = item.get("name") or item.get("Name")
    item_price = item.get("price") or item.get("Price")

    if not item_id:
        print("Warning: item has no valid ID, skipping add_to_cart.")
        return

    # Check if already in cart
    for c in cart:
        if c["id"] == item_id:
            c["quantity"] += 1
            return

    # Add new item to cart
    item_copy = {
        "id": item_id,
        "name": item_name,
        "price": float(item_price) if item_price else 0.0,
        "quantity": 1
    }
    cart.append(item_copy)


def remove_from_cart(item_id):
    """Removes item from cart by ID."""
    global cart
    print(f"Removing item ID: {item_id}")  # Debug
    cart = [item for item in cart if item["id"] != item_id]


def update_quantity(item_id, new_quantity):
    """Updates quantity of a specific item."""
    for item in cart:
        if item["id"] == item_id:
            item["quantity"] = max(1, int(new_quantity))
            break


def get_cart_items():
    """Returns a shallow copy of the cart."""
    return cart.copy()


def clear_cart():
    """Clears all items from the cart."""
    cart.clear()