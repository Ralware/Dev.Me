Input = input("Enter 1 For : Addition\nEnter 2 For : Subtraction\nEnter 3 For : Multiplication\nEnter 4 For : Division\nEnter Your Choice : ")

Num1 = int(input("Enter The First Number : "))
Num2 = int(input("Enter The Second Number : "))

if Input == "1":
    print(f"Sum : {Num1+Num2}")
elif Input == "2":
    print(f"Difference : {Num1-Num2}")
elif Input == "3":
    print(f"Product : {Num1*Num2}")
elif Input == "4":
    print(f"Quotient : {Num1/Num2}")
else:
    print("Invalid Input!")