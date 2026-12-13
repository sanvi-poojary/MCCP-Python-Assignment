def add(a,b):
    return a+b
def sub(a,b):
    return a-b
def mul(a,b):
    return a*b
def div(a,b):
    if b==0 :
        return"cannot divide by zero"
    return a/b
while True :
    print("\n___SIMPLE CALCULATOR___")
    print("1.Add")
    print("2.Subtract")
    print("3.Multiply")
    print("4.Divide")
    print("5.Exit")
    choice=input("Enter your choice : ")
    if (choice=="5") :
        print("Exitung the program")
        break

    if (choice=="1","2","3","4") :
        num1=float(input("enter the first number : "))
        num2=float(input("enter the second number : "))
        if (choice=="1") :
            print("Sum of two number is : " ,add(num1,num2))
        elif (choice=="2") :
            print("Subtraction of two number is : " ,sub(num1,num2))
        elif (choice=="3") :
            print("Multiplication of two number is : " ,mul(num1,num2))
        elif (choice=="4") :
            print("Division of two number is : ",div(num1,num2))
    else :
        print("Invalid choice.Select 1 to 5")
    