def menu():
    print("1. Agregar")
    print("2. Eliminar")
    print("3. Modificar")
    print("4. Mostrar")
    print("5. Salir")

    option = int(input("Seleccione una opción: "))
    
    while True: 
        if option >5 or option <1:
            print("Opción no válida, por favor seleccione una opción entre 1 y 5.")
            option =int(input("Seleccione una opción: "))
        else:
            break
        
    if option == 1: 
        add()
        
    elif option == 2:
        delete()
    elif option == 3:
        modyfi()
        
    elif option == 4:
        show()
    elif option == 5:
        print("exit to program")
        return