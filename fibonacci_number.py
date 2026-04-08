i=int(input('Enter a fibonacci number : '))
a = -1
b = 1
while i>0:

    c=a+b
    i-=1
    print(c)
    a=b
    b=c


from datetime import date
date=date.today()
print(date)
