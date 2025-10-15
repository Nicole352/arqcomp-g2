from dataclasses import dataclass, field
from typing import List, Dict

@dataclass
class User:
    user_id: str
    username: str
    email: str

@dataclass
class Product:
    product_id: str
    name: str
    price: float
    stock: int

@dataclass
class CartItem:
    product: Product
    quantity: int

@dataclass
class ShoppingCart:
    user_id: str
    items: Dict[str, CartItem] = field(default_factory=dict)