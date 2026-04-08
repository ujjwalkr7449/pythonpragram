some_list=['a','b','c','c','d','n','m','m']
duplicates=[]
for value in some_list:
    if some_list.count(value)>1:
        if value not in duplicates:
            duplicates.append(value)
print(duplicates)


some_list=['a','s','e','j','l','l']
duplicates=[x for x in  some_list if some_list.count(x)>1]