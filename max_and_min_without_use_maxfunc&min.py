s=[]
for i in range(0,4):
    a=int(input("enter a no. "))
    s.append(a)
    s.sort()
    l=len(s)
b=(len(s)-1)
print('min:',s[0])
print("max",s[b])
