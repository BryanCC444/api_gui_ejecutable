import tkinter as tk
import requests
import threading

def obtener_datos():
    try:
        response = requests.get("https://api.coindesk.com/v1/bpi/currentprice.json")
        data = response.json()
        precio = data["bpi"]["USD"]["rate"]
        label_resultado.config(text=f"Bitcoin (USD): {precio}")
    except Exception as e:
        label_resultado.config(text="Error al obtener datos")

def ejecutar_api():
    hilo = threading.Thread(target=obtener_datos)
    hilo.start()

ventana = tk.Tk()
ventana.title("API Bitcoin")
ventana.geometry("300x200")

label_titulo = tk.Label(ventana, text="Consulta de API", font=("Arial", 14))
label_titulo.pack(pady=10)

boton = tk.Button(ventana, text="Obtener Precio", command=ejecutar_api)
boton.pack(pady=10)

label_resultado = tk.Label(ventana, text="Esperando datos...", font=("Arial", 12))
label_resultado.pack(pady=10)

ventana.mainloop()
