import os
from datetime import datetime

class TipoBicicleta:
    def __init__(self, codigo, tipo, tarifa_hora, disponibles):
        self.codigo = int(codigo)
        self.tipo = str(tipo).strip()
        self.tarifa_hora = float(tarifa_hora)
        self.disponibles = int(disponibles)

    def __str__(self):
        return f"Código: {self.codigo} | Tipo: {self.tipo} | Tarifa/h: ${self.tarifa_hora:.2f} | Disponibles: {self.disponibles}"


class Alquiler:
    def __init__(self, numero, codigo_tipo, cantidad, horas, total, fecha, estado="ACTIVO"):
        self.numero = int(numero)
        self.codigo_tipo = int(codigo_tipo)
        self.cantidad = int(cantidad)
        self.horas = int(horas)
        self.total = float(total)
        self.fecha = str(fecha)
        self.estado = str(estado)

    def __str__(self):
        return (f"N.°: {self.numero} | Tipo Cód.: {self.codigo_tipo} | Cant.: {self.cantidad} | "
                f"Horas: {self.horas} | Total: ${self.total:.2f} | Fecha: {self.fecha} | Estado: {self.estado}")


class ListaAlquiler:
    def __init__(self, ruta_bicicletas="bicicletas.txt", ruta_alquileres="alquileres.txt"):
        self.ruta_bicicletas = ruta_bicicletas
        self.ruta_alquileres = ruta_alquileres
        self.tipos_bicicletas = []
        self.alquileres = []
        self.cargar()

    def cargar(self):
        self.tipos_bicicletas = []
        self.alquileres = []

        if not os.path.exists(self.ruta_bicicletas):
            self.tipos_bicicletas = [
                TipoBicicleta(1, "Urbana", 2.00, 10),
                TipoBicicleta(2, "Montañera", 3.00, 6),
                TipoBicicleta(3, "Tándem", 5.00, 2)
            ]
            self.guardar()
        else:
            with open(self.ruta_bicicletas, "r", encoding="utf-8") as f:
                for linea in f:
                    linea = linea.strip()
                    if linea:
                        partes = linea.split(",")
                        self.tipos_bicicletas.append(
                            TipoBicicleta(int(partes[0]), partes[1], float(partes[2]), int(partes[3]))
                        )

        if os.path.exists(self.ruta_alquileres):
            with open(self.ruta_alquileres, "r", encoding="utf-8") as f:
                for linea in f:
                    linea = linea.strip()
                    if linea:
                        partes = linea.split(",")
                        self.alquileres.append(
                            Alquiler(
                                int(partes[0]), int(partes[1]), int(partes[2]),
                                int(partes[3]), float(partes[4]), partes[5], partes[6]
                            )
                        )

    def guardar(self):
        with open(self.ruta_bicicletas, "w", encoding="utf-8") as f:
            for b in self.tipos_bicicletas:
                f.write(f"{b.codigo},{b.tipo},{b.tarifa_hora},{b.disponibles}\n")

        with open(self.ruta_alquileres, "w", encoding="utf-8") as f:
            for a in self.alquileres:
                f.write(f"{a.numero},{a.codigo_tipo},{a.cantidad},{a.horas},{a.total},{a.fecha},{a.estado}\n")

    def registrar(self, tipo, tarifa_hora, disponibles):
        tipo = str(tipo).strip()
        if not tipo:
            raise ValueError("El nombre del tipo de bicicleta es obligatorio.")
        if "," in tipo:
            raise ValueError("El nombre no puede contener comas.")
        if tarifa_hora <= 0:
            raise ValueError("La tarifa por hora debe ser mayor que 0.")
        if disponibles <= 0:
            raise ValueError("La cantidad disponible debe ser mayor que 0.")

        nuevo_codigo = max([b.codigo for b in self.tipos_bicicletas], default=0) + 1
        nueva_bici = TipoBicicleta(nuevo_codigo, tipo, tarifa_hora, disponibles)
        self.tipos_bicicletas.append(nueva_bici)
        return nueva_bici

    def buscar_por_codigo(self, codigo):
        for b in self.tipos_bicicletas:
            if b.codigo == codigo:
                return b
        return None

    def buscar(self, texto):
        texto = str(texto).strip().lower()
        return [b for b in self.tipos_bicicletas if texto in b.tipo.lower()]

    def alquilar(self, codigo_tipo, cantidad, horas):
        bici = self.buscar_por_codigo(codigo_tipo)
        if bici is None:
            raise ValueError("No existe ese código.")
        if cantidad <= 0:
            raise ValueError("La cantidad debe ser mayor que 0.")
        if cantidad > bici.disponibles:
            raise ValueError(f"No hay bicicletas suficientes disponibles (disponibles: {bici.disponibles}).")
        if horas < 1 or horas > 8:
            raise ValueError("Las horas deben estar entre 1 y 8.")

        total = cantidad * horas * bici.tarifa_hora
        bici.disponibles -= cantidad
        nuevo_numero = max([a.numero for a in self.alquileres], default=0) + 1
        fecha_actual = datetime.now().strftime("%Y-%m-%d %H:%M")
        nuevo_alquiler = Alquiler(nuevo_numero, codigo_tipo, cantidad, horas, total, fecha_actual, "ACTIVO")
        self.alquileres.append(nuevo_alquiler)
        return nuevo_alquiler, bici.disponibles

    def anular(self, numero_alquiler):
        alquiler = None
        for a in self.alquileres:
            if a.numero == numero_alquiler:
                alquiler = a
                break

        if alquiler is None:
            raise ValueError("No existe un alquiler con ese número.")
        if alquiler.estado != "ACTIVO":
            raise ValueError("El alquiler ya está anulado.")

        alquiler.estado = "ANULADO"
        bici = self.buscar_por_codigo(alquiler.codigo_tipo)
        if bici is not None:
            bici.disponibles += alquiler.cantidad
        return alquiler

    def reporte(self):
        total_tipos = len(self.tipos_bicicletas)
        total_disponibles = sum(b.disponibles for b in self.tipos_bicicletas)
        activos = sum(1 for a in self.alquileres if a.estado == "ACTIVO")
        anulados = sum(1 for a in self.alquileres if a.estado == "ANULADO")
        ingresos = sum(a.total for a in self.alquileres if a.estado == "ACTIVO")
        agotados = [b.tipo for b in self.tipos_bicicletas if b.disponibles == 0]
        return {
            "total_tipos": total_tipos,
            "total_disponibles": total_disponibles,
            "activos": activos,
            "anulados": anulados,
            "ingresos": ingresos,
            "agotados": agotados
        }