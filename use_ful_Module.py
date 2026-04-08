from collections import Counter,defaultdict,OrderedDict

li=[1,2,3,4,4,4,5]
print(Counter(li))
'''Counter it count how many element are occure  in our programme'''
dic= defaultdict (lambda :'does not exit', {'a':1,'b':2})
print(dic['c'])# how to fix it .. fixed by defaultdict in lambda

#print(dic['c'])

d = {'c':100}
d['a']=1
d['b']=2

d2={'c':100}
d2['b']=2
d2['a']=1

print(d2==d) #it depend only same key and value only

