class Product:
    def __init__(self, name, price, quantity):
        
        if not name or not isinstance(name, str):
            raise ValueError("Name darf nicht leer sein.")

        if price < 0:
            raise ValueError("Preis darf nicht negativ sein.")

        if quantity < 0:
            raise ValueError("Menge darf nicht negativ sein.")

        self.name = name
        self.price = price
        self.quantity = quantity
        self.active = True

    def get_quantity(self):
        return self.quantity

    def set_quantity(self, quantity):
        if quantity < 0:
            raise ValueError("Menge darf nicht negativ sein.")

        self.quantity = quantity

        
        if self.quantity == 0:
            self.deactivate()

    def is_active(self):
        return self.active

    def activate(self):
        self.active = True

    def deactivate(self):
        self.active = False

    def show(self):
        print(f"{self.name}, Price: {self.price}, Quantity: {self.quantity}")

    def buy(self, quantity):
        if quantity <= 0:
            raise ValueError("Kaufmenge muss positiv sein.")

        if not self.active:
            raise Exception("Produkt ist nicht aktiv.")

        if quantity > self.quantity:
            raise Exception("Nicht genug Bestand vorhanden.")

        
        total_price = self.price * quantity

        
        self.quantity -= quantity

        
        if self.quantity == 0:
            self.deactivate()

        return total_price
