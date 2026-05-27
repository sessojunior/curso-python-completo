# SQLite

# O SQLite é um sistema de gerenciamento de banco de dados relacional leve e autônomo. 
# Ele é amplamente utilizado em aplicativos móveis, navegadores da web e outros 
# ambientes onde a simplicidade e a portabilidade são importantes. 

# O SQLite é conhecido por sua facilidade de uso, desempenho eficiente e capacidade de ser
# incorporado diretamente em aplicativos sem a necessidade de um servidor de 
# banco de dados separado.

import sqlite3

# Criar conexão com o banco de dados
def criar_conexao(db):
    try:
        conn = sqlite3.connect(db)
        print("Conexão com o banco de dados estabelecida com sucesso.")
        return conn
    except sqlite3.Error as e:
        print(f"Erro ao conectar ao banco de dados: {e}")
        return None

# Criar tabela de usuários
def criar_tabela_usuarios(conn):
    try:
        cursor = conn.cursor()
        cursor.execute('''
        CREATE TABLE IF NOT EXISTS usuarios (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            email TEXT NOT NULL UNIQUE
        )''')
        print("Tabela 'usuarios' criada com sucesso.")
    except sqlite3.Error as e:
        print(f"Erro ao criar tabela: {e}")

# Inserir um novo usuário
def inserir_usuario(conn, nome, email):
    try:
        cursor = conn.cursor()
        cursor.execute('''
        INSERT INTO usuarios (nome, email) VALUES (?, ?)
        ''', (nome, email))
        conn.commit()
        print(f"Id do usuário inserido: {cursor.lastrowid}")
        print("Usuário inserido com sucesso.")
    except sqlite3.Error as e:
        print(f"Erro ao inserir usuário: {e}")

# Consultar todos os usuários
def consultar_usuarios(conn):
    try:
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM usuarios')
        usuarios = cursor.fetchall()
        return usuarios
    except sqlite3.Error as e:
        print(f"Erro ao consultar usuários: {e}")
        return []

# Consultar um usuário por ID
def consultar_usuario_por_id(conn, usuario_id):
    try:
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM usuarios WHERE id = ?', (usuario_id,))
        usuario = cursor.fetchone()
        return usuario
    except sqlite3.Error as e:
        print(f"Erro ao consultar usuário por ID: {e}")
        return None

# Atualizar um usuário
def atualizar_usuario(conn, usuario_id, nome, email):
    try:
        cursor = conn.cursor()
        cursor.execute('''
        UPDATE usuarios SET nome = ?, email = ? WHERE id = ?
        ''', (nome, email, usuario_id))
        conn.commit()
        print("Usuário atualizado com sucesso.")
    except sqlite3.Error as e:
        print(f"Erro ao atualizar usuário: {e}")
        
# Excluir um usuário
def excluir_usuario(conn, usuario_id):
    try:
        cursor = conn.cursor()
        cursor.execute('''
        DELETE FROM usuarios WHERE id = ?
        ''', (usuario_id,))
        conn.commit()
        print("Usuário excluído com sucesso.")
    except sqlite3.Error as e:
        print(f"Erro ao excluir usuário: {e}")

# Exemplo de uso das funções
if __name__ == "__main__":
    db = './database/exemplo.db'
    conn = criar_conexao(db)
    if conn:
        print("Criando tabela de usuários...")
        criar_tabela_usuarios(conn)
        print("Inserindo usuário...")
        inserir_usuario(conn, "Marcelo Pedro", "m22celo@email.com")
        print("Consultando usuários após inserção...")
        usuarios = consultar_usuarios(conn)
        for usuario in usuarios:
            print(usuario)
        print("Atualizando usuário...")
        atualizar_usuario(conn, 1, "Marcelo A.", "marcelo.a@email.com")
        print("Consultando usuários após atualização...")
        usuarios = consultar_usuarios(conn)
        for usuario in usuarios:
            print(usuario)
        print("Consultando usuário por ID...")
        usuario = consultar_usuario_por_id(conn, 1)
        print(usuario)
        print("Excluindo usuário...")
        excluir_usuario(conn, 1)
        print("Consultando usuários após exclusão...")
        usuarios = consultar_usuarios(conn)
        for usuario in usuarios:
            print(usuario)
        print("Fechando conexão com o banco de dados.")
        conn.close()
