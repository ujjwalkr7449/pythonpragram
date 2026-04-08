print('''Abstraction means hiding of information or abstracting and giving access to only 
what\'s necessary''')
class Playercharter:
    def __init__(self,name ,age):
        self.name= name
        self.age=age

    def run(self):
        print('keep running')
    def speak(self):
        print(f'my name is {self.name} and i am {self.age} years old')

player=Playercharter('ujjwal ', 18)
print(player.name)
print(player.age)
player.speak()
print((1,2,3,4).count(1))
print(len((1,2,3,4)))

