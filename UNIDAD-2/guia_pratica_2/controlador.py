class ControladorAlquiler:
    def __init__(self, modelo, vista):
        self.modelo = modelo
        self.vista = vista

    def ejecutar(self):
        while True:
            self.vista.menu()
            opcion = self.vista.pedir_opcion()

            if opcion == "1":
                try:
                    tipo, tarifa_hora, disponibles = self.vista.pedir_datos_tipo_bicicleta()
                    nueva = self.modelo.registrar(tipo, tarifa_hora, disponibles)
                    self.vista.mostrar_mensaje(f"Tipo de bicicleta registrado con el código {nueva.codigo}.")
                except ValueError as e:
                    self.vista.mostrar_error(e)

            elif opcion == "2":
                self.vista.mostrar_tipos_bicicleta(self.modelo.tipos_bicicletas)

            elif opcion == "3":
                try:
                    codigo, cantidad, horas = self.vista.pedir_datos_alquiler()
                    alquiler, quedan = self.modelo.alquilar(codigo, cantidad, horas)
                    self.vista.mostrar_mensaje(
                        f"Alquiler N.° {alquiler.numero} registrado. Total: ${alquiler.total:.2f}. Quedan {quedan} bicicletas."
                    )
                except ValueError as e:
                    self.vista.mostrar_error(e)

            elif opcion == "4":
                texto = self.vista.pedir_busqueda()
                resultados = self.modelo.buscar(texto)
                self.vista.mostrar_tipos_bicicleta(resultados)

            elif opcion == "5":
                try:
                    numero = self.vista.pedir_numero_alquiler()
                    alquiler = self.modelo.anular(numero)
                    self.vista.mostrar_mensaje(
                        f"Alquiler N.° {alquiler.numero} anulado. Vuelve(n) {alquiler.cantidad} bicicleta(s) al código {alquiler.codigo_tipo}."
                    )
                except ValueError as e:
                    self.vista.mostrar_error(e)

            elif opcion == "6":
                self.vista.mostrar_alquileres(self.modelo.alquileres)

            elif opcion == "7":
                datos = self.modelo.reporte()
                self.vista.mostrar_reporte(datos)

            elif opcion == "8":
                self.modelo.guardar()
                self.vista.mostrar_mensaje("Archivos guardados. Saliendo...")
                break

            else:
                self.vista.mostrar_error("Opción inválida. Intente nuevamente.")