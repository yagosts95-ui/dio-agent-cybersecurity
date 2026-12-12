import sqlite3

def fazer_login(usuario, senha):
    conexao = sqlite3.connect('banco_de_dados.db')
    cursor = conexao.cursor()
    try:
        cursor.execute(
            "SELECT id FROM usuarios WHERE username = ? AND password = ?",
            (usuario, senha),
        )
        resultado = cursor.fetchone()
    finally:
        conexao.close()

    return "Acesso Permitido" if resultado else "Acesso Negado"