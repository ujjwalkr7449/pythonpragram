l1=[1,2,3]
l2=[4,5,6,4,4]
l2.reverse()
sum=0
l1.reverse()
num=0
for i in l1 :
    dg=i%10
    sum=sum*10+dg
for i in l2 :
    dg=i%10
    num=num*10+dg
a=sum+num
b2=str(a)
di=0
li=[]
for i in b2:
    li.append(i)
li.reverse()
print(li)


#print('a is',a)
#print(sum)
#print(num)
'''dg=eval(i)%10
    di=di*10+dg'''
'''li.append(di)
print(li)
a3=(li.pop())
print(a3)'''
#not solve it
'''class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        sum=0
        num=0
        l2.reverse()
        l1.reverse()
        for i in l1 :
            dg=i%10
            sum=sum*10+dg
        for i in l2 :
            dg=i%10
            num=num*10+dg
        a=sum+num
        b2=str(a)
        di=0
        li=[]
        for i in b2:
            li.append(i)
            li.reverse()
        print(li)

        '''















