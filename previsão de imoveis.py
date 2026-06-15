# 1- importando bibliotecas
# 2- carregando dados
# 3- Transformando em DataFrame
# 4- Separando variáveis independentes (x) e dependete (y)
# 5- Criando e treinado o modelo
# 6- Inserindo dados sobre o novo imovel
# 7- Fazendo uma previsão para uma nova casa 

# 1 - importando bibliotecas
import pandas as pd
from sklearn.linear_model import LinearRegression

# 2 - carregando dados
data=pd.read_excel("C:/Users/frank/OneDrive/Desktop/python 2026/PrevisaoDeValoresDeImovel/TabelaDeImoveis.xlsx")

data

# 3 - Transformando em DataFrame
df=pd.DataFrame(data)

# 4- Separando variáveis independentes (x) e dependete (y)
x=df[['Tamanho', 'Acabamento', 'Localizacao', 'Piscina', 'Garagem', 'Tipo']] #dois conchetes garantindo que ele fique bidmecional, eixo x e o eixo y 
y=df['Preco']

# 5 - Criando e treinado o modelo
modelo=LinearRegression()
modelo.fit(x, y) #fit significa que ele vai analisar as variavel x em relação a y, ou o y em relação ao x.

# 6- Inserindo dados sobre o novo imovel
a=int(input('Metros quadrados: '))
b=int(input('Nota do acabamento de 1 a 5: '))
c=int(input('Nota da localização de 1 a 5: '))
d=int(input('Possui piscina? 0 para não, 1 para sim: '))
e=int(input('Possui garagem? 0 para não, 1 para sim: '))
f=int(input('Qual o tipo do imovel? 0 para apartamento, 1 para casa: '))

# 7- Fazendo uma previsão para uma nova casa
nova_casa=[[a, b, c, d, e, f]]
previsao=modelo.predict(nova_casa)

print(f'O preço previsto para o imóvel é: R${previsao[0]:.2f}')