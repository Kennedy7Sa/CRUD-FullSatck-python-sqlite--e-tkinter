import sqlite3


def conexao():
    banco = sqlite3.connect('bd_tarefas.db')
    cursor = banco.cursor()
    return banco,cursor



class tarefas():
    def __init__(self,dicionario):
        self.id = dicionario.get('id')
        self.nome = dicionario.get('nome')
        self.status = dicionario.get('status')

    
    def salvarEditarTarefa(self):  
        try:
            banco,cursor = conexao()      
            
            if self.id:
                cursor.execute('UPDATE TAREFAS SET nome=?, status = ? where id = ?',(self.nome,self.status,self.id))
                print(f'A tarefa de id {self.id} foi atualizada com sucesso')
                banco.commit()
            else:
                cursor.execute('INSERT INTO TAREFAS (nome,status) VALUES ( ?,?)',(self.nome,self.status))
                print(f'Tarefa {self.nome} foi salva com sucesso!')
                banco.commit()
        except sqlite3.Error as erro:
            print(f'Ocorreu um erro : {erro}')
        
        banco.close()
    
    def listarTarefas():
        _,cursor = conexao()  
        listaTarefas = cursor.execute('select * from tarefas').fetchall()

        for t in listaTarefas:
            print(f'***\nID:{t[0]}\nNOME TAREFA: {t[1]}\nSTATUS DA TAREFA: {t[2]}\n***')    


    def excluirTarefa(self):
        try:
            banco,cursor = conexao()
            if self.id:
                cursor.execute('DELETE FROM TAREFAS WHERE id=?',(self.id,))                  
                banco.commit() 

                if cursor.rowcount > 0 :          
                    print(f'Tarefa de id {self.id} foi deletada com sucesso')
                else:
                    print('Tarefa não localizada!')         

        except sqlite3.Error as erro:
            print(f'Ocorreu um erro {erro}')

        banco.close()

       
# tarefa1 = tarefas({'id':3})

# tarefa1.excluirTarefa()


# #tarefas.listarTarefas()

# # banco,cursor = conexao()


# # # cursor.execute('CREATE TABLE TAREFAS (id INTEGER PRIMARY KEY AUTOINCREMENT,nome text , status text)')
# # # print('tabela criada com sucesso')
# # # banco.commit()