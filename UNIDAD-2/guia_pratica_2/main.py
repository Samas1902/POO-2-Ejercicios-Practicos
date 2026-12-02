from modelo import ListaAlquiler
from vista import VistaAlquiler
from vista_compacta import VistaCompacta
from controlador import ControladorAlquiler

if __name__ == "__main__":
    modelo = ListaAlquiler()
    vista = VistaCompacta()  # cambiar a VistaAlquiler() para la versión completa
    controlador = ControladorAlquiler(modelo, vista)
    controlador.ejecutar()