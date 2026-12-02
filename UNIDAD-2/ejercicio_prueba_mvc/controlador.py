class ControladorMedicamentos:
    def __init__(self, modelo, vista):
        self.modelo = modelo
        self.vista = vista

    def ejecutar(self):
        while True:
            opcion = self.vista.menu_farmacia()

            if opcion == "1":
                try:
                    nombre, precio, cajas = self.vista.pedir_datos_medicamento()
                    codigo = self.modelo.registrar_medicamento(nombre, precio, cajas)
                    self.vista.mostrar_mensaje(f"Registrado con el código {codigo}.")
                except ValueError as e:
                    self.vista.mostrar_mensaje(e)

            elif opcion == "2":
                medicamentos = self.modelo.obtener_medicamentos()
                self.vista.mostrar_medicamentos(medicamentos)

            elif opcion == "3":
                try:
                    codigo = self.vista.pedir_codigo_medicamento()
                    cantidad = self.vista.pedir_cantidad()
                    restantes = self.modelo.vender_medicamento(codigo, cantidad)
                    self.vista.mostrar_mensaje(f"Listo, quedan {restantes} cajas.")
                except ValueError as e:
                    self.vista.mostrar_mensaje(e)

            elif opcion == "4":
                self.vista.mostrar_mensaje("Saliendo del sistema...")
                break

            else:
                self.vista.mostrar_mensaje("ERROR: Opción no válida")