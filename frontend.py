import backEnd as bk
import tkinter as tk 
from tkinter import messagebox

#função pra mandar os dados para o back 
def salvarDados():
    nome = str(nome_entry.get())
    status = str(status_entry.get())
    tarefa = bk.tarefas({'nome':nome,'status':status})
    tarefa.salvarEditarTarefa()
    messagebox.showinfo('Sucesso',f'Tarefa com {nome} salva com sucesso!')



# criando a janela de salvar (widgets)
janelaSalvar = tk.Tk()
janelaSalvar.title('To do List FullStack')

#criando os campos de label e text_box 
#label nome
label_nome = tk.Label(janelaSalvar,text='Nome da terefa')
label_nome.grid(row=0, column=0, padx=10, pady=5, sticky="e")

#textBox nome
nome_entry = tk.Entry(janelaSalvar)
nome_entry.grid(row=0, column=1, padx=10, pady=5)

#label status
label_status = tk.Label(janelaSalvar,text='Nome da terefa')
label_status.grid(row=1, column=0, padx=10, pady=5, sticky="e")

#textBox status
status_entry = tk.Entry(janelaSalvar)
status_entry.grid(row=1, column=1, padx=10, pady=5)

#botão pra chamar a função 
botao_salvar = tk.Button(janelaSalvar,text="Salvar tarefa",command=salvarDados)
botao_salvar.grid(row=2,columnspan=2,padx=10,pady=5)



# Rodando o loop principal
janelaSalvar.mainloop()


