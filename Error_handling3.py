while True:
    try:
        age=int(input('Enter a age ??? '))
    except ValueError:
        print('please enter a no. ')
        continue
    except ZeroDivisionError:
        print('please enter age higher than 0 ')
    else:
        print("Thanks You !! ")
        break
