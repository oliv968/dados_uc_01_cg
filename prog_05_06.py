#Utilizando a estrutura do programa anterior, identifique a idade da pessoa mais velha.

# Entrada dos dados
soma = 0
idade_mais_velha = 0
nome_mais_velha = 0

#Processamentos de dados
for i in range(10):
    nome = input('Informe o seu nome : ')
    idade = int(input(f'Informe a sua idade: ')) 
    if idade > maior:
        maior = idade 
     soma = soma + idade

    # Saída dos dados

    media = soma / (i+1)
    print(f'A soma das idades foi {soma} anos.')
    print(f'A Média das Idades fi {media:.1f} anos.')
    print(f'A idade da Pessoa mais Velha é {maior} anos.')
               
        
