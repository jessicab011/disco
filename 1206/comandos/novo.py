import mysql.connector

def rep_em_lote (qtd_add, *ids_alvo):
    if len(ids_alvo) == 0:
        print("Erro: você precisa informar pelo menos um id de um disco")
        return
    try:
        conexao = mysql.connector.connect(
        host= "localhost",
        user = "root",
        password = "soul_code",
        database = "disco" 
        )
        cursor = conexao.cursor()

        print(f"Inicando reposição de +{qtd_add} unidades para os ids solicitados")

        for id_disco in ids_alvo:
            cursor.execute("SELECT nome FROM disco WHERE id = %s", (id_disco,))
            resultado = cursor.fetchone()

            if not resultado:
                print(f"Erro disco com id {id_disco} não existe no sistema")
                continue
            nome_disco = resultado[0]

            cursor.execute("""
                UPDATE disco
                SET quantidade = quantidade + %s
                WHERE id = %s        
            """, (qtd_add, id_disco))

            print(f"Foram add {qtd_add} do(s) seguintes discos {nome_disco}")

        conexao.commit()
    except mysql.connector.Error as erro:
        conexao.rollback()
        print(f"Erro fatal de banco de dados: {erro}")
    finally:
        if 'conexao' in locals() and conexao.is_connected():
            cursor.close()
            conexao.close()    