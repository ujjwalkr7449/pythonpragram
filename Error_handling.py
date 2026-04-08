
"""1.TypeERROR
2.ValueError
3.Syntax
4.IndentationError
5.NameError
6.INDEXError
7.I/OError
"""

"""syntax error
def hoo()
    pass"""

"""NameError
def hoo():
    1+name
hoo()"""


"""
IndentationError: unexpected indent
def hoo():
    li=[1,2,3,4]
     li[5]
hoo()"""

'''
IndexError: list index out of range
def hoo():
    li=[1,2,3,4]
    return li[5]
hoo()
'''
'''KeyError: 'c'
def hoo():
    di={'a':1,'b':2}
    return di['c']
hoo()'''

'''
ZeroDivisionError: division by zero
def hoo():
    return 5/0
hoo()'''

'''TypeError: unsupported operand type(s) for +: 'int' and 'str'

age=int(input('enter a age : '))
print(age+'hello')'''

'''ValueError: invalid literal for int() with base 10: 'knkj'

age=int('knkj')
print(age+'hello')'''

'''SyntaxError: unterminated string literal (detected at line 46)
a='a"
print(a)'''
