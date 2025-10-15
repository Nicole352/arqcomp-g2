# main.py
from components.user_management import UserManagementComponent
from components.product_catalog import ProductCatalogComponent
from components.shopping_cart import ShoppingCartComponent
from components.order_processing import OrderProcessingComponent

def main():
    # Instantiate all components
    user_manager = UserManagementComponent()
    product_catalog = ProductCatalogComponent()
    shopping_cart = ShoppingCartComponent(product_catalog=product_catalog)
    order_processor = OrderProcessingComponent(
        user_management=user_manager,
        shopping_cart=shopping_cart
    )

    # --- Application Workflow ---
    print("--- User Registration ---")
    user_manager.register_user("u1", "alice", "alice@example.com")
    
    print("\n--- Browse Products ---")
    products = product_catalog.list_all_products()
    for p in products:
        print(f"ID: {p.product_id}, Name: {p.name}, Price: ${p.price:.2f}")

    print("\n--- Add Items to Cart ---")
    shopping_cart.add_to_cart("u1", "prod101", 1)
    shopping_cart.add_to_cart("u1", "prod102", 2)
    
    print("\n--- View Cart ---")
    current_cart = shopping_cart.get_cart("u1")
    for item in current_cart.items.values():
        print(f"Product: {item.product.name}, Quantity: {item.quantity}")

    print("\n--- Checkout ---")
    try:
        order_processor.checkout("u1")
    except ValueError as e:
        print(f"Checkout failed: {e}")

if __name__ == "__main__":
    main()
