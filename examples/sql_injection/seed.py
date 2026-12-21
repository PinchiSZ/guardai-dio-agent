"""Cria os bancos fictícios para o laboratório local de SQL Injection.

Use somente em laboratório local, com dados fictícios e sem dados reais.
"""
import sqlite3
import sys
from pathlib import Path

BASE = Path(__file__).resolve().parent
sys.path.insert(0, str(BASE / "fixed"))

from app_secura import hash_senha

SCHEMA = """
CREATE TABLE usuarios (
    username TEXT NOT NULL UNIQUE,
    password TEXT NOT NULL
);
"""

SENHA_EXEMPLO = "SenhaTeste123!"


def criar_banco(caminho: Path, senha: str, com_hash: bool) -> None:
    if caminho.exists():
        caminho.unlink()

    conexao = sqlite3.connect(caminho)
    try:
        conexao.execute(SCHEMA)
        valor = hash_senha(senha) if com_hash else senha
        conexao.execute(
            "INSERT INTO usuarios (username, password) VALUES (?, ?)",
            ("admin", valor),
        )
        conexao.commit()
    finally:
        conexao.close()


def main() -> None:
    vulnerable_dir = BASE / "vulnerable"
    fixed_dir = BASE / "fixed"
    vulnerable_dir.mkdir(exist_ok=True)
    fixed_dir.mkdir(exist_ok=True)

    criar_banco(vulnerable_dir / "banco_de_dados.db", SENHA_EXEMPLO, com_hash=False)
    criar_banco(fixed_dir / "banco_de_dados.db", SENHA_EXEMPLO, com_hash=True)

    print("Bancos fictícios criados.")
    print(f"  Vulnerável: {vulnerable_dir / 'banco_de_dados.db'}")
    print(f"  Corrigido:  {fixed_dir / 'banco_de_dados.db'}")
    print(f"Credencial de teste: admin / {SENHA_EXEMPLO}")
    print("Use apenas em laboratório local, com dados fictícios.")


if __name__ == "__main__":
    main()