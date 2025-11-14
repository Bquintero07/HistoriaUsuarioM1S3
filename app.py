from services import add_product, show_inventory, search_product, update_product, delete_product, calculate_statics
from files import save_csv, upload_csv
inventories = []
product = {"Name" : "", "Price" : 0.0, "Quantity" : 0}
#ame, price, quantity = "", 0, 0

print("\nMenu Principal\n")

while True:
    print("1. Agregar Producto.")
    print("2. Mostrar Productos.")
    print("3. Buscar Producto.")
    print("4. Actualizar Producto.")
    print("5. Eliminar Producto.")
    print("6. Estadisticas de Productos.")
    print("7. Guardar Archivo csv.")
    print("8. Cargar Archivo csv.")
    print("9. Salir del Menu.\n")

    try:
        option = int(input("Ingrese la opcion deseada: "))

        if option == 1:
            add_product(inventories, name = None, price = None, quantity = None)
        elif option == 2:
            show_inventory(inventories)
        elif option == 3:
            search_product(inventories, name = None)
        elif option == 4:
            update_product(inventories, name = None , new_price = None, new_quantity = None)
        elif option == 5:
            delete_product(inventories, name = None)
        elif option == 6:
            calculate_statics(inventories)
        elif option == 7:
            save_csv(inventories, "Inventarios.csv")
        elif option == 8:
            inventories = upload_csv("Inventarios.csv")
        elif option == 9:
            print("Saliendo del menu principal.")
            break
        else:
            print("Ingrese una opcion correcta (1-9).\n")
    except ValueError:
        print("Error: la entrada no es valida, intenta de nuevo.\n")