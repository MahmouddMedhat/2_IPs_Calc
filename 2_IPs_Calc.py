import os
ANSWER = "answer.txt"
def show_hist():
    if os.path.exists(ANSWER):
      with open(ANSWER, "r") as f:
          print("last number was "+f.read())

show_hist()

x = ""
y = ""

while not x.isnumeric():
    x = input("Enter the first number:")

x = int(x)

while not y.isnumeric():
    y = input("Enter the second number:")
y = int(y)
operation = ""
while operation not in ("+", "-", "*", "/", "^"):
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

file = open("answer.txt", "w")
file.write(f"{result}\n")

print("Result =", result)