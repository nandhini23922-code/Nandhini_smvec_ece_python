'''number=int(input("enter a number:"))
original=number
digit=len(str(number))
total=0
while number>0:
    digit=number%10
    total+=digit**digits
    number //=10
if total==original:
    print("armstrong number")
else:
    print("not an armstrong number")'''




'''number=abs(int(input("enter a number:")))
frequency=[0]*10
if number==0:
    frequency[0]=1
while number>0:
    digit=number%10
    frequency[digit]+=1
    number //=10
for digit in range(10):
    if frequency[digit]>0:
        print(digit,":",frequency[digit])'''

'''a=input("enter a number:").split()
for i in range(len(a)):
    a[i]=int(a[i])
print("original list:",a)
i=0
while i<len(a)-1:
    temp=a[i]
    a[i]=a[i+1]
    a[i+1]=temp
    i+=2
print("Swapped list:",a)'''


a=int(input("Enter a number:"))
b=int(input("Enter a number:"))
return a+b


