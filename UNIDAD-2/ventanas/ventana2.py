#---------------------------------------------
import sys

from PyQt6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QFormLayout, QLabel, QLineEdit, QTextEdit, QComboBox,
    QCheckBox, QRadioButton, QPushButton, QTableWidget,
    QTableWidgetItem, QMessageBox
)

app = QApplication(sys.argv)
ventana = QMainWindow()
ventana.setWindowTitle("Sistema de Registro de Socios")
ventana.resize(750, 650)

#---------------------------------------------
contenedor = QWidget()
columna = QVBoxLayout()

#---------------------------------------------
lbl_titulo = QLabel("REGISTRO DE SOCIOS")
columna.addWidget(lbl_titulo)

#---------------------------------------------
txt_cedula = QLineEdit()
txt_cedula.setPlaceholderText("Ingrese la cédula")

txt_nombre = QLineEdit()
txt_nombre.setPlaceholderText("Ingrese el nombre")

#---------------------------------------------
txt_direccion = QTextEdit()
txt_direccion.setPlaceholderText("Ingrese la dirección")
txt_direccion.setMaximumHeight(60)

#---------------------------------------------
cmb_cuenta = QComboBox()
cmb_cuenta.addItems(["Ahorros", "Corriente"])

#---------------------------------------------
chk_terminos = QCheckBox("Acepto los términos y condiciones")

#---------------------------------------------
fila_genero = QHBoxLayout()
rb_masculino = QRadioButton("Masculino")
rb_femenino = QRadioButton("Femenino")
fila_genero.addWidget(rb_masculino)
fila_genero.addWidget(rb_femenino)

#---------------------------------------------
formulario = QFormLayout()
formulario.addRow("Cédula:", txt_cedula)
formulario.addRow("Nombre:", txt_nombre)
formulario.addRow("Dirección:", txt_direccion)
formulario.addRow("Tipo de cuenta:", cmb_cuenta)
formulario.addRow("Género:", fila_genero)

columna.addLayout(formulario)
columna.addWidget(chk_terminos)

#---------------------------------------------
fila_botones = QHBoxLayout()
btn_guardar = QPushButton("Guardar socio")
btn_limpiar = QPushButton("Limpiar formulario")
fila_botones.addWidget(btn_guardar)
fila_botones.addWidget(btn_limpiar)
columna.addLayout(fila_botones)

#---------------------------------------------
tabla = QTableWidget(0, 5)
tabla.setHorizontalHeaderLabels(["Cédula", "Nombre", "Tipo de cuenta", "Género", "Dirección"])
columna.addWidget(tabla)

#---------------------------------------------
def limpiar_formulario():
    txt_cedula.clear()
    txt_nombre.clear()
    txt_direccion.clear()
    cmb_cuenta.setCurrentIndex(0)
#---------------------------------------------
    rb_masculino.setAutoExclusive(False)
    rb_femenino.setAutoExclusive(False)
    rb_masculino.setChecked(False)
    rb_femenino.setChecked(False)
    rb_masculino.setAutoExclusive(True)
    rb_femenino.setAutoExclusive(True)

    chk_terminos.setChecked(False)

#---------------------------------------------
def guardar_socio():
    cedula = txt_cedula.text().strip()
    nombre = txt_nombre.text().strip()
    direccion = txt_direccion.toPlainText().strip()
    tipo_cuenta = cmb_cuenta.currentText()

    if rb_masculino.isChecked():
        genero = "Masculino"
    elif rb_femenino.isChecked():
        genero = "Femenino"
    else:
        genero = ""

    if not cedula or not nombre or not direccion:
        QMessageBox.warning(ventana, "Campos incompletos", "Complete cédula, nombre y dirección.")
        return

    if not genero:
        QMessageBox.warning(ventana, "Género requerido", "Seleccione un género.")
        return

    if not chk_terminos.isChecked():
        QMessageBox.warning(ventana, "Términos", "Debe aceptar los términos y condiciones.")
        return

    fila = tabla.rowCount()
    tabla.insertRow(fila)
    tabla.setItem(fila, 0, QTableWidgetItem(cedula))
    tabla.setItem(fila, 1, QTableWidgetItem(nombre))
    tabla.setItem(fila, 2, QTableWidgetItem(tipo_cuenta))
    tabla.setItem(fila, 3, QTableWidgetItem(genero))
    tabla.setItem(fila, 4, QTableWidgetItem(direccion))

    QMessageBox.information(ventana, "Guardado", "Socio registrado correctamente.")
    limpiar_formulario()

#---------------------------------------------
btn_guardar.clicked.connect(guardar_socio)
btn_limpiar.clicked.connect(limpiar_formulario)

#---------------------------------------------
contenedor.setLayout(columna)
ventana.setCentralWidget(contenedor)
ventana.show()
sys.exit(app.exec())