import re
import pandas as pd

# Carregar o arquivo
df = pd.read_csv('data/blocos.csv')

def extrair_coordenadas_google_maps(url):
    """
    Extrai latitude e longitude de um URL do Google Maps.
    
    Procura pelo padrão '@latitude,longitude,zoom' no URL.
    """
    
    # Padrão de expressão regular para encontrar as coordenadas:
    # @ (literalmente o símbolo arroba)
    # (-?\d+\.\d+) (captura números decimais, incluindo o sinal negativo para latitude/longitude)
    # , (literalmente uma vírgula)
    # (-?\d+\.\d+) (captura o segundo número decimal)
    # , (literalmente uma vírgula)
    # \d+z (números inteiros seguidos por 'z', que é o nível de zoom)
    
    # Padrão para URLs que contêm "@latitude,longitude,zoom" (o formato mais comum)
    match_coords = re.search(r'@(-?\d+\.\d+),(-?\d+\.\d+),\d+z', url)
    
    if match_coords:
        latitude = float(match_coords.group(1))
        longitude = float(match_coords.group(2))
        return latitude, longitude
    
    # Padrão para URLs que contêm "!3d-latitude!4d-longitude" (alguns URLs encurtados ou específicos)
    # Exemplo: ...!3d-8.0110645!4d-34.8542213!...
    match_data = re.search(r'!3d(-?\d+\.\d+)!4d(-?\d+\.\d+)', url)
    
    if match_data:
        latitude = float(match_data.group(1))
        longitude = float(match_data.group(2))
        return latitude, longitude
    
    # Se nenhum padrão for encontrado, retorna NaN (Não é um Número)
    return pd.NA, pd.NA

# Aplicar a função para extrair as coordenadas
df[['LATITUDE', 'LONGITUDE']] = df['LOCALIZAÇÃO'].apply(
    lambda x: pd.Series(extrair_coordenadas_google_maps(x))
)

# Exibir as primeiras linhas com as novas colunas
print(df[['BLOCO / TROÇA', 'LOCAL', 'LOCALIZAÇÃO', 'LATITUDE', 'LONGITUDE']].head())

# Se quiser salvar o novo DataFrame em um arquivo CSV
df.to_csv('blocos_com_coordenadas.csv', index=False)