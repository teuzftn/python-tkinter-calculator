import tkinter as tk

janela = tk.Tk()

janela.title("Calculadora")

janela.geometry("400x300")

texto1 = tk.Entry(janela)
texto1.pack()

texto2 = tk.Entry(janela)
texto2.pack()

def calcular(operacao):
    try:
        textoerro.config(text="")
        num1 = float(texto1.get())
        num2 = float(texto2.get())

        if operacao == "+":
            resultado = num1 + num2

        elif operacao == "-":
            resultado = num1 - num2

        elif operacao == "*":
            resultado = num1 * num2

        elif operacao == "/":
            if num2 == 0:
                texto.config(text="")
                textoerro.config(text="Não é possível dividir por zero!")
                return

            resultado = num1 / num2

        texto.config(text=f"Resultado: {resultado}")

    except ValueError:
        texto.config(text="")
        textoerro.config(text="Isso que você digitou não é um número!")

tk.Button(janela,text="Somar",command=lambda: calcular("+")).pack()
tk.Button(janela,text="Subtrair",command=lambda: calcular("-")).pack()
tk.Button(janela,text="Multiplicar",command=lambda: calcular("*")).pack()
tk.Button(janela,text="Divisão",command=lambda: calcular("/")).pack()
textoerro = tk.Label(janela,text="")
textoerro.pack()
texto = tk.Label(janela,text="")
texto.pack()
janela.mainloop()