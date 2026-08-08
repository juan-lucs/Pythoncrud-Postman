import sqlite3
from codigo.banco import conectar
from email_validator import validate_email, EmailNotValidError

def cadastrar(nome, email):
    conn = conectar()
    cursor = conn.cursor()

    try:
        email = verificar_email(email)

        cursor.execute(
            "INSERT INTO usuarios (nome, email) VALUES (?, ?)",
            (nome, email)
        )

        conn.commit()
        return "Usuário cadastrado com sucesso!"

    except sqlite3.IntegrityError:
        return "Email já cadastrado!"

    except EmailNotValidError as e:
        return f"Email inválido: {e}"

    finally:
        conn.close()


def verificar_email(email):
    emailinfo = validate_email(email,check_deliverability=True)
    return emailinfo.normalized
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