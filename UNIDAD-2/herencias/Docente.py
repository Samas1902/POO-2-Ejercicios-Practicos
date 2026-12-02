from Persona import Persona
class Docente(Persona):
    def __init__(self, nombre, apellido, cedula, celular, correo, edad, direccion, asignatura, num_horas):
        super().__init__(nombre, apellido, cedula, celular, correo, edad, direccion)
        self.asignatura = asignatura
        self.num_horas = num_horas
        self.salario = 0
        self. valorxhora = 20

    def calcular_salario(self):
        self.salario = self.num_horas * self.valorxhora

    def __str__(self):
        return f"{super().__str__()} Asignatura: {self.asignatura} | Salario: {self.salario} |"