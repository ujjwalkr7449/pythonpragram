a=int(input('enter a number1 : '))
b=int(input('enter a number2 : '))
s=[]
for i in range(1,11):
    if a%i==0 and b%i==0 :
        s.append(i)
        print(i)
c=max(s)
print('The highest  common factor',c)
