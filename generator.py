#range()
print(list(range(1,11)))
#Create generators functions
def makelist(num):
    result=[]
    for i in range(num):
        result.append(i)
    return result
my_list=makelist(10)
print(my_list)
