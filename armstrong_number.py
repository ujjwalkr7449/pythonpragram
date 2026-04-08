try:
    print('armstrong program')
    a=int(input('enter  a number : '))
    c=0
    i=a
    while a>0:
        dg=a%10 # it give remainder
        c=c+dg*dg*dg # modulus ka cube and also add the remaining modulus
        a=a//10 # it give floor division
    if i==c :
        print('it is armstrong number')
    else:
        print("it is not armstrong number ")
except:
    print('please enter a number !!!!')
