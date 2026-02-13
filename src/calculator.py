
import math

operators = ["+", "-", "*", "sqrt", "^", "%", "/"]

def perfom_calculations(operators: list):
    try:
        num1 = float(input("enter your first number: "))
        operator = input("enter your operator: (+, /, *, -, %, ^, sqrt): ").strip().lower()

        if operator not in operators:
            print("invalid operator")

        # handling square root
        elif operator == "sqrt":
            result = math.sqrt(num1)
            print(f"the square root of {num1} is {result:.3f}")
        
        else:
            num2 = float(input("enter the second number: "))

            match operator:

                # addition case
                case "+":
                    result = num1 + num2
                    print(f"the sum of {num1} and {num2} is {result}")
                
                # substraction case
                case "-":
                    result = num1 - num2
                    print(f"the difference of {num1} and {num2} is {result}")
                
                # product case
                case "*":
                    result = num1 * num2
                    print(f"the product of {num1} and {num2} is {result}")

                # exponential case
                case "^":
                    result = (num1 ** num2)
                    print(f"{num1} raised to the power of {num2} = {result}")

                
                # quotient case
                case "/":
                    if num2 != 0:
                        result = num1 / num2
                        print(f"the quotient of {num1} and {num2} is {result:.3f}")
                    else:
                        print("division by zero error!!!")
                
                # modulous case
                case "%":
                    if num2 != 0:
                        result = int(num1 % num2)
                        print(f"the remainder of the quotient of {num1} and {num2} is {result}")
                    else:
                        print("division by zero error!!!")
                
                case "":
                    print("idk")


    except ValueError:
        print("invalid input! enter a valid numeric")

perfom_calculations(operators)

# def main():
#     print("this is an arithmetic calculator")
    
#     on = True:
#     while on:
#         calculation = input("do you wish to calculate (y/n): ").strip().lower()
#         if calculation == 