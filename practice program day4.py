'''rating=int(input())
match rating:
    case 5:
        print("ecelleant")
    case 4:
        print("very good")
    case 3:
        print("good")
    case 2:
        print("average")
    case 1:
        print("poor")
    case _:
        print("invalid rating")'''

'''tem=int(input())
if(tem <18):
    print("turn on heating")
elif(18>=25):
    print("comfortable temperatur")
elif(26>=35):
    print("turn on cooling")
else:
    print("critical temperature alert")'''

'''for i in range(1,11):
    print(i)'''
'''i=1
while i<=10:
    print(i)
    i+=1'''
'''for i in range(1,7):
    for j in range(1,7):
        print(i,j)'''
'''i=2
while i<=10:
    print(i)
    i+=2'''
'''n=10
i=1
total=0
while i<=n:
    total+=i
    i+=1
print(total)
'''

'''for i in range(11,0,-1):
    print(i)'''

'''word="python"
for s in word:
    print(s)'''
'''a=[10,20,30,40]
for i in a:
    print(i)'''
'''n=int(input())
reverse=0
    while n>0:
        digit=n%10
        reverse=reverse*10+digit
        n//=10'''
'''n=int(input())
factorial=1
for i in range(1,n+1):
    factorial*=i
print(factorial)'''
'''n=int(input())
for i in range(1,11):
    print(n,"x",i,"=",n*i)'''
'''n=int(input())
a=0
b=1
for i in range(n):
    print(a,end=" ")
    c=a+b
    a=b
    b=c'''
'''n=int(input())
count=0
if n<2:
    print("not prime")
else:
    for i in range(1,n+1):
        if n%i==0:
            count=count+1
    if count==2:
        print("prime")
    else:
        print("not prime")'''
'''
n=int(input())
total=0
for i in range(1,n):
    if(n%i==0):
        total+=i
        print(total)
    elif(total==n):
       print("perfect number")
    else:
        print("not perfect number")'''

'''n=int(input())
n=abs(n)
count=0
if n==0:
    count=1
else:
    while n>0:
        count+=1
        n//=10
print(count)'''
'''
ch=str(input())
n=0
count=0
if('a'>=ch>='e'or 'i'>=ch>='o' or ch>='u'):
    count=1
else:
    while n>0:
        count+=1
        ch//=10
print(count)'''
'''
a=input()
count=0
for i in a:
    if i in "aeiouAEIOU":
        count+=1
print(count)'''
'''
number=int(input())
largest=int(input())
second=None
for i in range(n-1):
    num=int(input())
    if num > largest:
        second =largest
        largest=num
    elif num < largest:
        if second is None or num >second:
            second=num
if second is None:
    print("No second largest distinct number")
else:
    print(second)'''
n=int(input())
result=0
place=1
while n>0:
    digit=n%10
    if digit !=0:
        result=digit*place+result
        place*=10
        n//=10
print(result)    





















