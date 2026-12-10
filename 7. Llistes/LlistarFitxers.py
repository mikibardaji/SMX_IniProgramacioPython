from pathlib import Path

# La ruta debe ser absoluta y con \\ entre carpeta y carpeta
def listar_ficheros(ruta_carpeta):
    ruta = Path(ruta_carpeta)
    # Filtra para quedarse solo con los elementos que son archivos (is_file)
    ficheros = [elemento.name for elemento in ruta.iterdir() if elemento.is_file()]
    return ficheros

