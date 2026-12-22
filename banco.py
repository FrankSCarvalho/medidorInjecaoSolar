import sqlite3

CAMINHO_BANCO = "medicoes.db"

def abrir_banco():
    conexao = sqlite3.connect(CAMINHO_BANCO)
    conexao.row_factory = sqlite3.Row
    conexao.execute("""
        CREATE TABLE IF NOT EXISTS medicoes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            data TEXT NOT NULL,
            consumo INTEGER NOT NULL,
            injecao INTEGER NOT NULL,
            resultado INTEGER NOT NULL
        )
    """)
    return conexao

def inserir_dados(data, consumo, injecao):
    conexao = abrir_banco()
    consumo = int(consumo)
    injecao = int(injecao)
    resultado = injecao - consumo

    conexao.execute(
        "INSERT INTO medicoes (data, consumo, injecao, resultado) VALUES (?,?,?,?)",
        (data, consumo, injecao, resultado)
    )
    conexao.commit()
    conexao.close()

def listar_dados():
    conexao = abrir_banco()
    cursor = conexao.execute(
        "SELECT id, data, consumo, injecao, resultado FROM medicoes ORDER BY id"
    )
    dados = [dict(linha) for linha in cursor.fetchall()]
    conexao.close()
    return dados