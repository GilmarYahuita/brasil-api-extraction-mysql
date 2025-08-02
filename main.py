import requests
import mysql.connector

conn = mysql.connector.connect(
    host='localhost',
    user='root',
    password='admin123',
    database='dronec'
)

cursor = conn.cursor()

estados_url = "https://brasilapi.com.br/api/ibge/uf/v1"
response = requests.get(estados_url)
estados = response.json()

for estado in estados:
    sta_id = estado['id']
    sta_uf = estado['sigla']
    sta_name = estado['nome']
    sta_region_code = estado['regiao']['sigla']
    sta_region_name = estado['regiao']['nome']

    cursor.execute("""
        INSERT INTO state (sta_id, sta_uf, sta_name, sta_region_code, sta_region_name)
        VALUES (%s, %s, %s, %s, %s)
        ON DUPLICATE KEY UPDATE sta_name=VALUES(sta_name)
    """, (sta_id, sta_uf, sta_name, sta_region_code, sta_region_name))
    conn.commit()

    cidades_url = f"https://brasilapi.com.br/api/ibge/municipios/v1/{sta_uf}"
    cidades_response = requests.get(cidades_url)
    cidades = cidades_response.json()

    for cidade in cidades:
        cty_code_ibge = int(cidade['codigo_ibge'])
        cty_name = cidade['nome']

        cursor.execute("""
            INSERT INTO city (cty_code_ibge, cty_name, sta_id)
            VALUES (%s, %s, %s)
            ON DUPLICATE KEY UPDATE cty_name=VALUES(cty_name)
        """, (cty_code_ibge, cty_name, sta_id))

    conn.commit()

cursor.close()
conn.close()

print("Estados e cidades inseridos com sucesso!")
