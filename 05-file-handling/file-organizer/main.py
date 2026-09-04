from pathlib import Path
import shutil

categoria = {
    ".jpg": "Imagen",
    ".png": "Imagen",
    ".pdf": "Documento",
    ".txt": "Texto",
    ".mp3": "Audio",
    ".mp4": "Video",
    ".xlsx": "Excel",
    ".csv": "Excel",
    ".docx": "Documento",
    ".gif": "Imagen",
    ".wav": "Audio",
    ".avi": "Video",
    ".mkv": "Video",
    ".zip": "Comprimido",
    ".rar": "Comprimido",
}

carpeta_actual = Path(__file__).parent
ruta = carpeta_actual / "archivos_pruebas"


def organizar_archivos(ruta):
    for archivo in ruta.iterdir():
        if archivo.is_file():
            nombre_categoria = obtener_categoria(archivo)
            if nombre_categoria is None:
                nombre_categoria = "Otros"
                print(archivo.name, "->", "Otros")
            carpeta_destino = ruta / nombre_categoria
            mover_archivo(archivo, carpeta_destino)


def obtener_categoria(archivo):
    extension = archivo.suffix.lower()
    if extension in categoria:
        return categoria[extension]
    else:
        return None


def mover_archivo(archivo, carpeta_destino):
    try:
        carpeta_destino.mkdir(exist_ok=True)
        nombre_disponible = obtener_nombre_disponible(archivo, carpeta_destino)
        ruta_destino = carpeta_destino / nombre_disponible
        shutil.move(archivo, ruta_destino)

    except OSError as e:
        print(f"Error al mover el archivo {archivo.name}: {e}")


def obtener_nombre_disponible(archivo, carpeta_destino):
    nombre_archivo = archivo.stem
    extension = archivo.suffix
    contador = 1

    while (carpeta_destino / f"{nombre_archivo}{extension}").exists():
        nombre_archivo = f"{archivo.stem}_{contador}"
        contador += 1

    return f"{nombre_archivo}{extension}"


ruta_usuario = input("¿Qué carpeta quieres organizar?: ")
ruta = Path(ruta_usuario)

if not ruta.exists() or not ruta.is_dir():
    print("La ruta proporcionada no es válida.")
else:
    confirmacion = input("¿Estás seguro de que quieres organizar esta carpeta? (s/n): ")

    confirmacion = confirmacion.lower().strip()
    if confirmacion in ["si", "s", "sí"]:
        organizar_archivos(ruta)
        print("La carpeta original ha sido organizada.")

    else:
        print("No se ha organizado la carpeta original.")
