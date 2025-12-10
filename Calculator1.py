class Calculator:
    def addition(self,a,b):
        return a+b
    def subtraction(self,a,b):
        return a-b
    def multiplication(self,a,b):
        return a*b
    def division(self,a,b):
        if b == 0:
            return "Error: Cannot divide by zero"
        return a/b
    def remainder(self,a,b):
        return a%b
cal = Calculator()
print("-----\n Type of Operations-----")
print("1.Addition")
print("2.Subtraction")
print("3.Multiplication")
print("4.Division")
print("5.Remainder")
print("6.Exit")
while True:
    n = int(input("Enter your option: "))
    if n == 1:
        a,b = map(int,input("Enter Values: ").split())
        print(cal.addition(a,b))
    elif n == 2:
        a,b = map(int,input("Enter Values: ").split())
        print(cal.subtraction(a,b))
    elif n == 3:
        a,b = map(int,input("Enter Values: ").split())
        print(cal.multiplication(a,b))
    elif n == 4:
        a,b = map(int,input("Enter Values: ").split())
        print(cal.division(a,b))
    elif n == 5:
        a,b = map(int,input("Enter Values: ").split())
        print(cal.remainder(a,b))
    elif n == 6:
        print("Exiting Calculator... Thank you!")
        break
    else:
        print("Invalid Option.Please try again.")