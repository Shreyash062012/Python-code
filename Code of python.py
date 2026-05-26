operation = input("Give an input to do an operation(+,-,*,/)")
num1 = int(input("enter the first number: "))
num2 = int(input("enter the secont number: "))

if operation == "+":
    result = num1+num2
    print(f"the answer is {result}")
elif operation == "-":
    result = num1-num2
    print(f"the answer is {result}")
elif operation == "*":
    result = num1*num2
    print(f"the answer is {result}")
elif operation == "/":
    result = num1/num2
    print(f"the answer is {result}")
else:
    print("pls enter a proper operation")