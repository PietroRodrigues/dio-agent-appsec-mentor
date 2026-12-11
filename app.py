import sqlite3


def fazer_login(usuario, senha):
    # Conectar ao banco de dados SQLite
    conn = sqlite3.connect("banco_de_dados.db")
    try:
        cursor = conn.cursor()
        cursor.execute(
            "SELECT 1 FROM usuarios WHERE usurname = ? AND password = ?",
            (usuario, senha),
        )
        result = cursor.fetchone()
    finally:
        conn.close()

    if result:
        return "Acesso Permitido"
    return "Acesso Negado"