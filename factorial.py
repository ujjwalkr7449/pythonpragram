# NOTE :- reversed function it used reversed all element of sequence eg:- list,string
# tuple, range etc syntax is reversed(sequence...)
'''n=int(input('enter a no. :'))
a=1

for i in reversed(range(1,n+1)):
    a=a*i
print('the factorial value = {}'.format(a))
'''''
''''# multiple a value of calculators 
u=[]
while True:
    i = int(input('enter a no. : '))
    j = int(input('enter a 2nd no. : '))
    c=i*j
    print('MULTIPELICATION IS : ',c)
    u.append(c)
    print('RECORD OF ALL MULTIPLECATION',u)'''''


# factorials program
i=int(input('enter a no. : '))
a=1
for i in reversed(range(1,i+1)):
    a=a*i

    print(a)
print('factorial value ={}'.format(a))




