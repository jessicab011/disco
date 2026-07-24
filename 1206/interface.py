def exibir_menu_e_estoque(caixa_atual, estoque_atual):
    """
    Função dedicada a imprimir o menu e estoque na tela

    """
    print(f"""
    ==================================================
                   DISCO 21 
       Caixa Acumulado Histórico: R$ {caixa_atual:.2f}
    ==================================================
    """)
    print("ACERVO DISPONIVEL: ")

    for disco in estoque_atual:
        print(f"[{disco[0]}] {disco[1]} ({disco[3]}) | Artista: {disco[2]} | R$ {disco[4]:.2f} | Estoque: {disco[5]}")

    print("--------------------------------------------------")
    print("'1' = Carrinho de compras")
    print("'2' = Cadastrar Novo Disco")
    print("'3' = Sair do Sistema")
    print("'4' = Alterar Preço")
    print("'5' = Repor Estoque")
    print("'6' = Pesquisar por Nome/Artista")
    print("'7' = PROMOÇÕES")
    print("'8' = Nota Fiscal (Vendas da Sessão)")
    print("'9' = PAINEL DE ESTATÍSTICAS E BALANÇO")
    print("'10' = Ordenar catalogo")
    print("'11' = Relatorio Expressos")
    print("'12' = Desativar disco")
    print("'13' = Editar Informações do Disco")
    print("'14' = Exportar relatório")
    print("'15' = Repor estoque em lote")
    print("==================================================\n")

    




