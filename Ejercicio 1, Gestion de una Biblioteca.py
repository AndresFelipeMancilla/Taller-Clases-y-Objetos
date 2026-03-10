class Libro:
    def __init__(Self, Titulo, Autor, Numero_Paginas):
        Self.Titulo = Titulo
        Self.Autor = Autor
        Self.Numero_Paginas = Numero_Paginas
        Self.Pagina_Actual = 1
        # Contenido del Libro
        Self.Paginas = {
            1: "Pagina 1:\nUn día un joven decidió explorar un bosque misterioso. "
               "Entre los árboles encontró un camino que nadie más se atrevía a seguir.",
            2: "Pagina 2:\nAl final del camino encontró un pequeño lago brillante. "
               "Comprendió que la curiosidad puede llevarnos a lugares increíbles."
        }
    # Mostrar Contenido del Libro
    def Mostrar_Informacion(Self):
        print("\nTitulo:", Self.Titulo)
        print("Autor:", Self.Autor)
        print("Numero de Paginas:", Self.Numero_Paginas)
    # Mostrar Pagina
    def Mostrar_Pagina(Self):
        print("\n" + Self.Paginas[Self.Pagina_Actual])
    # Pasar Pagina
    def Pasar_Pagina(Self):
        if Self.Pagina_Actual < Self.Numero_Paginas:
            Self.Pagina_Actual += 1
            Self.Mostrar_Pagina()
        else:
            print("\nYa Estas en la Ultima Pagina.")
# Creacion del Objeto en la Clase Libro
Libro1 = Libro("99 Historias Originales", "Andrés Felipe Mancilla Santiago", 2)
# Mostrar Informacion del libro
Libro1.Mostrar_Informacion()
# Usuario abre el libro
input("\nPresiona Enter Para ir a la Pagina 1...")
Libro1.Mostrar_Pagina()
# Usuario pasa a la siguiente pagina
input("\nPresiona Enter Para ir a la Pagina 2...")
Libro1.Pasar_Pagina()