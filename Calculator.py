# python Calculator

num1 = float(input("Enter the 1st number"))
operation = input("Enter an Operator (+ - * /): ")

num2 = float(input("Enter the 2nd number"))
result = num1 + num2
if operation == "+":
    result = num1 + num2
    print (result)
elif operation == "-":
    result = num1 -num2
    print (result)
elif operation == "*":
    result = num1*num2
    print (result)
elif operation == "/":
    result = num1/num2
print (result)

