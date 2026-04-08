'''  palindromic number is a number that remains the same when its digits
are reversed. In other words,
it has reflectional symmetry across a vertical axis '''

while True:
    try:
        i=int(input('enter a number : '))
        s=0
        a=i
        while i>0:
            dg=i%10
            s=s*10+dg
            i=i//10
        if a==s:
            print('it is a Palindrome Number')
            break
        else:
            print('it is not palindrome number')
    except :
        print('please enter a number ')