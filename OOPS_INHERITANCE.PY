class User():
    def sign_in(self):
        print('logged in ')
class wizard(User):
    def __init__(self,name,power):
        self.name=name
        self.power=power

    def attrack(self):
        print(f'attracking power of {self.power}')

class Archer(User):
    def __int__(self,name,number_arrow):
        self.name=name
        self.number_arrow=number_arrow

    def attract(self):
        print(f'Attracking with arrows: arrows lelF-{self.number_arrow}')
wizard1=wizard('ujjwal',60)
print(isinstance(wizard,object))


# instance (5,int): it is check a value is true or false


