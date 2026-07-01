alumnos = ['Juan', 'Jose', 'Pedro', 'Ana', 'Luis', 
           'Andres', 'Maria', 'Sofia', 'Amalia', 'Andrea']
def mostrar_alumnos(lista):
    for alumno in lista:
        print(alumno)

def buscar_alumno(nombre, lista):
    if nombre in lista:
        print("¡El nombre está en la lista!")
    else:
        print("El nombre no se encuentra.")

def contar_alumnos(lista):
    print(len(lista)) 

# while True:
#     print("--- PRÁCTICA CON ALUMNOS ---")
#     print("1. Mostrar ")
#     print("2. Contar total de nombres")
#     print("3. Ver cuántas veces se repite cada nombre")
#     print("4. Salir")
#     break

print("Prueba")
