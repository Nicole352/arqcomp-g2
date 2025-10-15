from common.models import Product

class ProductCatalogComponent:
    def __init__(self):
        self._products = {
            "prod101": Product("prod101", "Laptop", 1200.00, 50),
            "prod102": Product("prod102", "Mouse", 25.50, 150),
        }

    def get_product(self, product_id):
        product = self._products.get(product_id)
        if not product:
            raise ValueError(f"Product {product_id} not found")
        return product

    def list_all_products(self):
        return list(self._products.values())