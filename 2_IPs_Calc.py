x = ""
y = ""

while not x.isnumeric():
    x = input("Enter the first number:")

x = int(x)

while not y.isnumeric():
    y = input("Enter the second number:")
y = int(y)

operation = input("Enter the operation (+, -, *, /, ^): ")
result = 0

if operation == "+":
    result = x + y

if operation == "-":
    result = x - y

if operation == "*":
    result = x * y

if operation == "/":
    result = x / y

if operation == "^" :
    result = 1
    for _ in range(y):
        result *= x   
  
print("Result =", result)