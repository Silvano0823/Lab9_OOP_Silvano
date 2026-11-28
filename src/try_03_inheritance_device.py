# Try It 3: Inheritance and Method Overriding - Device / Smartphone
class Device:
    def __init__(self, device_name):
        self.device_name = device_name

    def power_on(self):
        return f"{self.device_name} is turning on."


class Smartphone(Device):
    def power_on(self):
        return f"{self.device_name} is booting up... Loading Android/iOS."


device = Device("Generic Device")
phone = Smartphone("Galaxy S24")

print(device.power_on())
print(phone.power_on())