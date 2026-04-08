my_list=[]
for char in "hello":
    my_list.append(char)
print(my_list)

#list Comprehensions:
my_list=[char for char in 'heelo']
print(my_list)
print()
my_list=[num for num in range(1,10)]
print(my_list)
my_list=[num**2 for num in range(0,11)]
print(my_list)
my_list=[num**2 for num in range(1,10) if num%2==0]
print(my_list)
