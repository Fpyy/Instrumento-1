'''
3) Uma empresa de logística cobra uma taxa extra por excesso de peso em encomendas internacionais. 
Sabendo que a taxa é de R$ 7,50 por quilo excedente, construa um programa que: (Valor: 3,0 pontos)
Peça ao usuário para digitar apenas a quantidade de quilos em excesso da encomenda (ex: 2.4).
Calcule o valor total da taxa de excesso.
Requisito de Saída: Exiba o resultado utilizando Strings Formatadas. 
O valor da taxa deve aparecer com o símbolo da moeda (R$) e obrigatoriamente com duas casas decimais.
'''

# 7,50 p 1kg excedente
# Digitar qtd de kg em ex
# Calcular o valor
# R$ e formatacao 2 casas decimais

kg = float(input('Insira os quilos em excesso da encomenda: '))
valor_final = kg * 7.50

print('O valor é R$ {:8.2f}'.format(valor_final))