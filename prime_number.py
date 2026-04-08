i=9
j=18
a=[]
c=[]
if i<0 and j<0:
    print('It is not prime number ')
else:
    p=range(i,j+1)
    for k in range(i,j+1):
        if k%2==0:
            a.append(k)
        else:
            c.append(k)
print('it is not prime no ',a)
print('it is prime no ',c)