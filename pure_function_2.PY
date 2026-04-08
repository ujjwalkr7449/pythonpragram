"1.map()"
sq=[]
for i in [1,2,3]:
    sq.append(i*2)
print(sq)

my_list=[1,2,3]
def multiple_by2(item):
    return item*2
a=(list(map(multiple_by2,my_list)))
print('mapping are : ',a)

"2.zip()"
a=[1,2,3,4]
b=[7,9,8,5]
a=(list(zip(a,b)))
print('the zip are : ',a)

"3.Filter()"
my_list=[1,2,3,4]
def only_odd(item):
    return item%2!=0
a=(list(filter(only_odd,my_list)))
print('The Filter is : ',a)

"4.reduce()"





