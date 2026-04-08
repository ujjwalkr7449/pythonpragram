class Person:

    def __init__(self,name,age):
        self.name=name
        self.age=age

    def helo(self):
        print('hey bozoo , i am ujjwal ')
    def coco(self):
        print('helooooo',self.name,self.age)

p=Person('UJJWAL',18)
print(p.name)
print(p.age)
p.helo()
p.coco()