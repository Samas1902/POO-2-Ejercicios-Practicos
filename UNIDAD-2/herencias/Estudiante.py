from Persona import Persona
class Estudiante(Persona):
    def __init__(self, nombre, apellido, cedula, celular, correo, edad, direccion, carrera, notas):
        super().__init__(nombre, apellido, cedula, celular, correo, edad, direccion)
        self.carrera = carrera
        self.notas = notas

    def obtener_promedio_notas(self):
        return sum(self.notas)/len(self.notas)

    def validar_edad(self):
        return f"{super().validar_edad()} y estudias la carrera de {self.carrera}"

    def __str__(self):
        return f"{super().__str__()} Carrera: {self.carrera} | Promedio: {self.obtener_promedio_notas} |"