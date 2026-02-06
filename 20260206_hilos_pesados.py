import threading
import time

def descargar_archivo(archivo,tiempo=0):
    print(f"Iniciando descarga de {archivo}")
    total = 0
    for _ in range(10**8):
        total += 1
    print(f"Descarga de {archivo} finalizada en {tiempo} segundos")

hilo1 = threading.Thread(target=descargar_archivo, args=("Archivo 1.zip", 9))
hilo2 = threading.Thread(target=descargar_archivo, args=("Archivo 2.zip", 3))
hilo3 = threading.Thread(target=descargar_archivo, args=("Libro de inglés.zip", 6))
hilo4 = threading.Thread(target=descargar_archivo, args=("Libro de inglés de Rodrigo.epub", 20))
hilo5 = threading.Thread(target=descargar_archivo, args=("ESDLA Blancanieves.avi", 5))

hilo1.start()
hilo2.start()
hilo3.start()
hilo4.start()
hilo5.start()

hilo1.join()
hilo2.join()
hilo3.join()
hilo4.join()
hilo5.join()

print("Todo descargado")