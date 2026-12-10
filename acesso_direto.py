import os
import mysql.connector
from mysql.connector import Error
from dotenv import load_dotenv

load_dotenv()

try:
    conexao = mysql.connector.connect(
        host=os.getenv("DB_HOST"),
        port=int(os.getenv("DB_PORT")),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        database=os.getenv("DB_NAME")
    )      

    cursor = conexao.cursor()

    # Inserir autor
    sql_autor = """
        INSERT INTO autores (nome, nacionalidade)
        VALUES (%s, %s)
    """

    dados_autor = ("Machado de Assis", "Brasileira")

    cursor.execute(sql_autor, dados_autor)

    autor_id = cursor.lastrowid

    # Inserir livro associado ao autor
    sql_livro = """
        INSERT INTO livros (titulo, ano, autor_id)
        VALUES (%s, %s, %s)
    """

    dados_livro = ("Dom Casmurro", 1899, autor_id)

    cursor.execute(sql_livro, dados_livro)

    conexao.commit()
    # Consultar livros e seus respectivos autores
    sql_consulta = """
        SELECT livros.titulo, livros.ano, autores.nome
        FROM livros
        INNER JOIN autores
            ON livros.autor_id = autores.id
    """

    cursor.execute(sql_consulta)

    resultados = cursor.fetchall()

    print("\n--- Livros cadastrados ---")

    for livro in resultados:
        print(f"Título: {livro[0]}")
        print(f"Ano: {livro[1]}")
        print(f"Autor: {livro[2]}")
        print("-------------------------")

    print("Autor e livro cadastrados com sucesso!")

except Error as erro:
    if 'conexao' in locals() and conexao.is_connected():
        conexao.rollback()

    print(f"Erro ao executar operação: {erro}")

finally:
    if 'cursor' in locals():
        cursor.close()

    if 'conexao' in locals() and conexao.is_connected():
        conexao.close()