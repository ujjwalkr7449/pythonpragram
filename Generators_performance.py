from time import time
def performance(fn):
    @performance
    def long_time():
        print('1')
    for i in range(10000000):
        i*5
    @performance
    def long_time2():
        print('2')

    for i in range(10000000):
        i*5
    performance(long_time())
    performance(long_time2(8))
    print(long_time2)99
'GIVE NOT ANY OUT PUT ?????? PROBLEM OCCURE '