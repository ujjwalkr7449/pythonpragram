'''while True:
    try:
        age=int(input('what is your  age???? : '))
        print(10/age)
    except ValueError:
        print('please enter a number : !!!!')
    except ZeroDivisionError:
        print('please enter a age higher than Zero !!!!!...')
    else:
        print('thank you!!! ')'''
def sum(num,num2):
    try:
        return num+num2
    except TypeError as err:
        print(f'please enter number= {err}')
print(sum('w',2))
# as is alias
def sum(num,num2):
    try:
        return num/num2
    except (TypeError,ZeroDivisionError) as err:
        print(f'please enter number= {err}')
print(sum(1,2))
print(sum(1,0))
print(sum('1',1))

