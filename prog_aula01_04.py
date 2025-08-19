#- Escreva um programa que, leia dois valores para as variáveis A e B e efetue a troca dos valores de forma que a variável A passe a possuir o valor da variável B e a variável B passe a possuir o valor da variável A. Apresente os valores trocados.

# Entrada dos dados
a = int(input('Informe um valor para a Variável A: '))
b = int(input('Informe um valor para a Variável B:'))
# Procesamentos de dados
aux = a
a = b
b = aux
#Saída dos dados
print('O valor da Variável A é:',a)
print('O valor da Variável B é:',b)