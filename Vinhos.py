#Importei as Bibliotecas
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
from wordcloud import WordCloud
import matplotlib.colors as mcolors

#Importei o CSV
df = pd.read_csv('winemag-data-130k-v2.csv')

traducao_paises = {
    'US': 'Estados Unidos',
    'France': 'França',
    'England': 'Inglaterra',
    'Italy': 'Itália',
    'Spain': 'Espanha',
    'Portugal': 'Portugal',
    'Chile': 'Chile',
    'Argentina': 'Argentina',
    'Australia': 'Austrália',
    'Germany': 'Alemanha',
    'Austria': 'Áustria',
    'South Africa': 'África do Sul',
    'New Zealand': 'Nova Zelândia',
    'Israel': 'Israel',
    'Canada': 'Canadá',
    'Greece': 'Grécia',
    'Romania': 'Romênia',
    'Hungary': 'Hungria',
    'Brazil': 'Brasil',
    'Turkey': 'Turquia',
    'Slovenia': 'Eslovênia',
    # Adicione mais conforme necessário...
}
# Substituir os nomes na coluna 'country' usando o dicionário
df['country'] = df['country'].replace(traducao_paises)


#(1- Saida de vinhos por Pais[Pode renomear esse titulo se for preciso](Grafico de linhas)(Q1, Q7)
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Seleciona os 10 países com mais vinhos
top_paises = df['country'].value_counts().head(10)
df_top = df[df['country'].isin(top_paises.index)]

# Agrupa por país: quantidade e média de pontos
grouped = df_top.groupby('country').agg({
    'country': 'count',
    'points': 'mean'
}).rename(columns={'country': 'quantidade', 'points': 'media_pontos'}).sort_values(by='quantidade', ascending=False)

# Define paleta
palette = "magma"

# === GRÁFICO 1: Quantidade de vinhos (colunas) ===
plt.figure(figsize=(10, 5))
sns.barplot(x=grouped.index, y=grouped['quantidade'], palette=palette)
plt.ylabel('')
plt.xlabel('')
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# === GRÁFICO 2: Média de Pontos por País (linha) ===
magma_palette = sns.color_palette("magma", as_cmap=False)
cor_magma = magma_palette[3]  # por exemplo, a 4ª cor
plt.figure(figsize=(10, 5))
sns.lineplot(x=grouped.index, y=grouped['media_pontos'], marker='o', linewidth=2, color=cor_magma)
plt.title('Média de Pontuação por País')
plt.ylabel('Média de Pontos')
plt.xlabel('')
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()


#(2- Média de pontos por país)[Pode renomear esse titulo se for preciso](Q2, Q4, Q5)(Boxsplot vertical)
mean_points = df.groupby('country')['points'].mean().sort_values(ascending=False).head(10)

plt.figure(figsize=(10, 6))
ax = sns.barplot(x=mean_points.index, y=mean_points.values, palette="magma")
plt.xlabel('')
plt.xticks(rotation=45)
plt.grid(False)

# Adiciona os valores no topo das colunas
for i, v in enumerate(mean_points.values):
    ax.text(i, v + 0.3, f'{v:.1f}', ha='center', va='bottom')

plt.tight_layout()
plt.show()


#(3- Os tipos de vinhos q temos)[Pode renomear esse titulo se for preciso](Grafico de linhas)
top_varieties = df['variety'].value_counts().head(10)

plt.figure(figsize=(10,6))
sns.barplot(x=top_varieties.values, y=top_varieties.index, palette="magma")
#plt.xlabel('Quantidade')
plt.ylabel('')
plt.tight_layout()
plt.show()


#(4- Media de pontos(Grafico de colunas) por preço(Lineplot)Custo beneficio)(Q8, Q13)"Gerar 2 graficos um de colunas e um de lineplot
# Top 10 variedades de vinho mais comuns (quantidade de saídas)
top_vinhos = df['variety'].value_counts().head(10)

plt.figure(figsize=(10, 6))
sns.barplot(x=top_vinhos.index, y=top_vinhos.values, palette="magma")
plt.ylabel('')
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()


# Calcula a média de preço para as mesmas 10 variedades de vinho
preco_medio_vinhos = df[df['variety'].isin(top_vinhos.index)].groupby('variety')['price'].mean().loc[top_vinhos.index]

plt.figure(figsize=(10, 6))
sns.lineplot(
    x=preco_medio_vinhos.index,
    y=preco_medio_vinhos.values,
    marker='o',
    color=sns.color_palette("magma", 1)[0]
)
plt.title('Preço Médio dos Top 10 Vinhos Mais Vendidos')
plt.ylabel('')
plt.xlabel('')
plt.xticks(rotation=45)
plt.grid(False)  # <- Remove as linhas da grade
plt.tight_layout()
plt.show()

# Filtra os 10 degustadores que mais avaliaram vinhos
top_tasters = df['taster_name'].value_counts().head(10).index
df_top_tasters = df[df['taster_name'].isin(top_tasters)]

# Cria o boxplot horizontal
plt.figure(figsize=(12, 6))
sns.boxplot(
    data=df_top_tasters,
    x='points',
    y='taster_name',
    palette="magma"
)
#plt.title('Distribuição das Avaliações dos 10 Degustadores que Mais Avaliaram Vinhos')
#plt.xlabel('Pontuação do Vinho')
plt.ylabel('')
plt.grid(False)
plt.tight_layout()
plt.show()

print(df['taster_name'].value_counts().head(10))

top_tasters = df['taster_name'].value_counts().head(10).index
media_por_taster = df[df['taster_name'].isin(top_tasters)].groupby('taster_name')['points'].mean().sort_values(ascending=False)
print(media_por_taster)

texto = " ".join(desc.lower() for desc in df['description'].dropna())

# Cria a nuvem de palavras
wordcloud = WordCloud(
    width=1000,
    height=500,
    background_color='white',
    colormap='magma',  # trocado para 'magma' como solicitado antes
    max_words=200
).generate(texto)

# Exibe a nuvem
plt.figure(figsize=(15, 7))
plt.imshow(wordcloud, interpolation='bilinear')
plt.axis('off')
plt.title('Nuvem de Palavras das Descrições dos Vinhos (sem "wine")', fontsize=16)
plt.tight_layout()
plt.show()