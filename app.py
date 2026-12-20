"""Laboratório local: autenticação demonstrativa com consulta parametrizada."""
import hashlib
import hmac
import secrets
import sqlite3

ITERACOES = 600_000


def derivar(senha, salt):
    return hashlib.pbkdf2_hmac("sha256", senha.encode(), salt, ITERACOES)


def banco_demo():
    """Banco em memória, contas fictícias exclusivamente para testes."""
    conn = sqlite3.connect(":memory:")
    conn.execute("CREATE TABLE usuarios (nome TEXT PRIMARY KEY, salt BLOB, hash BLOB)")
    for nome, senha in (("aluno", "senha-ficticia-de-teste"), ("d'agua", "outra-ficticia")):
        salt = secrets.token_bytes(16)
        conn.execute("INSERT INTO usuarios VALUES (?, ?, ?)", (nome, salt, derivar(senha, salt)))
    return conn


def login(conn, nome, senha):
    linha = conn.execute(
        "SELECT salt, hash FROM usuarios WHERE nome = ?", (nome,)
    ).fetchone()
    if linha is None:
        return False
    salt, hash_armazenado = linha
    return hmac.compare_digest(derivar(senha, salt), hash_armazenado)


if __name__ == "__main__":
    conn = banco_demo()
    try:
        print("Login ficticio valido:", login(conn, "aluno", "senha-ficticia-de-teste"))
        print("Senha incorreta recusada:", not login(conn, "aluno", "incorreta"))
        print("Nome com apostrofo tratado como dado:", login(conn, "d'agua", "outra-ficticia"))
    finally:
        conn.close()
