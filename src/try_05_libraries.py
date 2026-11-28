# Try It 5: Using Standard Libraries - random and os
import random
import os

random_number = random.random()  # float between 0 and 1
print("Random float (0-1):", random_number)

print("Operating system name (os.name):", os.name)  # 'nt' = Windows, 'posix' = Linux/macOS