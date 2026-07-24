import mysql.connector
import datetime

def aplicar_promocao():
    print("\n--- PROMOÇÕES ---")
    print("'1' = Desconto em 1 disco específico")
    print("'2' = Desconto em TODO o acervo")
    
    try:
        tipo_promo = int(input("Digite o tipo de promoção: "))
    except ValueError:
        print("ERRO: O tipo de promoção deve ser um número.")
        return
    

    try:
        conexao = mysql.connector.connect(host="localhost", user = "root", password="soul_code", database="disco")
        cursor = conexao.cursor()
    
        if tipo_promo == 1:
            try:
                porcentagem = float(input("Qual a porcentagem(%) do desconto: "))
                id_produto = int(input("Digite o [ID] do disco: "))
            except ValueError:
                print("ERRO: Porcentagem e ID devem ser números válidos.")
                return

            fator_desconto = (100 - porcentagem) / 100

            cursor.execute("UPDATE disco SET preco = ROUND(preco * %s, 2) WHERE id = %s", (fator_desconto, id_produto))
            conexao.commit() 
            print("Desconto aplicado com sucesso!!!! :)")



        elif tipo_promo == 2:
            try:
                porcentagem = float(input("Digite a pocentagem(%) que deseja aplicar no acervo: "))
            except ValueError:
                print("ERRO: procentagem(%) invalida")
                return

            fator_desconto = (100 - porcentagem) / 100

            
            cursor.execute("UPDATE disco SET preco = ROUND(preco * %s, 2)", (fator_desconto,))
            conexao.commit()
            print("Desconto aplicado com sucesso!!!! :)")

        else:
            print("Comando invalido")

    except mysql.connector.Error as erro:
        conexao.rollback()
        print(f"Motivo tecnico: {erro}")
        print("Promoção não aplicada.")
    
    finally:
        if 'conexao' in locals() and conexao.is_connected():
            cursor.close()
            conexao.close()





def exibir_nota_fiscal():
    print("\n=====NOTA FISCAL===============")

    try:

        conexao = mysql.connector.connect(host="localhost", user = "root", password="soul_code", database="disco")
        cursor = conexao.cursor()

        cursor.execute("""
            SELECT vendas.id, vendas.horario, disco.nome, vendas.quantidade, vendas.valor_total
            FROM vendas
            INNER JOIN disco ON vendas.id_disco = disco.id
            """)
        
        historico = cursor.fetchall()

        if len(historico) == 0:
            print("Não foi realizado nenhuma venda ainda")
        else:
            for venda in historico:
                print(f"[{venda[0]}] Data/Hora: {venda[1]} | {venda[2]} x{venda[3]} | Total venda R$ {venda[4]:.2f}")
    
    except mysql.connector.Error as erro:
        conexao.rollback()
        print(f"Motivo tecnico: {erro}")    
    finally:
        if 'conexao' in locals() and conexao.is_connected():
            cursor.close()
            conexao.close()




def exibir_painel_bi():
    print("\n===================PAINEL DE BUSINESS INTELLIGENCE===============")
    
    try:
        conexao = mysql.connector.connect(host="localhost", user = "root", password="soul_code", database="disco")
        cursor = conexao.cursor()
        cursor.execute("SELECT COUNT(*) FROM vendas")

        if cursor.fetchone()[0] == 0:
            print("Sem dados de vendas, nenhuma venda realizada ainda.")
            return
        
        cursor.execute("SELECT SUM(valor_total) FROM vendas")
        faturamento = cursor.fetchone()[0]
        print(f"Historico de faturamente Bruto: R$ {faturamento:.2f}")

        cursor.execute("SELECT AVG(valor_total) FROM vendas")
        ticket_medio = cursor.fetchone()[0]
        print(f"====Ticket Médio por venda: R$ {ticket_medio:.2f}==========")

        cursor.execute("""
            SELECT disco.nome, SUM(vendas.quantidade)
            FROM vendas
            INNER JOIN discos ON vendas.id_disco = disco.id
            GROUP BY disco.nome
            ORDER BY SUM(vendas.quantidade) DESC
            LIMIT 1
        """)
        produto_campeao, maior_qtd = cursor.fetchone()
        print(f" -> DISCO MAIS VENDIDO: {produto_campeao} ({maior_qtd}) exemplares vendidos")

    except mysql.connector.Error as erro:
        conexao.rollback()
        print(f"Motivo tecnico: {erro}")
    
    finally:
        if 'conexao' in locals() and conexao.is_connected():
            cursor.close()
            conexao.close()

def exportar_txt():
    print("Gerando relatorio de fechamento")

    try:
        conexao = mysql.connector.connect(host="localhost", user = "root", password="soul_code", database="disco")
        cursor = conexao.cursor()

        cursor.execute("""
            SELECT vendas.horario, disco.nome, vendas.quantidade, vendas.valor_total 
            FROM vendas
            INNER JOIN disco ON vendas.id_disco = disco.id
            ORDER BY vendas.id ASC
        """)

        vendas = cursor.fetchall()

        if not vendas:
            print("Nenhuma venda registrada")
            return
        
        cursor.execute("SELECT SUM(valor_total) FROM vendas")
        faturamento_total = cursor.fetchone()[0]

        nome_arquivo = f"Fechamento_Caixa_{datetime.datetime.now().strftime('%y%m%d_%H%M%S')}.txt"

        with open(nome_arquivo, "w", encoding="utf-8") as arquivo:
            arquivo.write("=========")
            arquivo.write("Relatorio de vendas")
            arquivo.write("========")

            for venda in vendas:
                linha = f"DATA: {venda[0]} | disco: {venda[1]} | Qtd: {venda[2]} | subtotal: R$ {venda[3]:.2f}"
                arquivo.write(linha)

            arquivo.write(f"Faturamento total de hoje: R${faturamento_total:.2f}")

        print(f"Sucesso Arquivo '{nome_arquivo}' foi criado na sua pasta")
    
    except mysql.connector.Error as erro:
        conexao.rollback()
        print(f"Motivo tecnico: {erro}")
    
    finally:
        if 'conexao' in locals() and conexao.is_connected():
            cursor.close()
            conexao.close()