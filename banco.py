import sqlite3

CAMINHO_BANCO = "medicoes.db"

def abrir_banco():
    conexao = sqlite3.connect(CAMINHO_BANCO)
    conexao.execute("""
        CREATE TABLE IF NOT EXISTS medicoes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            data TEXT NOT NULL,
            consumo INTEGER NOT NULL,
            insecao INTEGER NOT NULL,
            resultado INTEGER NOT NULL
        )
    """)
    return conexao

def inserir_dados(data, consumo, injecao):
    db = abrir_banco()
    consumo = int(consumo)
    injecao = int(injecao)
    resultado = injecao-consumo

    db.insert({'data': data, 'consumo': consumo, 'injecao': injecao, 'resultado': resultado})

    db.close()

def listar_dados():
    db = abrir_banco()
    dados = db.all()
    db.close()
    return dados