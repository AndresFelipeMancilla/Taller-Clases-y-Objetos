class Estudiante:
    def __init__(Self, Nombre, Edad, Calificacion):
        Self.Nombre = Nombre
        Self.Edad = Edad
        Self.Calificacion = Calificacion
    # Mostrar la Informacion del Estudiante
    def Mostrar_Informacion(Self):
        print("\nNombre:", Self.Nombre)
        print("Edad:", Self.Edad)
        print("Calificacion:", Self.Calificacion)
    # Verificar si Aprobo o Reprobo
    def Verificar_Aprobacion(Self):
        if Self.Calificacion >= 3.0:
            print("El Estudiante Aprobo.")
        else:
            print("El Estudiante Reprobo.")
# Creacion de los Objetos
Estudiante1 = Estudiante("Carlos Ramirez", 18, 4.2)
Estudiante2 = Estudiante("Laura Gomez", 17, 2.5)
Opcion = 0
while Opcion != 3:
    print("\nEstudiantes Por Revision:")
    print("1. Estudiante 1")
    print("2. Estudiante 2")
    print("3. Abandonar Sistema.")
    Opcion = int(input("Selecciona una Opcion: "))
    if Opcion == 1:
        Estudiante1.Mostrar_Informacion()
        Estudiante1.Verificar_Aprobacion()
    elif Opcion == 2:
        Estudiante2.Mostrar_Informacion()
        Estudiante2.Verificar_Aprobacion()
    elif Opcion == 3:
        print("Programa Finalizado.")
    else:
        print("Ingrese una Ppcion Valida.")