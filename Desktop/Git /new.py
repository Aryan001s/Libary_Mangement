# we are Making the simple Calculator using python
a=int (input("Enter the Number"))
b=int(input("Enter the Second Number"))
opration= input("Enter the opration (+ , - , *, /,%):")
if opration =="+":
    print("This is Addtion",a+b)
if opration == "-":
    print("This is Subtration",a-b) 
if opration == "*":
    print("This is Multiplication",a*b) 
if opration == "/":
    print("This is Division",a/b)
if opration == "%":
    print(a+b,"This is Modulus")
