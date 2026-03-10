class Vehiculo:
    def __init__(Self, Marca, Modelo, Velocidad_Maxima):
        Self.Marca = Marca
        Self.Modelo = Modelo
        Self.Velocidad_Maxima = Velocidad_Maxima
        Self.Velocidad_Actual = 0
    # Metodo Para Acelerar
    def Acelerar(Self, Incremento):
        if Self.Velocidad_Actual + Incremento <= Self.Velocidad_Maxima:
            Self.Velocidad_Actual += Incremento
        else:
            Self.Velocidad_Actual = Self.Velocidad_Maxima
        print("Velocidad Actual:", Self.Velocidad_Actual)
    # Metodo Para Frenar
    def Frenar(Self, Decremento):
        if Self.Velocidad_Actual - Decremento >= 0:
            Self.Velocidad_Actual -= Decremento
        else:
            Self.Velocidad_Actual = 0
        print("Velocidad Actual:", Self.Velocidad_Actual)
    # Metodo Para Verificar Limite
    def Verificar_Limite(Self, Velocidad_Limite):
        if Self.Velocidad_Actual > Velocidad_Limite:
            print("El Vehiculo EXCEDE el Limite de Velocidad.")
        else:
            print("El Vehiculo Esta Dentro del Limite de Velocidad.")
# Creacion del Vehiculo
Vehiculo1 = Vehiculo("Toyota", "Corolla", 180)
Limite_Velocidad = 60
Opcion = 0
while Opcion != 4:
    print("\n- - - Menu de Vehiculo - - -")
    print("1. Acelerar Vehiculo")
    print("2. Frenar Vehiculo")
    print("3. Verificar Limite de Velocidad")
    print("4. Salir")
    Opcion = int(input("Selecciona Una Opcion: "))
    if Opcion == 1:
        Incremento = int(input("Cuanto Deseas Acelerar: "))
        Vehiculo1.Acelerar(Incremento)
    elif Opcion == 2:
        Decremento = int(input("Cuanto Deseas Frenar: "))
        Vehiculo1.Frenar(Decremento)
    elif Opcion == 3:
        Vehiculo1.Verificar_Limite(Limite_Velocidad)
    elif Opcion == 4:
        print("Programa Finalizado.")
    else:
        print("Opcion no Valida.")