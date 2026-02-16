num1=int(input("enter a frist number"))
num2=int(input("enter a second number"))

op=input("enter operators(+,-,*,/,):")

if op == "+":
    print("result=",num1+num2)
elif op =="-":
    print("result=",num1-num2)
elif op == "*":
    print("result=",num1*num2)       
elif op =="/":
    if num2!=0:
        print("result=",num1/num2)
    else:
        print("not divided by zero")    
else:
    print("invalid operation")        