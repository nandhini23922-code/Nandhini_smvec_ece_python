number=int(input("enter number:"))
if number==0:
    print("binary=0")
else:
    binary=""
    while number>0:
        remainder=number%2
        binary=str(remainder)+binary
        number//=2
    print("binary=",binary)
    
    
 
    
