# Try It 1: Creating a Class and Object - Laptop
class Laptop:
    def __init__(self, brand, processor, ram):
        self.brand = brand
        self.processor = processor
        self.ram = ram

    def get_specs(self):
        return f"Laptop Specs -> Brand: {self.brand} | Processor: {self.processor} | RAM: {self.ram}"


my_laptop = Laptop("Lenovo", "Intel Core i5-1235U", "16GB")
print(my_laptop.get_specs())