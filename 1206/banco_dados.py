import mysql.connector


def inicializar_banco():
    """
    Prepara terreno, cria um arquivo e desenha as tabelas

    """
    try:
        conexao = mysql.connector.connect(host="localhost", user = "root", password="soul_code", database="disco")
        cursor = conexao.cursor()
        #cursor é o nome padrão da industria, mas pdoe ser oto
        
        cursor = conexao.cursor()

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS disco (
                id INT PRIMARY KEY AUTO_INCREMENT,
                nome VARCHAR(255) NOT NULL,
                artista VARCHAR(255) NOT NULL,
                ano INT NOT NULL,
                preco DECIMAL(10, 2) NOT NULL,
                quantidade INT NOT NULL,
                ativo INT DEFAULT 1,
                categoria VARCHAR(50) DEFAULT 'Geral'                                               
            )
        """)
    
        cursor.execute("""
                       
            CREATE TABLE IF NOT EXISTS vendas (
                id INT PRIMARY KEY AUTO_INCREMENT,
                horario DATETIME NOT NULL,
                id_disco INT NOT NULL,
                quantidade INT NOT NULL,
                valor_total DECIMAL (10, 2) NOT NULL,
                FOREIGN KEY (id_disco) REFERENCES disco (id)            
            )
        """)

        cursor.execute("SELECT COUNT(*) FROM disco")
        
        if cursor.fetchone()[0] == 0:
            discos_iniciais = [
                ("Coisas da Geração", "Lagum", 2019, 80.00, 10),
                ("O Tempo é Agora", "Anavitória", 2018, 90.00, 20),
            ]

            cursor.executemany("""
                INSERT INTO disco (nome, artista, ano, preco, quantidade)
                VALUES (%s, %s, %s, %s, %s)
            """, discos_iniciais)
        

        conexao.commit()
    except mysql.connector.Error as erro:
        print(f"Erro fatal de conexão com o banco: {erro}")
    finally:
        if 'conexao' in locals() and conexao.is_connected():
            cursor.close()
            conexao.close()








