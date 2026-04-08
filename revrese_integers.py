'''x=-123
sum=0
while 0<x:
    dg=x%10
    sum=sum*10+dg
    x=x//10
print(sum)'''
'''i =11
n=i
r=0

while i>0:
    digit = i%10
    r= r*10+digit
    i=i//10
print(r)

if n==r:
    print("It is Pal",r)
else:
    print('Not pal', i)
    '''
p=-113
u=str(p)
sum=0
if 0>p:
    for i in u[::-1]:
        while 0 < p:
            dg = p % 10
            sum = sum * 10 + dg
            p = p // 10
    print(-sum)



