a = int(input("enter first number : "))
b = int(input("enter second number: "))
operator = input("enter operator (+,-,*,/): ")
if operator == "+":
    result=a+b
elif operator =="-" :   
    result=a-b
elif operator =="*":
    result = a*b
elif operator =="/"    :
  
    if b==0:
        print("division by zero not allowed ")
    else:
        result = a/b
else :
    print("invalid operator ")
    
if operator in ["+" , "-" , "*" ] or (operator == "/" and b!=0):
     
     print("Result=" , result )
if result > 0 :
     print("positive ")
elif  result < 0 :
     print("negative")
else:
     print("zero")
