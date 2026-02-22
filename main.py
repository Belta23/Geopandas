#import libs
import geopandas as gpd
import matplotlib.pyplot as plt

#baixar dados
#BAIXEI MANUAL E DEIXEI NA PASTA DADOS

#LER ARQUIVOS

data = gpd.read_file('dados/SP_Municipios_2024.shp')

# Ver as primeiras linhas
print(data.head(50))

# Ver as colunas
print(data.columns)

# Ver informações gerais (tipo, memória, geometria)
print(data.info())

# Visualização básica
data.plot()
plt.show()

#visualizando com outro design
data.plot(figsize=(16,14), facecolor='white', edgecolor='black')
plt.show()

#filtro e salvar dados
gdf_Rp=data[data['NM_MUN'] == 'Ribeirão Preto']
gdf_Rp.plot()
plt.show()

#Salvar apenas o mapa de Ribeirão

gdf_Rp.to_file("dados/RP.json", driver="GeoJSON")