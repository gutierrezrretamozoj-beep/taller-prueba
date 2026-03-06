# Menu  1.agregar 2.eliminar 3.modificar 4.mostrar 5.salir

print("========Bienvenido al gestor de tareas=====")
print("Seleccione una opción:")
from ast import Add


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
        
   












