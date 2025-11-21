import csv
from pathlib import Path

def save_csv(inventories, path, include_header=True):
    path = Path(path).resolve()
    try:
        with open(path, "w", newline="") as file:
            headers = ["Name", "Price", "Quantity"]
            writer = csv.DictWriter(file, fieldnames=headers)
            if include_header:
                writer.writeheader()
            if len(inventories) == 0:
                print("El inventario está vacío. Se creará el CSV solo con encabezados.")
            else:
                writer.writerows(inventories)
        print(f"\nInventario guardado en: {path}\n")
    except PermissionError:
        print("Error: No tienes permisos para escribir en esta ruta.")
    except ValueError as e:
        print(f"Ocurrió un error al guardar el CSV: {e}")

def upload_csv(path, inventories = None):
    try:
        overwrite = input("Desea sobrescribir el inventario actual (S/N): ").lower()
        if overwrite == "s":
            print(f"\nEl inventario se va sobrescribir con la informacion del archivo {path}\n")
            error_row = 0
            with open(path, "r") as file:
                reader = csv.DictReader(file)
                for row in reader:
                    try:
                        name = row["Name"]
                        if name == "":
                            raise ValueError
                        product = {"Name" : name.capitalize(), "Price" : float(row["Price"]), "Quantity" : int(row["Quantity"])}
                    except(ValueError, TypeError):
                        error_row += 1
                        continue
                    inventories.append(product)
                print(f"{len(inventories)} productos cargados con exito.\n")
                print(f"Se en contraron {error_row} filas invalidas en el archivo\n")
            return inventories
            
        elif overwrite == "n":
            print(f"\nSe actaulizara el inventario, con la informacion que viene del archivo {path}\n")
            error_row = 0
            with open(path, "r") as file1:
                reader = csv.DictReader(file1)
                for row in reader:
                    found = False
                    try:
                        name = row["Name"]
                        if name == "":
                            raise ValueError
                        new_product = {"Name" : name.capitalize(), "Price" : float(row["Price"]), "Quantity" : int(row["Quantity"])}
                    except(ValueError, TypeError):
                        error_row += 1
                        continue
                    for product in inventories:
                        if new_product["Name"].lower() == product["Name"].lower():
                            product["Price"] = new_product["Price"]
                            product["Quantity"] += new_product["Quantity"]
                            found = True
                            break
                    if not found:
                        inventories.append(new_product)
                print("Se ha actualizado el precio y se ha sumado cantidad de los productos existentes.")
                print(f"Se han agregado los nuevos productos al inventario, con la informacion de {path}.")
                print(f"Se en contraron {error_row} filas invalidas en el archivo\n")
            return inventories
        else:
            print("\nIngrese una opcion valida (S/N), para poder continuar.\n")
    except FileNotFoundError:
        print("\nEl archivo no puedo ser encontrado en la ruta especificada.\n")
    except UnicodeDecodeError as e:
        print(f"\n{e}: Error de codificacion.\n")
    except ValueError as e:
        print(f"Ocurrio un error al cargar el archivo: {e}\n")