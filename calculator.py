# Step-1 creating basic arithmatic functions.

def add_number(a, b):
    return a + b

def subtract_number(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        return "Cannot be divided by Zero"
    return a / b


# # Step-2 taking the user input
num1 = float(input("Enter the first number: "))
num2 = float(input("Enter the second number: "))

#Displaying the results using the basic arithmatic functions.

print("Addition: ", add_number(num1, num2))
print("Subtraction: ", subtract_number(num1, num2))
print("Multiplication: ", multiply(num1, num2))
print("Division: ", divide(num1, num2))


# Step-3 user input validation.

def input_validation(number):
    while True:
        user_input = input(number)
        try:
            return float(user_input)
        except ValueError:
            print("Invalid input. Please enter a integer or floating number")


# # Step-2 taking the user input
num3 = input_validation("Enter the first number: ")
num4 = input_validation("Enter the second number: ")

# Displaying the results using the basic arithmatic functions.

print("Addition: ", add_number(num3, num4))
print("Subtraction: ", subtract_number(num3, num4))
print("Multiplication: ", multiply(num3, num4))
print("Division: ", divide(num3, num4))   

# Building a menu-based calculator. 
def calculator():
    while True:
        print("\n\n******* Calulator Menu **********")
        print("1. Add")
        print("2. Subtract")
        print("3. Multiply")
        print("4. Divide")
        print("5. Exit")
        print("**************************************")

        choice = input("Choose an option from 1 to 5: ")

        if choice =="5":
            print("Exiting the calculator.")
            break

        if choice not in ["1", "2", "3", "4"]:
            print("Invalid choice. Please selct a option from 1 to 5")
            continue

        num5 = input_validation("Enter the first number: ")
        num6 = input_validation("Enter the second number: ")

        if choice == "1":
            result = add_number(num5, num6)
            print(f"{num5} + {num6} = {result}")

        elif choice == "2":
            result = subtract_number(num5, num6)
            print(f"{num5} - {num6} = {result}")

        elif choice == "3":
            result = multiply(num5, num6)
            print(f"{num5} * {num6} = {result}")

        elif choice == "4":
            result = divide(num5, num6)
            print(f"{num5} / {num6} = {result}")

calculator()


# Step-5 Converting the calculator to object-Oriented calculator. 

class Calculator:

    # Four arithmetic Methods
    def add_number(self, a, b):
        return a + b
    
    def subtract_number(self, a, b):
        return a - b
    
    def multiply(self, a, b):
        return a * b
    
    def divide(self, a, b):
        if b==0:
            return "Division by zero is not possible."
        return a/b
    
    #Input Validation.
    def validate_input(self, number):
        while True:
            user_input = input(number)
            try:
                return float(user_input)
            except ValueError:
                print("Please enter a valid number.")
    

    # Menu for taking the input and calculating accordingly.
    def menu(self):
        print("\n\n******* Calulator Menu **********")
        print("1. Add")
        print("2. Subtract")
        print("3. Multiply")
        print("4. Divide")
        print("5. Exit")
        print("**************************************")

    # Running the loop to continue the calculation operation until the user exit.
    def run(self):
        while True:
            self.menu()
            choice = input("Choose an option from 1 to 5: ")
            
            if choice =="5":
                print("Exiting the calulator.")
                break
            if choice not in ["1", "2", "3", "4"]:
                print("Please choose a number from the menu (1 to 4)")
                continue

            num1 = self.validate_input("Enter the first number: ")
            num2 = self.validate_input("Enter the second number: ")

            if choice == "1":
                result = self.add_number(num1, num2)
                print(f"{num1} + {num2} = {result}")

            elif choice == "2":
                result = self.subtract_number(num1, num2)
                print(f"{num1} - {num2} = {result}")

            elif choice == "3":
                result = self.multiply(num1, num2)
                print(f"{num1} * {num2} = {result}")

            elif choice == "4":
                result = self.divide(num1, num2)
                print(f"{num1} / {num2} = {result}")

calc = Calculator()
calc.run()            