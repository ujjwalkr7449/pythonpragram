while True:

    i=int(input('enter a no. : '))
    sc=0 #sum of all element of cube
    num=i
    while num>0:
        dg=num%10 # it gives remainder
        sc=sc+dg*dg*dg   # sum of element and cube of remainders
        num=num//10 # it gives quotes and only gives integer part
    if i==sc:
        print("it is armstrong no. : ",sc)
    else:
        print('it is not armstrong no. :',sc)

