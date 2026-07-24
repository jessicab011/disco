import mysql.connector

def cadastrar_disco():
    print("\n------ CADASTRAR NOVO DISCO ----------")
    novo_titulo = input("Qual o nome do disco? ").strip()
    novo_artista = input("Qual o artista do disco? ").strip()
    
    try:
        novo_ano = int(input("Qual o ano de lançamento? "))
        novo_preco = float(input("Qual o preço de venda? "))
        nova_qtd = int(input("Qual a quantidade inicial do estoque? "))
        novo_genero = input("Qual o genero do disco? ").strip()

    except ValueError:
        print("ERRO: Ano, preço e quantidade devem ser valores numéricos válidos.")
        return

    try:
        conexao = mysql.connector.connect(host="localhost", user="root", password="soul_code", database="disco")
        cursor = conexao.cursor()

        cursor.execute("""
            INSERT INTO disco (nome, artista, ano, preco, quantidade, categoria)
            VALUES (%s, %s, %s, %s, %s, %s)

        """, (novo_titulo, novo_artista, novo_ano, novo_preco, nova_qtd, novo_genero))
        conexao.commit()
        print(f"Disco '{novo_titulo}' salvo com sucesso.")

    except mysql.connector.Error as erro:
        conexao.rollback()
        print(f"Motivo tecnico: {erro}")
        print("Valor não alterado")
    finally:
        if 'conexao' in locals() and conexao.is_connected():
            cursor.close()
            conexao.close()