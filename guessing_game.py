from  random import randint

ans=randint(0,10)

print(ans)
while True:
    try:
        i=int(input('Guess a no . : '))
        if 0<i and 11>i:
            if i==ans:
                print('you are genius!!! ...')
                break
            else:

                print('opps try again !!!!... ')

        else:
            print('hello bozo said 1 - 10 number only ')
    except ValueError:
        continue
