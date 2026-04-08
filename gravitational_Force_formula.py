'''Gravitational Force Formula :

Gravitational Force = ( G *  m1 * m2 ) / ( r ** 2 )
'''
m1=int(input('enter a mass1 : '))
m2=int(input('enter a mass2 :'))
r=int(input('enter a radius :'))

G= 6.67 *10**(-11)
GF=(G*m1*m2)/(r**2)
print(GF)

