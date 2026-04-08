while True:
    print('1.Enter  one for cube program')
    print('2.Enter two  for a square program')
    a=int(input('enter a no. which you want it : '))


    if a==1:
        print('you select a cube program')
        s = int(input('enter a initial no. : '))  # starting values
        f = int(input('enter a stop no. : '))  # stop values

        for i in range(s,f+1):
            c=i*i*i
            print(i,'=',c)
    elif a==2:

        print('you select a square program')
        s = int(input('enter a initial no. : '))  # starting values
        f = int(input('enter a stop no. : '))  # stop values
        for i in range(s,f+1):
            c=i*i
            print(i,'=',c)
    else:
        print('invalid enter a no. and anything')
