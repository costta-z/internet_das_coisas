import os
import customtkinter as ctk

os.system("cls")

ctk.set_appearance_mode('dark')

def calcular():

    n1 = int(nota1.get())
    n2 = int(nota2.get())
    n3 = int(nota3.get())

    formula = (n1+n2+n3)/3

    if formula < 5:
        resultado.configure(text=f'A média é de: {formula:.1f}\n\nRECUPERAÇÃO')
    else:
        resultado.configure(text=f'A média é de: {formula:.1f}\n\nAPROVADO')

janela = ctk.CTk()
janela.geometry('600x450')
janela.title('Sistema Escolar 2026')
janela.resizable(False, False)

try:
    janela.iconbitmap('3986707-building-education-school-school-icon_112987.ico')
except Exception:
    pass

titulo = ctk.CTkLabel(
    janela,
    text='Sistema Escolar',
    text_color="#c5c20c",
    font=('arial',30,'bold')
)
titulo.pack(pady=(30,20))

nota1 = ctk.CTkEntry(
    janela,
    width=330,
    height=38,
    border_color="#c5c20c",
    placeholder_text='Digite a nota da 1ª Unidade: '
)

nota1.pack(pady=10)

nota2 = ctk.CTkEntry(
    janela,
    width=330,
    height=38,
    border_color="#c5c20c",
    placeholder_text='Digite a nota da 2ª Unidade: '
)

nota2.pack(pady=10)

nota3 = ctk.CTkEntry(
    janela,
    width=330,
    height=38,
    border_color="#c5c20c",
    placeholder_text='Digite a nota da 3ª Unidade: '
)

nota3.pack(pady=10)

botao = ctk.CTkButton(
    janela,
    width=180,
    height=38,
    text='Resultado',
    fg_color="#c5c20c",
    hover_color="#c5c20c",
    border_color="#c5c20c",
    border_width=2,
    text_color="#000000",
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