from vista import VistaAlquiler

class VistaCompacta(VistaAlquiler):
    def menu(self):
        print("\n[1]Registrar [2]Mostrar [3]Alquilar [4]Buscar [5]Anular [6]Alquileres [7]Reporte [8]Salir")

    def mostrar_tipos_bicicleta(self, lista):
        if not lista:
            print("Sin bicicletas.")
            return
        for b in lista:
            print(f"#{b.codigo} {b.tipo} (${b.tarifa_hora:.2f}/h) -> Disp:{b.disponibles}")

    def mostrar_alquileres(self, lista):
        if not lista:
            print("Sin alquileres.")
            return
        for a in lista:
            print(f"Alq#{a.numero} | Tipo:{a.codigo_tipo} | x{a.cantidad} ({a.horas}h) | ${a.total:.2f} | {a.estado}")

    def mostrar_reporte(self, datos):
        agotados = ",".join(datos["agotados"]) if datos["agotados"] else "0"
        print(
            f"Tipos:{datos['total_tipos']} | Disp:{datos['total_disponibles']} | "
            f"Act:{datos['activos']} | Anul:{datos['anulados']} | "
            f"Ingresos:${datos['ingresos']:.2f} | Agotados:{agotados}"
        )
