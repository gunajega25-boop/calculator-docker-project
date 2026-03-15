print('Simple calculator')

num1 =float(input("Enter first number :"))
op = input("Enter Operator(+,-,*,/):")
num2 = float (input("Enter Second number :"))

if op =="+":
    print("Result :",num1+num2)
elif op == "-":
    print("Result :", num1-num2)
elif op == "*":
    print("Result:",num1*num2)
elif op == "/":
    print("Result:",num1/num2)
