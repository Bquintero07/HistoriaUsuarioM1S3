inventories = []

def float_validation(quantity = 0):
    while True:
        try:
            quantity = float(input("Ingrese el precio del producto: "))
            if quantity > 0:
                return quantity
            else:
                print("No se pueden usar 0 o valores negativos.\n")
        except ValueError:
            print("Ingrese un valor numerico flotante.\n")

def int_validation(price = 0):
    while True:
        try:
            price = int(input("Ingrese la cantidad del producto: "))
            if price >= 0:
                return price
            else:
                print("No se pueden usar valores negativos.\n")
        except ValueError:
            print("Ingrese un valor numerico sea entero.\n")

def add_product(inventories, name, price, quantity):
    print("Registro de producto: \n")
    
    try:
        name = input("\nIngrese el nombre del producto: ").capitalize()
        price = float_validation(price)
        quantity = int_validation(quantity)
    except ValueError:
        print("Error: la entrada no es valida, intenta de nuevo.\n")
    
    product = {"Name" : name, "Price" : price, "Quantity" : quantity}
    inventories.append(product)
    print("Producto guardado con exito.\n")
    return inventories

def show_inventory(inventories):
    if len(inventories) != 0:
        print("\nEstos son los porductos en la lista: \n")
        for inventory in inventories:
            print(f'Nombre: {inventory["Name"]} | Precio: {inventory["Price"]} | Cantidad: {inventory["Quantity"]}')
        print("\n")
    else:
        print("\nNo hay ningun producto en el inventario.\n")

def search_product(inventories, name):
    if len(inventories) != 0:
        name = input("\nIngrese el nombre del producto que desea buscar: ")
        for inventory in inventories:
            if inventory["Name"].lower() == name.lower():
                print("\nProducto encontrado: \n")
                print(f"Nombre: {inventory["Name"]} | Precio: {inventory["Price"]} | Cantidad: {inventory["Quantity"]}\n")
                break
        else:
            print(f"El producto {name} no existe en el inventario.\n")
    else:
        print("\nNo hay ningun producto en el inventario.\n")

def update_product(inventories, name, new_price = None, new_quantity = None):
    if len(inventories) != 0:
        name = input("\nIngrese el nombre del producto que desea actualizar: ")
        for inventory in inventories:
            if inventory["Name"].lower() == name.lower():
                new_price = float_validation(new_price)
                if new_price:
                    inventory["Price"] = new_price
                new_quantity = int_validation(new_quantity)
                if new_quantity:
                    inventory["Quantity"] = new_quantity
                print("\nProducto actualizado: \n")
                print(f"Nombre: {inventory["Name"]} | Precio: {inventory["Price"]} | Cantidad: {inventory["Quantity"]}\n")
                break
        else:
            print(f"El producto {name} no existe en el inventario.\n")
        return inventories
    else:
        print("\nNo hay ningun producto para actulizar.\n")
    return inventories

def delete_product(inventories, name):
    if len(inventories) != 0:
        name = input("\nIngrese el nombre del producto que desea eliminar: ")
        for inventory in inventories:
            if inventory["Name"].lower() == name.lower():
                print(f"\nvas a eliminar el producto {inventory["Name"]}")
                action = input("Esta seguro que quiere eliminar ese producto (Si o No)")
                if action.lower() == "Si".lower():
                    inventories.remove(inventory)
                    print("\nEl producto ha sido eliminado.\n")
                    break
                else:
                    print("\nEl producto no ha sido eliminado \nVolviendo al menu principal\n")
                    break
        else:
            print(f"El producto {name} no existe en el inventario.\n")
        return inventories
    else:
        print("\nNo hay ningun producto para eliminar.\n")
    return inventories

def calculate_statics(inventories):
    total_units = 0
    total_value = 0
    if len(inventories) != 0:
        print("\nEstas son las estadisticas del inventario: \n")
        for inventory in inventories: 
            total_units += inventory["Quantity"]
            subtotal = (lambda p: p["Price"] * p["Quantity"])(inventory)
            total_value += subtotal
        expensive_product = max(inventories, key= lambda inventory: inventory["Price"])
        max_quantity = max(inventories, key= lambda inventory: inventory["Quantity"])
        most_expensive_product = [expensive_product["Name"], expensive_product["Price"]]
        max_quantity_product = [max_quantity["Name"], max_quantity["Quantity"]]
        statics = (total_units, total_value, most_expensive_product, max_quantity_product)
        print(f"Unidades totales: {statics[0]}\nValor total: {statics[1]}")
        print(f"Producto mas caro: nombre: {most_expensive_product[0]}, valor: {most_expensive_product[-1]}")
        print(f"Producto mayor stock: nombre: {max_quantity_product[0]}, stock: {max_quantity_product[-1]}")
        print("\n")
        return statics
    else:
        print("\nNo hay ningun producto para calcular las estadisticas.\n")
