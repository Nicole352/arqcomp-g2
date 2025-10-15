
from components.user_management import UserManagementComponent
from components.shopping_cart import ShoppingCartComponent
from common.models import ShoppingCart

class OrderProcessingComponent:
    def __init__(self, user_management: UserManagementComponent, shopping_cart: ShoppingCartComponent):
        self._user_management = user_management
        self._shopping_cart = shopping_cart

    def checkout(self, user_id):
        user = self._user_management.get_user(user_id)
        cart = self._shopping_cart.get_cart(user_id)

        if not cart.items:
            raise ValueError("Cannot checkout an empty cart.")
        
        total = sum(item.product.price * item.quantity for item in cart.items.values())
        print(f"User '{user.username}' is checking out.")
        print(f"Order total: ${total:.2f}")

       
        print("Payment processed and order created successfully.")

        
        self._shopping_cart._carts[user_id] = ShoppingCart(user_id)
        print("Cart cleared.")
        return total
