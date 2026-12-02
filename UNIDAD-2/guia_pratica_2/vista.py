class VistaAlquiler:
    def menu(self):
        print("\n=== ALQUILER DE BICICLETAS EN EL BARRANCO ===")
        print("1. Registrar tipo de bicicleta")
        print("2. Mostrar tipos de bicicleta")
        print("3. Alquilar")
        print("4. Buscar por nombre")
        print("5. Devolver / Anular")
        print("6. Mostrar alquileres")
        print("7. Reporte general")
        print("8. Salir (Guardar archivos)")

    def pedir_opcion(self):
        return input("Seleccione una opción: ").strip()

    def pedir_datos_tipo_bicicleta(self):
        tipo = input("Ingrese el nombre del tipo de bicicleta: ")
        tarifa_hora = float(input("Ingrese la tarifa por hora: "))
        disponibles = int(input("Ingrese la cantidad disponible: "))
        return tipo, tarifa_hora, disponibles

    def pedir_datos_alquiler(self):
        codigo = int(input("Ingrese el código del tipo de bicicleta: "))
        cantidad = int(input("Ingrese la cantidad de bicicletas: "))
        horas = int(input("Ingrese las horas de alquiler (1 a 8): "))
        return codigo, cantidad, horas

    def pedir_busqueda(self):
        return input("Ingrese el nombre a buscar: ")

    def pedir_numero_alquiler(self):
        return int(input("Ingrese el número de alquiler a devolver/anular: "))

    def mostrar_tipos_bicicleta(self, lista):
        if not lista:
            print("No hay tipos de bicicleta registrados.")
            return
        print("\n--- TIPOS DE BICICLETA ---")
        print(f"{'CÓD':<6}{'TIPO':<18}{'TARIFA/H':<12}{'DISPONIBLES':<12}")
        print("-" * 48)
        for b in lista:
            print(f"{b.codigo:<6}{b.tipo:<18}${b.tarifa_hora:<11.2f}{b.disponibles:<12}")

    def mostrar_alquileres(self, lista):
        if not lista:
            print("No hay alquileres registrados.")
            return
        print("\n--- REGISTRO DE ALQUILERES ---")
        print(f"{'N.°':<6}{'CÓD':<6}{'CANT':<7}{'HORAS':<7}{'TOTAL':<11}{'FECHA':<18}{'ESTADO':<10}")
        print("-" * 65)
        for a in lista:
            print(f"{a.numero:<6}{a.codigo_tipo:<6}{a.cantidad:<7}{a.horas:<7}${a.total:<10.2f}{a.fecha:<18}{a.estado:<10}")

    def mostrar_reporte(self, datos):
        print("\n--- REPORTE GENERAL ---")
        print(f"Tipos de bicicleta registrados : {datos['total_tipos']}")
        print(f"Total bicicletas disponibles   : {datos['total_disponibles']}")
        print(f"Alquileres activos             : {datos['activos']}")
        print(f"Alquileres anulados            : {datos['anulados']}")
        print(f"Ingresos totales (activos)     : ${datos['ingresos']:.2f}")
        agotados = ", ".join(datos["agotados"]) if datos["agotados"] else "Ninguno"
        print(f"Tipos agotados                 : {agotados}")

    def mostrar_mensaje(self, mensaje):
        print(mensaje)

    def mostrar_error(self, error):
        print(f"Error: {error}")