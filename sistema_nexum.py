import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import pandas as pd

# Criar janela principal
janela = tk.Tk()
janela.title("Sistema de Cadastro de Alunos")
janela.geometry("700x500")

# DataFrame para armazenar dados
dados = pd.DataFrame(columns=["Nome", "Idade", "Curso", "Nota 1", "Nota 2", "Nota 3", "Média Final"])

# Função para cadastrar aluno
def cadastrar():
    nome = entrada_nome.get()
    idade = entrada_idade.get()
    curso = entrada_curso.get()
    nota1 = entrada_nota1.get()
    nota2 = entrada_nota2.get()
    nota3 = entrada_nota3.get()

    # Verifica se todos os campos foram preenchidos
    if not nome or not idade or not curso or not nota1 or not nota2 or not nota3:
        messagebox.showwarning("Atenção", "Preencha todos os campos!")
        return

    try:
        nota1 = float(nota1)
        nota2 = float(nota2)
        nota3 = float(nota3)
        media = round((nota1 + nota2 + nota3) / 3, 2)
    except ValueError:
        messagebox.showerror("Erro", "As notas devem ser números!")
        return

    global dados
    novo = pd.DataFrame([[nome, idade, curso, nota1, nota2, nota3, media]],
                        columns=["Nome", "Idade", "Curso", "Nota 1", "Nota 2", "Nota 3", "Média Final"])
    dados = pd.concat([dados, novo], ignore_index=True)
    atualizar_tabela()
    limpar_campos()

# Atualizar tabela na interface
def atualizar_tabela():
    for item in tabela.get_children():
        tabela.delete(item)
    for _, linha in dados.iterrows():
        tabela.insert("", tk.END, values=list(linha))

# Limpar campos
def limpar_campos():
    entrada_nome.delete(0, tk.END)
    entrada_idade.delete(0, tk.END)
    entrada_curso.delete(0, tk.END)
    entrada_nota1.delete(0, tk.END)
    entrada_nota2.delete(0, tk.END)
    entrada_nota3.delete(0, tk.END)

# Salvar dados em CSV
def salvar_csv():
    if dados.empty:
        messagebox.showwarning("Atenção", "Não há dados para salvar!")
        return
    caminho = filedialog.asksaveasfilename(defaultextension=".csv",
                                           filetypes=[("CSV Files", "*.csv")])
    if caminho:
        dados.to_csv(caminho, index=False)
        messagebox.showinfo("Sucesso", "Dados salvos com sucesso!")

# Carregar CSV existente
def carregar_csv():
    global dados
    caminho = filedialog.askopenfilename(filetypes=[("CSV Files", "*.csv")])
    if caminho:
        dados = pd.read_csv(caminho)
        atualizar_tabela()

# Filtrar por média e exportar
def filtrar_exportar():
    if dados.empty:
        messagebox.showwarning("Atenção", "Não há dados para filtrar!")
        return
    try:
        media = float(entrada_media.get())
    except ValueError:
        messagebox.showwarning("Erro", "Digite um valor numérico para a média.")
        return
    filtrados = dados[dados["Média Final"] >= media]
    if filtrados.empty:
        messagebox.showinfo("Aviso", "Nenhum aluno com média acima do valor informado.")
        return
    caminho = filedialog.asksaveasfilename(defaultextension=".csv",
                                           filetypes=[("CSV Files", "*.csv")])
    if caminho:
        filtrados.to_csv(caminho, index=False)
        messagebox.showinfo("Sucesso", "Relatório exportado com sucesso!")

# Interface
frame_form = tk.Frame(janela)
frame_form.pack(pady=10)

tk.Label(frame_form, text="Nome:").grid(row=0, column=0)
entrada_nome = tk.Entry(frame_form)
entrada_nome.grid(row=0, column=1)

tk.Label(frame_form, text="Idade:").grid(row=1, column=0)
entrada_idade = tk.Entry(frame_form)
entrada_idade.grid(row=1, column=1)

tk.Label(frame_form, text="Curso:").grid(row=2, column=0)
entrada_curso = tk.Entry(frame_form)
entrada_curso.grid(row=2, column=1)

tk.Label(frame_form, text="Nota 1:").grid(row=3, column=0)
entrada_nota1 = tk.Entry(frame_form)
entrada_nota1.grid(row=3, column=1)

tk.Label(frame_form, text="Nota 2:").grid(row=4, column=0)
entrada_nota2 = tk.Entry(frame_form)
entrada_nota2.grid(row=4, column=1)

tk.Label(frame_form, text="Nota 3:").grid(row=5, column=0)
entrada_nota3 = tk.Entry(frame_form)
entrada_nota3.grid(row=5, column=1)

tk.Button(frame_form, text="Cadastrar", command=cadastrar).grid(row=6, column=0, columnspan=2, pady=5)

frame_botoes = tk.Frame(janela)
frame_botoes.pack()

tk.Button(frame_botoes, text="Salvar CSV", command=salvar_csv).grid(row=0, column=0, padx=5)
tk.Button(frame_botoes, text="Carregar CSV", command=carregar_csv).grid(row=0, column=1, padx=5)

tk.Label(frame_botoes, text="Filtrar média:").grid(row=1, column=0)
entrada_media = tk.Entry(frame_botoes, width=10)
entrada_media.grid(row=1, column=1)
tk.Button(frame_botoes, text="Exportar Relatório", command=filtrar_exportar).grid(row=1, column=2, padx=5)

# Tabela
colunas = ["Nome", "Idade", "Curso", "Nota 1", "Nota 2", "Nota 3", "Média Final"]
tabela = ttk.Treeview(janela, columns=colunas, show="headings")

for col in colunas:
    tabela.heading(col, text=col)

tabela.pack(expand=True, fill="both", pady=10)

# Iniciar o programa
janela.mainloop()
