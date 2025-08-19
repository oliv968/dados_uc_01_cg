## Criando um programa para armazenar o nome e a idade de 5 pessoas em uma lista

# Coletando o dados
nomes = []
idades = []
for i in range (5):
    nomes.append(input('Informe o Nome'))
    idades.append(int(input('Informe a idade:')))
print('LISTAGEM DOS USUÁRIOS')
for i in range(5):
print(f'{nomes[i] - {idades[i]}}')
