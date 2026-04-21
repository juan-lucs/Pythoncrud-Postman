import sqlite3
from codigo.banco import conectar
def cadastrar(nome, email):
    conn = conectar()
    cursor = conn.cursor()

    try:
        cursor.execute(
            "INSERT INTO usuarios (nome, email) VALUES (?, ?)",
            (nome, email)
        )
        conn.commit()
        return "Usuário cadastrado com sucesso!"
    except sqlite3.IntegrityError:
        return "Email já cadastrado!"
    finally:
        conn.close()


def listar():
    conn = conectar()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM usuarios")
    usuarios = cursor.fetchall()

    conn.close()
    return usuarios


def atualizar(id, nome, email):
    
    conn = conectar()
    cursor = conn.cursor()

    cursor.execute(
        "UPDATE usuarios SET nome = ?, email = ? WHERE id = ?",
        (nome, email, id)
    )

    conn.commit()

    if cursor.rowcount == 0:
        conn.close()
        return "Usuário não encontrado"

    conn.close()
    return "Usuário atualizado com sucesso!"


def deletar(id):
    conn = conectar()
    cursor = conn.cursor()

    cursor.execute("DELETE FROM usuarios WHERE id = ?", (id,))
    conn.commit()

    if cursor.rowcount == 0:
        conn.close()
        return "Usuário não encontrado"

    conn.close()
    return "Usuário deletado com sucesso!"