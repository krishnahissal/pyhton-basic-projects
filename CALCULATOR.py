
x = int(input("enter 1st number:"));
y = int(input("enter 2nd number:"));
z = str(input("ENTER the OPERATOR: + - * /"))

if z == "+":
    print(x + y)
    print(f"{x} {z} {y} = {x + y}")
elif z == "-":
    print(x - y)
    print(f"{x} {z} {y} = {x - y}")
elif z == "*":
    print(f"{x} {z} {y} = {x * y}")
elif z == "/":
    print(f"{x} {z} {y} = {x / y}")
else:
    print("your operator is invalid")