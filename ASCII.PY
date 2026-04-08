#chr() it convert ascii character into ascii value
#org() it convert ascii value into ascii character
'''i=int(input('enter a ascii no. '))
a=chr(i)
print(a)
i=input('enter a character ')
a=ord(i)
print(a )
'''

print('series of ascii character are ')
a=int(input('enter  a character for initial ascii char :'))
b=int(input('enter  a character for final ascii char :'))
for i in range(a,b):
    print(chr(i),'==',i)


while True:
    i = input('\nenter a name : ')
    a=i.strip()
    for n in a :
        print(ord(n),end=' ')

