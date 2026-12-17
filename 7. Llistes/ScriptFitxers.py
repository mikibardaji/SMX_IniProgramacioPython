import os
from pathlib import Path
import platform


def obtenir_info_fitxers(ruta_entrada):
    noms = []
    dates_creacio = []
    tamanys = []

    # Path() neteja cometes accidentals i adapta les barres (/ o \) al sistema actual
    ruta = Path(ruta_entrada.strip().strip('"').strip("'"))

    if not ruta.is_dir():
        print(f"Error: La ruta '{ruta}' no existeix o no és un directori.")
        return noms, dates_creacio, tamanys

    for element in ruta.iterdir():
        if element.is_file():
            # 1. Nom del fitxer
            noms.append(element.name)

            # 2. Data (creació a Windows / canvi de metadades a Linux)
            stats = element.stat()
            timestamp = (
                stats.st_birthtime
                if hasattr(stats, "st_birthtime")
                else stats.st_ctime
            )
            data_llegible = datetime.fromtimestamp(timestamp).strftime(
                "%Y-%m-%d %H:%M:%S"
            )
            dates_creacio.append(data_llegible)

            # 3. Tamany en bytes
            tamanys.append(stats.st_size)

    return noms, dates_creacio, tamanys


# --- Programa principal ---
sistema = platform.system()

if sistema == "Windows":
    exemple = r"C:\Usuaris\ElTeuNom\Documents"
else:  # Linux o macOS
    exemple = "/home/el_teu_usuari/documents"

print(f"Sistema detectat: {sistema}")
ruta_usuari = input(f"Introdueix la ruta del directori (ex. {exemple}): ")

llista_noms, llista_dates, llista_tamanys = obtenir_info_fitxers(ruta_usuari)

print("\nNoms:", llista_noms)
print("Dates:", llista_dates)
print("Tamanys (bytes):", llista_tamanys)