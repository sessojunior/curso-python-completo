import sqlite3
import os

# Use a path relative to this module so the DB opens correctly
BASE_DIR = os.path.dirname(__file__)
DB_PATH = os.path.join(BASE_DIR, 'todo.db')

def conectar_db():
    os.makedirs(BASE_DIR, exist_ok=True)
    return sqlite3.connect(DB_PATH)
  
def criar_tabela():
    conn = conectar_db()
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS tarefas (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            titulo TEXT NOT NULL,
            descricao TEXT NOT NULL,
            prioridade TEXT NOT NULL,
            concluida BOOLEAN NOT NULL CHECK (concluida IN (0, 1)),
            data_criacao DATETIME NOT NULL,
            data_conclusao DATETIME
        )
    ''')
    conn.commit()
    conn.close()

def adicionar_tarefa(titulo, descricao, prioridade):
    conn = conectar_db()
    cursor = conn.cursor()
    cursor.execute('''
        INSERT INTO tarefas (titulo, descricao, prioridade, concluida, data_criacao)
        VALUES (?, ?, ?, 0, datetime('now'))
    ''', (titulo, descricao, prioridade))
    conn.commit()
    conn.close()

def concluir_tarefa(tarefa_id):
    conn = conectar_db()
    cursor = conn.cursor()
    cursor.execute('''
        UPDATE tarefas
        SET concluida = 1, data_conclusao = datetime('now')
        WHERE id = ?
    ''', (tarefa_id,))
    conn.commit()
    conn.close()

def excluir_tarefa(tarefa_id):
    conn = conectar_db()
    cursor = conn.cursor()
    cursor.execute('DELETE FROM tarefas WHERE id = ?', (tarefa_id,))
    conn.commit()
    conn.close()
    
def listar_tarefas(status = None):
    conn = conectar_db()
    cursor = conn.cursor()
    if status == 'concluidas':
        cursor.execute('SELECT * FROM tarefas WHERE concluida = 1')
    elif status == 'pendentes':
        cursor.execute('SELECT * FROM tarefas WHERE concluida = 0')
    else:
        cursor.execute('SELECT * FROM tarefas')
    tarefas = cursor.fetchall()
    conn.close()
    return tarefas

if __name__ == '__main__':
    criar_tabela()
