import mysql.connector

def buscar_discos():
    print("\n========BUSCAR DISCO ========")
    termo_busca = input("Digite o nome do disco ou artista: ").strip().lower()
    try:    
        conexao = mysql.connector.connect(host="localhost", user = "root", password="soul_code", database="disco")
        cursor = conexao.cursor()
        cursor.execute("""
            SELECT id, nome, artista, ano, preco, quantidade, categoria
            FROM disco           
            WHERE ativo = 1 AND(
                LOWER(nome) LIKE %s OR
                LOWER(artista) LIKE %s OR
                LOWER(categoria) LIKE %s OR                )
        """, (f"%{termo_busca}%", f"%{termo_busca}%", f"%{termo_busca}%"))
        resultados = cursor.fetchall()

        cursor.close()
        conexao.close()

        if len(resultados) == 0:
            print("Nenhum resultado encontrado")
        else:
            for disco in resultados:
                print(f"[{disco[0]}] [{disco[1]}] {disco[3]}|Disco: ({disco[2]}) | Genero: {disco[6]} | R$ {disco[4]:.2f} | Estoque: {disco[5]}")
    except  mysql.connector.Error as erro:
        print(f"Erro fatal de conexão com o banco{erro}")
    finally:
        if 'conexao' in locals() and conexao.is_connected():
            cursor.close()
            conexao.close()

def exibir_catalogo_ordenado():
    while True:
        print("\n--- CATÁLOGO ORDENADO---")
        print("1. Ordem Alfabética")
        print("2. Mais Baratos Primeiro")
        print("3. Mais Caros Primeiro")
        print("4. Maior Estoque Primeiro") 
        print("0. Voltar pro Menu")
        ordem = input("Escolha a ordenação: ")

        if ordem == "0":
            break

        query_base = "SELECT nome, preco, quantidade FROM disco WHERE ativo = 1"
        if ordem == "1":
            query_base = f"{query_base} ORDER BY LOWER(nome) ASC"
        elif ordem == "2":
            query_base = f"{query_base} ORDER BY preco ASC"
        elif ordem == "3":
            query_base = f"{query_base} ORDER BY preco DESC"
        elif ordem == "4":
            query_base = f"{query_base} ORDER BY quantidade DESC"
        else:
            print("Opção invalida")
            continue

        try:
            conexao = mysql.connector.connect(host="localhost", user = "root", password="soul_code", database="disco")
            cursor = conexao.cursor()

            cursor.execute(query_base)
            estoque_ordenado = cursor.fetchall()
            cursor.close()
            conexao.close()
            for disco in estoque_ordenado:
                print(f"- {disco[0]:<20} | R$ {disco[1]:.2f} | Qtd: {disco[2]}")

        except mysql.connector.Error as erro:
            print(f"Erro fatal de conexão com o banco: {erro}")
        finally:
            if 'conexao' in locals() and conexao.is_connected():
                cursor.close()
                conexao.close()