import calendar

x=int(input('enter a year : '))
# X==YEAR
if x%400==0 :
    print('IT IS A LEAF_YEAR : ',x)
    cal=calendar.month(x,2)
    #cal=calendar.calendar(x) # IT SHOW ALL MONTH OF YEAR WHICH YOU ENTER
    print(cal)

elif x%4==0 and x%100!=0:
    print('IT IS LEAF YEAR : ',x)
    #cal=calendar.calendar(x)
    cal=calendar.month(x,2)
    print(cal)
else:
    cal=calendar.month(x,2)
    print('IT IS NOT LEAF_YEAR : ',x)