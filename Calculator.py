
def calculator():
    print ("Welcome to Simple Calculator")
    print ("Choose operation: +,-*,/")

    op = input ('Enter operation:')

    num1 = float(input("Enter first number:"))
    num2 = float(input("Enter your second number:"))

    if op =="+":
       print ("Result :{num1 + num2}")
    elif op ==("-"):
         print(f"Result:{num1 - num2}")
    elif op =="*":
         print("Result: {num1 *num2"})
    elif op =="/":
         if num2 !=0:
        print(f"Result :"{num1 / num2}")
    else:
    print (f"Error:Cannot divide by zero
           
")
   else :    
        print ("invalid operation")
calculator()