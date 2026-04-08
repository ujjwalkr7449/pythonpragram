print("it program a cubes .."
      "which want to end a digit ..")
a=int(input('enter a number : '))
for i in range(1,a+1):
    a=i*i*i
    print(i,'==',a)
    if i%10==0:
        print("")

print('its program in square ..')
t=int(input('enter a number : '))
for i in range(1,t+1):
    d=i*i
    print(i,"==",d)
    if i%10==0:
        print(' ')
