x=-123
sum=0
a=9
n=9
print(a==n)
while x<0:
    print(x)
    dg=x%10
    num=-10+dg
    print(num)
    sum=-sum*10+num
    x=x//10
print(sum)