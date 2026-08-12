num1 = 7
num2 = 4
num3 = 73

if num1 <= num2 <= num3:
    print(num1, num2, num3)
elif num2 <= num1 <= num3:
    print(num2, num1, num3)
elif num3 <= num2 <= num1:
    print(num3, num2, num1)
else: 
    print("Wrong number")