from products import Product

class Store:
    def __init__(self, products):
        
        self.products = products

    def add_product(self, product):
        if not isinstance(product, Product):
            raise ValueError("Nur Product-Objekte können hinzugefügt werden.")
        self.products.append(product)

    def remove_product(self, product):
        if product in self.products:
            self.products.remove(product)

    def get_total_quantity(self) -> int:
        
        return sum(p.get_quantity() for p in self.products)

    def get_all_products(self):
        
        return [p for p in self.products if p.is_active()]

    def order(self, shopping_list) -> float:
        """
        shopping_list = [(product, quantity), ...]
        """

        total_cost = 0.0

        
        for product, amount in shopping_list:
            if amount <= 0:
                raise ValueError("Menge muss positiv sein.")
            if product not in self.products:
                raise ValueError(f"{product.name} ist nicht im Store.")
            if amount > product.get_quantity():
                raise Exception(f"Nicht genug Bestand für {product.name}.")

        
        for product, amount in shopping_list:
            total_cost += product.buy(amount)

        return total_cost
