
#PERCENT
while True:
    print('')
    print('PERCENT PROGRAM ARE : select a no. its limit are 1 to 6 only ')
    print('1.Profit_Percent')
    print('2.Lose_percent')
    print('3.selling_percent_for_GAIN')
    print('4.selling_percent_for_LOSE')
    print('5.Cost_price_for_GAIN')
    print('6.Cost_price_for_LOSE')
    print('7.selling_price_lose')
    print('8.selling_price_for_Gain')
    i=int(input('Enter a program number which want:  '))
    if i==1:
        print('welcome to profit percent program')
        sp=int(input('Enter a selling price  : '))
        cp=int(input('enter a cost price '))
        c=(sp-cp/cp)*100
        print(c)
    elif i==2:
        print('welcome to loss percent program')
        sp=int(input('Enter a selling price : '))
        cp=int(input('Enter a cost price: '))
        c=(cp-sp/cp)*100
        print(c)
    elif i==3:
        g=int(input('Enter a GAIN : '))
        cp=int(input('Enter a cost price: '))
        sp=((100+g*100)/100)*cp
        print(sp)
    elif i==4:
        l=int(input('Enter a loss : '))
        cp=int(input('Enter a cost price: '))
        sp=((100+l*100)/100)*cp
        print(sp)
    elif i==5:
        g=int(input('Enter a GAIN : '))
        sp=int(input('Enter a selling price: '))
        cp=(100/(100+g*100))*sp
        print(cp)
    elif i==6:
        l=int(input('Enter a loss : '))
        sp=int(input('Enter a selling price: '))
        cp=(100/(100-l))*sp
        print(cp)

    elif i==7:
        cp=int(input('enter a cost price :'))
        print('enter a profit')
        p=int(input('selling price: '))-int(input('cost price: '))
        print(p)
    elif i==8:
        cp=int(input('enter a cost price :'))
        l=int(input('enter a cost price'))-int(input('enter a selling price '))
        print(l)





















