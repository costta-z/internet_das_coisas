import os
import customtkinter as ctk

os.system("cls")

ctk.set_appearance_mode('dark')

# FUNÇÕES --------------------------------

def calcular():
    d = int(distancia.get())
    c = float(consumo.get())
    p = float(preco.get())

    formula = (d/c)*p

    resultado.configure(text=f'O valor para a viagem é de R$ {formula:.2f}')

# JANELA ----------------------------------
janela = ctk.CTk()
janela.geometry('500x400')
janela.title('Calculadora de Viagem')

try:
    janela.iconbitmap('42568fuelpump_98960.ico')
except Exception:
    pass
#------------------------------------------

# CORPO DA JANELA --------------------------
titulo = ctk.CTkLabel(
    janela,
    text='APP VIAGEM',
    text_color='#d8ebd9',
    font=('arial', 30, 'bold')
)
titulo.pack(pady=(30, 20))

distancia = ctk.CTkEntry(
    janela,
    width=330,
    height=38,
    border_color='#a5c4b8',
    placeholder_text='Digite a distância da viagem em KM'
)
distancia.pack(pady=10)

consumo = ctk.CTkEntry(
    janela,
    width=330,
    height=38,
    border_color='#a5c4b8',
    placeholder_text='Digite o consumo do seu veículo'
)
consumo.pack(pady=10)

preco = ctk.CTkEntry(
    janela,
    width=330,
    height=38,
    border_color='#a5c4b8',
    placeholder_text='Digite o preço atual do combustível'
)
preco.pack(pady=10)

botao = ctk.CTkButton(
    janela,
    width=180,
    height=38,
    text='Calcular Gasto',
    fg_color='#fde2d8',
    hover_color='#fcd3c5',
    border_color='#ff3b30',
    border_width=2,
    text_color='#232323',
    font=('arial', 14, 'bold'),
    command=calcular,
)
botao.pack(pady=20)

resultado = ctk.CTkLabel(
    janela,
    text='',
    text_color='white',
    font=('arial', 20),
)

resultado.pack(pady=10)

janela.mainloop()

