import calendar
from datetime import date
print(' 1.Current date View ')
print(' 2.Year View')
print(' 3.Year and Month View')
o=int(input('Enter a choice which you want it ?? : '))
while True:
    try:
        if o==1:
            today=date.today()
            print(today)
            break
        elif o==2:
            i=int(input('Enter a year : '))
            a=calendar.calendar(i)
            print(a)
        elif o==3:
            i=int(input('Enter a Year : '))
            m = int(input('Enter a month :  '))
            b=calendar.month(i,m)
            print(b)
        else:
            print('please enter 1 to 3 only ')
            break
    except:
        print("hello, please Enter a year or month name not enter a word ")



