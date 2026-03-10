class Producto:
    def __init__(Self, Nombre, Precio, Stock):
        Self.Nombre = Nombre
        Self.Precio = Precio
        Self.Stock = Stock
    # Metodo Para Verificar Disponibilidad
    def Verificar_Disponibilidad(Self, Cantidad):
        if Self.Stock >= Cantidad:
            print(f"Hay Suficiente Stock Para {Cantidad} Unidades.")
            return True
        else:
            print(f"No Hay Suficiente Stock Para {Cantidad} Unidades.")
            return False
    # Metodo Para Vender
    def Vender(Self, Cantidad):
        if Self.Stock >= Cantidad:
            Self.Stock -= Cantidad
            print(f"Se Vendieron {Cantidad} Unidades.")
            print("Stock Restante:", Self.Stock)
        else:
            print("No se Puede Realizar la Venta. Stock Insuficiente.")
    # Metodo Para Reabastecer
    def Reabastecer(Self, Cantidad):
        Self.Stock += Cantidad
        print(f"Se Agregaron {Cantidad} Unidades al Stock.")
        print("Nuevo Stock:", Self.Stock)
# Crear el Producto Inicial
Producto1 = Producto("Laptop", 1200, 10)
# 1 Verificar si hay 5 Unidades
Producto1.Verificar_Disponibilidad(5)
# 2 Vender 3 Unidades
Producto1.Vender(3)
# 3 Verificar si hay 8 Unidades
Producto1.Verificar_Disponibilidad(8)
# 4 Intentar vender 8 Unidades (Debe Fallar)
Producto1.Vender(8)
# 5 Reabastecer con 10 Unidades
Producto1.Reabastecer(10)
# 6 Verificar Nuevamente si hay 8 Unidades
Producto1.Verificar_Disponibilidad(8)
# 7 Vender 8 Unidades
Producto1.Vender(8)