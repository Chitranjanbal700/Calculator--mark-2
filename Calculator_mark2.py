
class Calculator:
    def __init__(self, input1, input2):
        # Initialize object with two input values
        self.a = input1
        self.b = input2

    # Addition
    def add(self):
        print(f"Answer is {self.a + self.b}")

    # Subtraction
    def sub(self):
        print(f"Answer is {self.a - self.b}")

    # Multiplication
    def mul(self):
        print(f"Answer is {self.a * self.b}")

    # Division
    def div(self):
        if self.b == 0:
            print("Division by zero is not allowed.")
        else:
            print(f"Answer is {self.a / self.b}")

    # Modulus
    def modulus(self):
        print(f"Answer is {self.a % self.b}")


# ----------------------------
# Object Creation

cal = Calculator(22, 44)
cal2 = Calculator(33, 2)

#----------------
# Method Calls

cal.add()
cal.div()

cal2.modulus()
cal2.add()