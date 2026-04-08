from datetime import date
import calendar
today=date.today()

print('NOW A TO DAY DATE IS : ',today)
a=int(input('enter a year  :'))
c=calendar.calendar(a)
print(c)