a=int(input('enter a number : '))
b=int(input('enter a number : '))
s=[]
j=1
for i in range(1,11):
    if a%i==0 and b%i==0:
        s.append(i)
        j=j*i
print('lowest factor are : ',s)
print('the lcm is : ',j)
