alumnos = ['Juan', 'Jose', 'Pedro', 'Ana', 'Luis', 
           'Andres', 'Maria', 'Sofia', 'Amalia', 'Andrea']
def mostrar_alumnos(lista):
    for alumno in lista:
        print(alumno)
mostrar_alumnos(alumnos)

def buscar_alumno(nombre, lista):
    if nombre in lista:
        print("¡El nombre está en la lista!")
    else:
        print("El nombre no se encuentra.")