i=int(input('Enter a year : '))
if i%400==0:
    print("it is leap year ")

else:
    if i%4==0 and i%100!=0:
        print('i ia leap year ')
    else:
        print("it is not leap year ")