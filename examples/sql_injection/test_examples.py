"""Testes automatizados do laboratório SQL Injection antes e depois.

Use apenas com dados fictícios, em laboratório local.
"""
import os
import sqlite3
import tempfile
import unittest
from pathlib import Path
import importlib.util

BASE = Path(__file__).resolve().parent


def carregar_modulo(nome: str, caminho: Path):
    spec = importlib.util.spec_from_file_location(nome, caminho)
    modulo = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(modulo)
    return modulo


vulnerable = carregar_modulo("app_vulnerable", BASE / "vulnerable" / "app.py")
fixed = carregar_modulo("app_secura", BASE / "fixed" / "app_secura.py")

SCHEMA = """
CREATE TABLE usuarios (
    username TEXT NOT NULL UNIQUE,
    password TEXT NOT NULL
);
"""

SENHA_EXEMPLO = "SenhaTeste123!"
PAYLOAD_INJECAO = "admin' OR '1'='1' --"


def criar_banco(caminho: Path, linhas) -> None:
    conexao = sqlite3.connect(caminho)
    try:
        conexao.execute(SCHEMA)
        conexao.executemany(
            "INSERT INTO usuarios (username, password) VALUES (?, ?)",
            linhas,
        )
        conexao.commit()
    finally:
        conexao.close()


class TestExemploVulneravel(unittest.TestCase):
    def setUp(self):
        self.tempdir = tempfile.TemporaryDirectory()
        self.addCleanup(self.tempdir.cleanup)

        self.banco = Path(self.tempdir.name) / "banco_de_dados.db"
        criar_banco(self.banco, [("admin", SENHA_EXEMPLO)])

        self.cwd_anterior = os.getcwd()
        self.addCleanup(os.chdir, self.cwd_anterior)
        os.chdir(self.tempdir.name)

    def test_login_valido(self):
        self.assertEqual(
            vulnerable.fazer_login("admin", SENHA_EXEMPLO),
            "Acesso Permitido!",
        )

    def test_senha_incorreta(self):
        self.assertEqual(
            vulnerable.fazer_login("admin", "senha-errada"),
            "Acesso Invalido!",
        )

    def test_injecao_sql_contorna_autenticacao(self):
        self.assertEqual(
            vulnerable.fazer_login(PAYLOAD_INJECAO, "qualquer"),
            "Acesso Permitido!",
        )


class TestExemploCorrigido(unittest.TestCase):
    def setUp(self):
        self.tempdir = tempfile.TemporaryDirectory()
        self.addCleanup(self.tempdir.cleanup)

        self.banco = Path(self.tempdir.name) / "banco_de_dados.db"
        hash_senha = fixed.hash_senha(SENHA_EXEMPLO)
        criar_banco(self.banco, [("admin", hash_senha)])

    def test_login_valido(self):
        self.assertEqual(
            fixed.fazer_login(
                "admin",
                SENHA_EXEMPLO,
                caminho_bd=str(self.banco),
            ),
            "Acesso Permitido!",
        )

    def test_senha_incorreta(self):
        self.assertEqual(
            fixed.fazer_login(
                "admin",
                "senha-errada",
                caminho_bd=str(self.banco),
            ),
            "Acesso Invalido!",
        )

    def test_injecao_sql_nao_contorna_autenticacao(self):
        self.assertEqual(
            fixed.fazer_login(
                PAYLOAD_INJECAO,
                "qualquer",
                caminho_bd=str(self.banco),
            ),
            "Acesso Invalido!",
        )


if __name__ == "__main__":
    unittest.main()