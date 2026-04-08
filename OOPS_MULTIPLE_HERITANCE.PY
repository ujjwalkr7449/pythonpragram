class User():
    def sign_in(self):
        print('logged in ')
class Wizard(User):
    def __init__(self,name,power):
        self.name=name
        self.power=power

    def attack(self):
        print(f'attack with power of {self.power}')

class Archer(User):
    def __init__(self,name,arrow):
        self.name=name
        self.arrow=arrow

    def check_arrows(self):
        print(f'{self.arrow} remaining')

    def run(self):
        print('run really Fast !!!!')

class Hybridborg(Wizard,Archer):
    def __init__(self,name,power,arrow):
        Archer.__init__(self,name,arrow)
        Wizard.__init__(self,name,power)

hb1=Hybridborg('borgie',50,100)
hb1.check_arrows()
hb1.attack()
print(hb1.sign_in())

