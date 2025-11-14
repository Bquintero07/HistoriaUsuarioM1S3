import csv
from pathlib import Path

def save_csv(inventories, path, include_header=True):
    path = Path(path).resolve()
    try:
        with open(path, "w", newline="", encoding="utf-8") as file:
            headers = ["Name", "Price", "Quantity"]
            writer = csv.DictWriter(file, fieldnames=headers)
            if include_header:
                writer.writeheader()
            if len(inventories) == 0:
                print("El inventario está vacío. Se creará el CSV solo con encabezados.")
            else:
                writer.writerows(inventories)
        print(f"Inventario guardado en: {path}")
    except PermissionError:
        print("Error: No tienes permisos para escribir en esta ruta.")
    except ValueError as e:
        print(f"Ocurrió un error al guardar el CSV: {e}")

def upload_csv(path):
    inventories = []
    with open(path, "r", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for fila in reader:
            product = {"Name" : fila["Name"], "Price" : float(fila["Price"]), "Quantity" : int(fila["Quantity"])}
            inventories.append(product)
        print("Archivo cargado con exito.\n")
    return inventories