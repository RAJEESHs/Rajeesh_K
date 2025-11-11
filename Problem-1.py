class Calculator:
    def add(self,a,b):
        return a+b
    def subtract(self,a,b):
        return a-b
    def multiply(self,a,b):
        return a*b
    def division(self,a,b):
        if b==0:
            return "Error: Division by Zero is not possible"
        return a/b
    
while(1):
    a=float(input("Enter the First Number a:"))
    b=float(input("Enter the Second Number b:"))
    operation=input("Enter Your operation(add,sub,mul,div):").lower()

    calc=Calculator()

    if(operation=="add"):
        print(f"Result For your Addition {a} + {b}:",calc.add(a,b))
    
    elif(operation=="sub"):
        print(f"Result For your Subraction {a} - {b}:",calc.subtract(a,b))
    
    elif(operation=="mul"):
        print(f"Result For your Multiplication {a} * {b}:",calc.multiply(a,b))

    elif(operation=="div"):
        print(f"Result For your Division {a} / {b}:",calc.division(a,b))

    else:
        print("Invaild operation Please choose add, sub, mul, or div")

    again=input("Do you want to continue again this opration: ").lower()
    if(again!="yes"):
        break