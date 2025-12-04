# interfaz.py
import tkinter as tk
from tkinter import ttk, messagebox, filedialog
from separador import separar_silabas

def seleccionar_archivo():
    archivo = filedialog.askopenfilename(
        title="Selecciona el archivo de entrada",
        filetypes=[("Archivos de texto", "*.txt"), ("Todos los archivos", "*.*")]
    )
    if archivo:
        entry_archivo.delete(0, tk.END)
        entry_archivo.insert(0, archivo)

def procesar_archivo():
    archivo_entrada = entry_archivo.get()
    
    if not archivo_entrada:
        messagebox.showerror("Error", "Por favor selecciona un archivo de entrada")
        return
    
    try:
        with open(archivo_entrada, "r", encoding="utf-8") as f:
            palabras = f.read().splitlines()
    except:
        messagebox.showerror("Error", f"No se pudo leer el archivo: {archivo_entrada}")
        return

    tabla.delete(*tabla.get_children())
    salida = []

    for palabra in palabras:
        palabra = palabra.strip()  # Eliminar espacios en blanco
        if not palabra:  # Saltar líneas vacías
            continue
            
        resultado = separar_silabas(palabra)
        
        # Si la palabra contiene números o caracteres especiales, mostrar mensaje
        if resultado is None:
            tabla.insert("", tk.END, values=(palabra, "Inválida (números/caracteres especiales)"))
            salida.append(f"{palabra} -> [INVALIDA]")
        else:
            tabla.insert("", tk.END, values=(palabra, resultado))
            salida.append(f"{palabra} -> {resultado}")

    # guardar tokens_salida.txt
    with open("tokens_salida.txt", "w", encoding="utf-8") as f:
        f.write("\n".join(salida))

    messagebox.showinfo("Éxito", "Procesamiento terminado. Archivo tokens_salida.txt generado.")


ventana = tk.Tk()
ventana.title("Separador Silábico - DFA")
ventana.geometry("650x450")

titulo = tk.Label(ventana, text="Separador Silábico basado en DFA", font=("Arial", 16))
titulo.pack(pady=10)

# Frame para selector de archivo
frame_archivo = tk.Frame(ventana)
frame_archivo.pack(pady=5)

label_archivo = tk.Label(frame_archivo, text="Archivo de entrada:", font=("Arial", 10))
label_archivo.pack(side=tk.LEFT, padx=5)

entry_archivo = tk.Entry(frame_archivo, width=40)
entry_archivo.pack(side=tk.LEFT, padx=5)
entry_archivo.insert(0, "palabras_entrada.txt")

btn_seleccionar = tk.Button(frame_archivo, text="Seleccionar", command=seleccionar_archivo)
btn_seleccionar.pack(side=tk.LEFT, padx=5)

frame = tk.Frame(ventana)
frame.pack()

tabla = ttk.Treeview(frame, columns=("palabra", "silabas"), show="headings", height=12)
tabla.heading("palabra", text="Palabra")
tabla.heading("silabas", text="Separación")

tabla.column("palabra", width=200)
tabla.column("silabas", width=350)

tabla.pack()

btn = tk.Button(ventana, text="Procesar archivo", command=procesar_archivo, font=("Arial", 12))
btn.pack(pady=10)

ventana.mainloop()
