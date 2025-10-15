
from common.models import ShoppingCart, CartItem
from components.product_catalog import ProductCatalogComponent

class ShoppingCartComponent:
    def __init__(self, product_catalog: ProductCatalogComponent):
        self._carts = {}
        self._product_catalog = product_catalog

    def get_cart(self, user_id):
        if user_id not in self._carts:
            self._carts[user_id] = ShoppingCart(user_id)
        return self._carts[user_id]

    def add_to_cart(self, user_id, product_id, quantity):
        cart = self.get_cart(user_id)
        product = self._product_catalog.get_product(product_id)
        
        if quantity <= 0 or quantity > product.stock:
            raise ValueError("Invalid quantity or insufficient stock")

        if product_id in cart.items:
            cart.items[product_id].quantity += quantity
        else:
            cart.items[product_id] = CartItem(product, quantity)
        
        print(f"Added {quantity} of '{product.name}' to cart for user '{user_id}'.")

    def remove_from_cart(self, user_id, product_id):
        cart = self.get_cart(user_id)
        if product_id in cart.items:
            del cart.items[product_id]
            print(f"Removed product {product_id} from cart.")
        else:
            raise ValueError("Product not in cart")
