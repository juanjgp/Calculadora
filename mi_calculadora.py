from tkinter import *

# Crear una instancia de Tk, que es la ventana principal
ventana = Tk()
ventana.title('Mi calculadora')

ruta_icono = r"C:\Users\j_jos\Desktop\Python aplicado\Proyecto 1 - Calculadora\calculadora.ico"
ventana.iconbitmap(ruta_icono)

# Variable para saber si en pantalla hay ya un resultado
resultado_mostrado = False

# Pantalla
texto_pantalla = StringVar()
pantalla = Entry(ventana,
                 textvariable=texto_pantalla,
                 font=('Helvetica', 32, 'bold'),
                 bd=10,
                 insertwidth=4,
                 width=14,
                 borderwidth=2,
                 justify='right',
                 relief='sunken',
                 bg='#e8f0fe',
                 fg='#333333')
pantalla.grid(row=0,
              column=0,
              columnspan=4,
              sticky='ew',
              padx=10,
              pady=10)

# Función pulsar botón
def boton_pulsado(valor):
    global resultado_mostrado

    # Si se pulsa C → limpiar pantalla
    if valor == "C":
        texto_pantalla.set("")
        resultado_mostrado = False
        return

    # Si se pulsa = → evaluar la expresión
    if valor == "=":
        expresion = texto_pantalla.get()
        expresion = expresion.replace(",", ".")

        try:
            resultado = eval(expresion)
            if isinstance(resultado, float) and resultado.is_integer():
                resultado = int(resultado)
            texto_pantalla.set(str(resultado))
        except Exception:
            texto_pantalla.set("Error")

        resultado_mostrado = True
        return

    # --- Comportamiento después de mostrar un resultado ---
    if resultado_mostrado:
        # Si se pulsa un número o coma → empezar nueva operación (borrar pantalla)
        if valor.isdigit() or valor == ",":
            texto_pantalla.set("")
        # Si se pulsa un operador → seguir operando con el resultado
        else:
            pass
        resultado_mostrado = False
    # -----------------------------------------------------

    estado_visor = texto_pantalla.get()
    texto_pantalla.set(estado_visor + str(valor))


# Configurar las 6 filas
for i in range(6):
    ventana.grid_rowconfigure(i, weight=1)

# Configurar las 4 columnas
for j in range(4):
    ventana.grid_columnconfigure(j, weight=1)

# Botones
tupla_botones = [
    ("7", 1, 0, "lightblue", "black", "7"),
    ("8", 1, 1, "lightblue", "black", "8"),
    ("9", 1, 2, "lightblue", "black", "9"),
    ("/", 1, 3, "purple", "white", "/"),
    ("4", 2, 0, "lightblue", "black", "4"),
    ("5", 2, 1, "lightblue", "black", "5"),
    ("6", 2, 2, "lightblue", "black", "6"),
    ("*", 2, 3, "purple", "white", "*"),
    ("1", 3, 0, "lightblue", "black", "1"),
    ("2", 3, 1, "lightblue", "black", "2"),
    ("3", 3, 2, "lightblue", "black", "3"),
    ("-", 3, 3, "purple", "white", "-"),
    ("0", 4, 0, "lightblue", "black", "0"),
    (",", 4, 1, "blue", "white", ","),
    ("C", 4, 2, "blue", "white", "C"),
    ("+", 4, 3, "purple", "white", "+"),
]

# Crear botones numéricos y de operación
for boton in tupla_botones:
    b = Button(ventana,
               text=boton[0],
               bg=boton[3],
               fg=boton[4],
               padx=20,
               pady=20,
               font=('Helvetica', 20),
               command=lambda valor=boton[5]: boton_pulsado(valor))
    b.grid(row=boton[1],
           column=boton[2],
           sticky="nsew")

# Botón igual
boton_igual = Button(ventana,
                     text='=',
                     bg="lightgreen",
                     fg="black",
                     font=('Helvetica', 40),
                     command=lambda: boton_pulsado("="))
boton_igual.grid(row=5,
                 column=0,
                 columnspan=4,
                 sticky="nsew")

ventana.mainloop()
