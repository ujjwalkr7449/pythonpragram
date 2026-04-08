
'''while True:
    s=input("enter a name : ")
    some_list=list(s)
    duplicates=[]
    for value in some_list:
        if some_list.count(value)>1:
            if value not in duplicates:
                duplicates.append(value)
    print(duplicates,s)

'''''
some_list=input('enter a name : ')
duplicate=[x for x in some_list if some_list.count(x)>1] #without set
print('with out set',duplicate)
duplicate=set([x for x in some_list if some_list.count(x)>1]) # with set
print('with set',duplicate)
print('set are reduce a duplicates..')






"""from collections import Counter
i=input('enter a character : ')
u=list(i)
print(Counter(i))"""




