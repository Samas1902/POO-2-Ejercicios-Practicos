class Persona:
    def __init__(self, nombre, apellido, cedula, celular, correo, edad, direccion):
        self.nombre = nombre
        self.apellido = apellido
        self.celular = celular
        self.cedula = cedula
        self.correo = correo
        self.edad = edad
        self.direccion = direccion

    def validar_edad(self):
        if self.edad >= 18:
            return "Sos mayor de edad"
        else:
            return "Sos guagua aun"

    def __str__(self):
        return f"| Nombre: {self.nombre} | Apellido: {self.apellido} | Cedula: {self.cedula} | Celular: {self.celular} | Correo: {self.correo} | Edad: {self.edad} | Direccion: {self.direccion} |"
    