a=("""ENCAPSULATION: ENCAPSULATION IS THE BINDLING OF DATA AND FUNCTION THAT MANIPULATE THE
DATA AND WE ENCAPSULATE INTO ON BIG OBJECT SO THAT WE KEEP EVERYTHING IN THIS BOX THAT USER OR CODE
   OR OTHER MACHINE CAN INTERACT WITH IN THIS DATA AND FUNCTION""" )
print(a.capitalize())
class Playercharacter:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def run(self):
        print('keep running ')
    def speak(self):
        print(f'my name is {self.name} and i am {self.age} years old')
i = input("enter a your name : ")
l= int(input('enter a your age : '))
p1=Playercharacter(i,l)
p1.speak()
