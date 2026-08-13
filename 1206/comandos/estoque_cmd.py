
import mysql.connector

def alterar_preco():
    try:
        id_produto = int(input("Digite o [ID] do disco: "))
    except ValueError:
        print("ERRO: O ID deve ser um número.")
        return
    try:
        conexao = mysql.connector.connect(host="localhost", user="root", password="soul_code", database="disco")
        cursor = conexao.cursor()

        cursor.execute("SELECT nome, preco FROM disco WHERE id = %s", (id_produto,))
        disco = cursor.fetchone()
        if not disco:
            print("ERRO: ID INVALIDO, DISCO N ENCONTRADO")
            return
        try:
            novo_preco = float(input(f"Digite o novo preço para o disco '{disco[0]}' (preço atual: R$ {disco[1]}): "))
        except ValueError:
            print("ERRO: O preço deve ser o valor numerico")
            return
       
        cursor.execute("UPDATE disco SET preco = %s WHERE id = %s", (novo_preco, id_produto) )
        conexao.commit()
        print("Preço atualizado com sucesso!!!!!! :)")

    except mysql.connector.Error as erro:
        conexao.rollback()
        print("Erro fatal no banco de dados transação cancelada!")
        print(f"Motivo tecnico: {erro}")
        print("O estoque foi restaurado e nenhuma nota fiscal corrompida foi gerada")
    finally:
        if 'conexao' in locals() and conexao.is_connected():
            cursor.close()
            conexao.close()


def repor_estoque():
    try:
        id_produto = int(input("Digite o [ID] do disco: "))
    except ValueError:
        print("ERRO: O ID deve ser um número.")
        return
    
    try:
        conexao = mysql.connector.connect(host="localhost", user="root", password="soul_code", database="disco")
        cursor = conexao.cursor()

        cursor.execute("SELECT nome, quantidade FROM disco WHERE id = %s", (id_produto,)) 
        disco = cursor.fetchone()   

        if not disco:
            print("ERRO: ID INVALIDO")
            return

        try:
            qtd_reposicao = int(input(f"Quantas unidades de '{disco[0]}' você deseja repor? [Atual: {disco[1]}]: " ))
        except ValueError:
            print("Quantidade deve ser um numero inteiro")
            return

        if qtd_reposicao <= 0:
            print("ERRO: QUANTIDADE INVALIDA")
        else:
                cursor.execute("UPDATE disco SET quantidade = quantidade + %s WHERE id = %s", (qtd_reposicao, id_produto))
                conexao.commit()
        print("ESTOQUE ATUALIZADO COM SUCESSO!!!! :)")
    except mysql.connector.Error as erro:
        conexao.rollback()
        print("Erro fatal no banco de dados transação cancelada!")
        print(f"Motivo tecnico: {erro}")
        print("O estoque foi restaurado e nenhuma nota fiscal corrompida foi gerada")
    finally:
        if 'conexao' in locals() and conexao.is_connected():
            cursor.close()
            conexao.close()


def exibir_relatorios_expressos():
    print("\n======RELATORIOS EXPRESOS============")
    print("Discos em ALERTA DE ESTOQUE (menos que 5): ")

    try:
        conexao = mysql.connector.connect(host="localhost", user="root", password="soul_code", database="disco")
        cursor = conexao.cursor()
        cursor.execute("SELECT nome FROM disco WHERE quantidade < 5")  
        estoque_baixo = [linha[0] for linha in cursor.fetchall()]

        if len(estoque_baixo) == 0:
            print("Nenhum disco com estoque baixo")
        else:
            print(", ".join(estoque_baixo))  

        print("Discos populares abaixo de R$ 40,00: ")
        cursor.execute("SELECT nome FROM disco WHERE preco <= 40.0")
        estoque_baratos = [linha[0] for linha in cursor.fetchall()]

        if len(estoque_baratos) == 0:
            print("Nenhum disco barato")
        else:
            print(", ".join(estoque_baratos))

    except mysql.connector.Error as erro:
        conexao.rollback()
        print("Erro fatal no banco de dados transação cancelada!")
        print(f"Motivo tecnico: {erro}")
        print("O estoque foi restaurado e nenhuma nota fiscal corrompida foi gerada")
    finally:
        if 'conexao' in locals() and conexao.is_connected():
            cursor.close()
            conexao.close()



def desativar_disco():
    while True:
        print("\n ====DESATIVAR DISCO NO CATALÓGO=====")
        try:
            id_produto = int(input("Digite o ID do disco ou 0 para voltar ao menu: "))
        except ValueError:
            print("ERRO: o ID deve ser um número")
            return
        if id_produto == 0:
            break
        try:
            conexao = mysql.connector.connect(host="localhost", user = "root", password="soul_code", database="disco")
            cursor = conexao.cursor()

            cursor.execute("SELECT nome FROM disco WHERE id = %s AND ativo = 1", (id_produto,))
            disco = cursor.fetchone()

            if not disco:
                print("Erro: Disco não encontrado ou já foi desativado")
                return
            
            print("Digite 0 para voltar ao menu")
            confirmar = input(f"Tem certeza que deseja excluir disco '{disco[0]}'? Historico de vendas sera mantido? (s/n)").strip().lower()

            if confirmar == '0':
                break

            elif confirmar == 's':
                cursor.execute("UPDATE disco SET ativo = 0 WHERE id = %s", (id_produto,))
                conexao.commit()
                print("Disco desativado do catalogo com sucesso!")
            else:
                continue

        except mysql.connector.Error as erro:
            conexao.rollback()
            print(f"Motivo tecnico: {erro}")
            print("Valor não alterado.")
    
        finally:
            if 'conexao' in locals() and conexao.is_connected():
                cursor.close()
                conexao.close()

def alt_inf():
    print("======Alterar Informações=====")

    try:
        id_produto = int(input("Digite o ID do disco: "))
    except ValueError:
        print("Erro: O id deve ser um número")
        return
    try:
        conexao = mysql.connector.connect(host="localhost", user = "root", password="soul_code", database="disco")
        cursor = conexao.cursor()

        cursor.execute("SELECT nome, artista, ano, categoria FROM disco WHERE id = %s", (id_produto,))
        disco = cursor.fetchone()

        if not disco:
            print("ERRO: DISCO NÃO ENCONTRADO")
            return
        print(f"Editando disco: {disco[0]} | Artista: {disco[1]} | ano: {disco[2]}")
        print("(Se não quiser alterar algum elemento, deixe em branco e aperte enter)")

        novo_nome = input(f"Alterar nome do disco [{disco[0]}] para: ").strip() or disco[0]
        novo_artista = input(f"Alterar nome do artista [{disco[1]}] para: ").strip() or disco[1]
        nova_categoria = input (f"Alterar categoria [{disco[3]}] para: ").strip() or disco[3]
        try:
            novo_ano = int(input(f"Alterar ano de publicação [{disco[2]}] para: ")) or disco[2]
        except ValueError:
            print("Alteração cancelada")
            return
        
        cursor.execute("""
        UPDATE disco
        SET nome = %s, artista = %s, ano = %s, categoria = %s
        WHERE id = %s
        """, (novo_nome, novo_artista, novo_ano, nova_categoria, id_produto))

        conexao.commit()
        print(f"Alterado com sucesso")

    except mysql.connector.Error as erro:
        conexao.rollback()
        print(f"Motivo tecnico: {erro}")
        print("Disco não alterado.")
        
    finally:
        if 'conexao' in locals() and conexao.is_connected():
            cursor.close()
            conexao.close()