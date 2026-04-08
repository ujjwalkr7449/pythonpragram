""""i =11
n=i
r=0

while i>0:
    digit = i%10
    r= r*10+digit
    i=i//10
if n==r:
    print("It is Pal", i)
else:
    print('Not pal', i)
    
    """""
"""i=int(input("enter a no ."))
num=i
r=0

while num>0:
    digit=num%10
    r=r*10+digit
    num=num//10
if i==r:
    print('it is palindrom no.',i)
else:
    print('it is not palindrom no.',i)

"""""
i=121
num=i
r=0
while num>0:
    dg=num%10
    r=r*10+dg
    num=num//10
if i==r:
    print("it is palindrom",r)
else:
    print("it is not palindrom",r)