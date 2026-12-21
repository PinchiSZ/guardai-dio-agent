"""Exemplo deliberadamente vulnerável a SQL Injection.

Uso exclusivo em laboratório local, com banco isolado e dados fictícios.
Nunca executar em sistemas reais, de terceiros ou sem autorização.
"""

import sqlite3

def fazer_login(usuario, senha):
    conexao = sqlite3.connect('banco_de_dados.db')
    cursor = conexao.cursor()

    query = f"SELECT * FROM usuarios WHERE username = '{usuario}' AND password = '{senha}'"

    cursor.execute(query)
    resultado = cursor.fetchone()
    conexao.close()

    if resultado:
        return "Acesso Permitido!"
    else:
        return "Acesso Invalido!"