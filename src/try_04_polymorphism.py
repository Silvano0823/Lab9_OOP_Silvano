# Try It 4: Polymorphism - Device, Smartphone, Laptop
class Device:
    def power_on(self):
        return "Device is powering on."


class Smartphone(Device):
    def power_on(self):
        return "Smartphone: Screen lights up, booting mobile OS..."


class Laptop(Device):
    def power_on(self):
        return "Laptop: Fans spin up, BIOS check, loading desktop OS..."


def start_device(device):
    print(device.power_on())


start_device(Smartphone())
start_device(Laptop())