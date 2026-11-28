# Try It 9: Multiple Inheritance and MRO
class A:
    def show(self):
        print("Class A")


class B(A):
    def show(self):
        print("Class B")


class C(A):
    def show(self):
        print("Class C")


class D(B, C):
    def show(self):
        print("Class D")


obj = D()
obj.show()
print(D.mro())