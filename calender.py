# particular month will show
import calendar
year=int(input('enter a year : '))
month=int(input('enter a month : '))
cal=calendar.month(year,month)
print(cal)


#entire month of calendar show
import calendar
y=int(input('enter a year :'))
mycal=calendar.calendar(y)
print(mycal)



#set the day which you want it in month

import calendar
y=int(input('enter a year : '))
m=int(input('enter a month : '))
calendar.setfirstweekday(calendar.SUNDAY)
cal=calendar.month(y,m)
print(cal)





import calendar
i=int(input('enter a no. : '))
m=int(input('enter a month : '))
cal=calendar.month(i,m)
print(cal)



from datetime import date

today=date.today()
