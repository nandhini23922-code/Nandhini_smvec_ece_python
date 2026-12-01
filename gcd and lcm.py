a=int(input("enter first number:"))
b=int(input("enter second number :"))
x=abs(a)
y=abs(b)
while y!=0:
    x,y=y,x%y
gcd=x
if a==0 or b==0:
    lcm=0
else:
    lcm=abs(a*b)//gcd

        
