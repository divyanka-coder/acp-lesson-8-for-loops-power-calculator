
n = int(input("Enter the number: "))
p = int(input("Enter the power: "))

result = 1

for i in range(p):
    result = result * n

print("The power the number",n,"is:", result)
