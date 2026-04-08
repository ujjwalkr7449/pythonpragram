while True:
    try:
        i=int(input('enter a age : '))

        raise  Exception ('hey cut it out')

    except ZeroDivisionError:
        print('please enter a higher than 0')
        break
    else:
        print('Thanks you')
    finally:
        print("ok , i am finally done ")
    print('cam you hear me ???')