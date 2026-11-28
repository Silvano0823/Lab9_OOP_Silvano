# Try It 8: Abstract Classes - Refrigerator
from abc import ABC, abstractmethod


class Appliance(ABC):
    @abstractmethod
    def turn_on(self):
        pass


class Refrigerator(Appliance):
    def turn_on(self):
        return "Refrigerator is now cooling."


fridge = Refrigerator()
print(fridge.turn_on())

# Abstract classes cannot be instantiated directly
try:
    Appliance()
except TypeError as e:
    print("Cannot instantiate Appliance ->", e)