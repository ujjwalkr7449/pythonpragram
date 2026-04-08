#1
'''for i in range(1,5):
    for j in range(1,5):
        if j>=i:
            print(j,end=' ')
    print()


 #2

for i in range(1,8):
    for j in range (1,8):
        if j<=i and j>=8-i:
            print(j,end='')
        else:
            print(' ',end='')
    print()
'''''
#1
'''n=int(input('enter a no. of row : '))
for i in range(1,n+1):
    for j in range(1,i+1):
        print('*',end=' ')
    print()

#2
n=int (input('enter a no. of rows :' ))
k=1
for i in range(1,n+1):
    for j in range(1,k+1):
        print('*',end=' ')
    k=k+2
    print()'''''
"""
*
* * *
* * * * *"""

"""
*
* *
* * * 
* * * *
"""
"""for i in range(1,6):
    for j in range(1,6):
        if j<=i:
            print("*",end=' ')
        else:
            print("",end=" ")
    print()
 def add_at_end(self,my_data):    
        new_node = Node(my_data)

"""

"""for i in range (1,6):
    for j in range(1,6):
        if j>=6-i:
            print('*',end='')
        else:
            print(' ',end='')
    print()
"""
# Import html module using the import keyword
import html

# Give the HTML script as static input and store it in a variable.
gvn_html =

# Pass the above given HTML script as an argument to the escape() function to
# encode the given HTML string in ascii string and store it in another variable.
rslt = html.escape(gvn_html)

# Print the ascii string for the given html string.
print("The ASCII string for the given html string is:")
print(rslt)