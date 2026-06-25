
num1=input("enter your  first number")
operator=input("enter tour operation (+,-,*,/)")
num2=input("enter your second number")

num1=float(num1)
num2=float(num2)
if operator =="+":
    result=num1+num2
elif operator =="-":
    result=num1-num2
elif operator=="*":
    result=num1*num2
elif operator =="/":
    result=num1/num2
else:
     print("invalid operator")
     result=None
if result is not None:
   print(num1,operator,num2,'=',result)