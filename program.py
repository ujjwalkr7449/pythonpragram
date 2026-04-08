'''
1 fibnacci series
2 lcm
3 hcf
4 palindrom
5 find the duplicate
6 armstorng number
7 check leap year
8 prime number
9 find odd no and even nmber
10 some basic formula based on area( area)
11 calcultors
12  Input addition program
13...
'''

'''
# 1 fibnacci number
p= int (input('enter a no. :'))
a=-1
b=1
for i in range(1,p+1):
    c=a+b
    print(c,end=',')
    a=b
    b=c
print('\n')

#2 lcm
print('\n')
k= int(input('ENTER a 1st multiple'))
j= int(input('ENTER a 2nd Multiple'))
a=1
for i in range(1,11):
    if k%i==0 and j%i==0:
        print(i,end=' ,')
        a=a+i
print('lcm is',a)
'''
'''
#3 HCF
a=int(input('enter a 1st factor : '))
b=int(input('enter a 2nd factor : '))
s=[]
for i in range(1,10):
    if a%i==0and b%i==0:
        print(i,end=' ')
        s.append(i)

t=max(s)
print(f'\nhigest common factor is {t}')

'''

'''#4 PALINDROM NUMBER

#spelling or word are unchanged when reversed spelling and word is known as palindrom no. ex=121=121,aba=aba

num = int(input('enter a number : '))
a=num
rev=0
s=''
while num>0:
    dg=num%10
    num=num//10
    rev=rev*10+dg
print(rev)
if a==rev:
    print(a,'is  palindrome number')
else:
    print(a,'it is a not palindrome nuber ')

'''

''''#5 find duplicates
#s=list(input('enter a alphabet or digit '))
#s=['u','j','j','w','a','l']
print('find Duplicate')
s=list(input('enter a alphabet or digit  :- '))
duplicate=[]
for i in s:
    if s.count(i)>1:
        if i not in duplicate:
            duplicate.append(i)
print(duplicate)
'''''

''''#6 armstrong number
print('armstrong number ')
num=int(input('enter a digit : '))
a=num
c=0
while num>0:
    dg=num%10
    c=c+dg*dg*dg
    num=num//10

print(c)

if c==a:
    print('it is a armstrong number ')
else:
    print('NOT ARAMSTRONG NUMBER ')





'''''
''''#7 check leaf year
#4centure are divide or 4 divided by leaf year and 100 not equal leaf year   is known leaf year
y=int(input('input a year: '))
if y%400==0:
    print('leaf year')
else:
    if y%4==0 and y%100!=100:
        print ('it is a LEAF YEAR')
    else:
        print('it is NOT LEAF YEAR')

#8 prime number
a=int(input('enter a no.: '))
if a<2:
    print('its IS NOT PRIME NO. ')
else:
    for i in range(2,a):
        if i%a==0:
            print('iT is NOT PRIME NO.')
            break
        else:
            print('IT IS PRIME NO. ')
            break

#9 check ODD NO. OR EVEN NO.
a= int(input("enter no. to check odd or even no. :- "))
if a%2==0:
    print('IT IS EVEN NO..')
else:
    print('IT IS ODD NO..')
'''
""""# CALCULATORS PROGRAMM
print('% it gives remainder, // it quatend ,+,-,** exponent ,* multiple , / Divides')
a=int(input ('enter a 1st number : '))
b=int(input ('enter a 2st number : '))
c=input('Enter a Operetor ')

while True:
    if c=='+':
        print(a+b)

    elif c=='-':
        print(a-b)


    elif c=='*':
        print(a*b)

    elif c=='/':
        print(a/b)


    elif c=='//':
        print(a//b)


    elif c=='%':

        print(a%b)
    break
"""

'''u=0
for i in range(2,21):
    if i%2==0:
        u=u+i*i
print(u)

i=int(input(" enter a no. :"))

print(i*i)


c=99547
k=687
print(c//k)

#x=(x(x+1))/2'''

"""def sum(s,a):
    s.append(a)

s=[]
i=int(input('enter a no. for addition  '))
u=0
while True:
    (sum(s,i))
    u=u+i
    if 00==i:
        break"""

'''c=0
while True:
    i = input("enter addition  symbol : ")
    e=int(input(" enter a no : "))
    if i=='+':
        c=c+e
    elif '='==i:
            break
print('ADDITION OF ALL NUMBER IS : ',c)'''

"""s=[]
print('The remove element form addition program  the press 00')
print('FOR THE STOP THE ADDITION THE PREE OO0')
while True:
    e=int(input('ENTER A NUMBER FOR ADDITION : '))
    s.append(e)
    print(s)
    print(sum(s))
    if 00==e:
        o=1
        s.pop(o)
        print(s)
        print(sum(s))
    elif 000==e:
        break
"""""






