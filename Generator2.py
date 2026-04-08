'''def generator_function(num):
    for i in range(num):
        yield i

for item in generator_function(11):
    print(item*2)
'''
def generator_function(num):
    for i in range(num):
        yield i*2

g=generator_function()
next(g)
next(g)
print(next(g))

'''the Yield keyword in Python is similar to a return 
statement used for returning values or objects in Python.
 However, there is a slight difference. '''