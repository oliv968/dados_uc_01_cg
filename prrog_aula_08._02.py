# O Departamento Estadual de Meteorologia solicitou o desenvolvimento de um programa que leia um conjunto indeterminado de temperaturas, ao final informe a menor e a maior temperatura, bem como a média delas.

quantidade = 4
temperaturas = []

for i in range(quantidade): 
    temp = float(input(f'Informe a {i+i} temperatura'))
    temperaturas.append(temp)

menor = min(temperaturas)
maior = max(temperaturas)
media = sum(temperaturas) / len(temperaturas)

print('----RESULTADOS----')
print(f'Menor Temperatura: {menor:.1f}°C')
print(f'Maior Temperatura: {maior:.1f}°C')
print(f'A Média das temperatura: {media: 2f}°C')
                                