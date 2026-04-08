sample_dict={
    'a':1,
    "b":2

}
my_dict={k:v**2 for k,v in sample_dict.items()}
print(my_dict)
my_dict={k:v**2 for k,v in sample_dict.items() if v%2==0 }
print(my_dict)

my_dict={num:num**2 for num in [1,2,3,4]}
print(my_dict)