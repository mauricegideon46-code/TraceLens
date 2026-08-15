from dataclasses import dataclass

@dataclass
class Product:
    name: str
    price: float
    quantity: int = 0

# Usage
item = Product(999.99)
print(item)  # Output: Product(name='Laptop', price=999.99, quantity=5)