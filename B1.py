'''
1)  Faça um programa que peça dois números inteiros (X e Y) e um número real (Z). Calcule e mostre: (Valor: 3,0 pontos)
O produto do triplo da variável X com o dobro da variável Y.
A soma de metade da variável X com a variável Z.
A variável Y elevada ao quadrado.
'''

X = int(input('Insira um número X Inteiro: '))
Y = int(input('Insira um número Y Inteiro: '))
Z = float(input('Insire um número Z Real: '))

print('Calculo completo: ')

print('O produto do triplo da variável X com o dobro da variável Y é: ', 3 * X + 2 * Y)
print('A soma da metade da variável X com a variável Z é: ', X / 2 + Z)
print('A variável Y elevada ao quadrado é: ', Y ** 2)