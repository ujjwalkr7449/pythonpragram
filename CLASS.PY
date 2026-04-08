'''class Person:
  def __init__(self, name, age):
    self.name = name
    self.age = age

  def myfunc(self):
    print("Hello my name is " + self.name)

p1 = Person("hello", 36)
p1.myfunc()


class Hello:
    def __init__(self,name,age):
        self.name=name
        self.age=age
    def myfunc(self):
        print('hello my name is : '+self.name)
p2=Hello('ujjwal',23)
p2.myfunc()'''''
class Playercharacter:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    def run(self,name1):
        self.name1=name1

        print('keep runing only',name1)
        return 'done'
p3=Playercharacter('UJJWAL ',19)
p3.run('broo')