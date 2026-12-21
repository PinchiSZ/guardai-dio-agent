"""Login seguro: consulta parametrizada e senha armazenada com hash.

Requisitos do esquema da tabela `usuarios`:
    username TEXT NOT NULL UNIQUE
    password TEXT NOT NULL   -- valor gerado por hash_senha(), NUNCA a senha em texto puro
"""

import hashlib
import hmac
import secrets
import sqlite3

PBKDF2_ALGORITMO = "sha256"
PBKDF2_ITERACOES = 600_000
SALT_BYTES = 16
TAMANHO_MAX_USUARIO = 150
TAMANHO_MAX_SENHA = 1024
CAMINHO_BD = "banco_de_dados.db"

_HASH_EXEMPLO = None


def hash_senha(senha: str) -> str:
    """Cria o hash de armazenamento: pbkdf2_sha256$iteracoes$salt$hash."""
    if not isinstance(senha, str):
        raise TypeError("senha deve ser texto")
    sal = secrets.token_bytes(SALT_BYTES)
    digest = hashlib.pbkdf2_hmac(
        PBKDF2_ALGORITMO, senha.encode("utf-8"), sal, PBKDF2_ITERACOES
    )
    return f"pbkdf2_{PBKDF2_ALGORITMO}${PBKDF2_ITERACOES}${sal.hex()}${digest.hex()}"


def _verificar_hash(senha: str, armazenado: str) -> bool:
    """Compara a senha com o hash usando tempo constante."""
    try:
        algoritmo, iteracoes, sal_hex, digest_hex = armazenado.split("$")
        if algoritmo != f"pbkdf2_{PBKDF2_ALGORITMO}":
            return False
        sal = bytes.fromhex(sal_hex)
        esperado = bytes.fromhex(digest_hex)
        calculado = hashlib.pbkdf2_hmac(
            PBKDF2_ALGORITMO, senha.encode("utf-8"), sal, int(iteracoes)
        )
    except (ValueError, AttributeError, TypeError):
        # Formato inesperado (ex.: senha em texto puro legada): falha fechado.
        return False
    return hmac.compare_digest(calculado, esperado)


def _hash_exemplo() -> str:
    """Hash fixo para igualar o tempo de resposta quando o usuário não existe."""
    global _HASH_EXEMPLO
    if _HASH_EXEMPLO is None:
        _HASH_EXEMPLO = hash_senha(secrets.token_urlsafe(32))
    return _HASH_EXEMPLO


def fazer_login(usuario: str, senha: str, caminho_bd: str = CAMINHO_BD) -> str:
    if not isinstance(usuario, str) or not isinstance(senha, str):
        return "Acesso Invalido!"
    if not usuario or not senha:
        return "Acesso Invalido!"
    if len(usuario) > TAMANHO_MAX_USUARIO or len(senha) > TAMANHO_MAX_SENHA:
        return "Acesso Invalido!"

    conexao = None
    try:
        conexao = sqlite3.connect(caminho_bd, timeout=5)
        cursor = conexao.cursor()
        # Parâmetro vinculado: o valor de `usuario` nunca é interpretado como SQL.
        cursor.execute(
            "SELECT password FROM usuarios WHERE username = ?",
            (usuario,),
        )
        linha = cursor.fetchone()
    except sqlite3.Error:
        # Mensagem genérica: não vaza detalhes do banco para o cliente.
        return "Acesso Invalido!"
    finally:
        if conexao is not None:
            conexao.close()

    if linha is None:
        # Custa o mesmo trabalho de um hash para não revelar qual usuário existe.
        _verificar_hash(senha, _hash_exemplo())
        return "Acesso Invalido!"

    if _verificar_hash(senha, linha[0]):
        return "Acesso Permitido!"
    return "Acesso Invalido!"