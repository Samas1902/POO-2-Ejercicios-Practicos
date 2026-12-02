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
ventana.resize(780, 680)

contenedor = QWidget()
columna = QVBoxLayout()

lbl_titulo = QLabel("REGISTRO DE SOCIOS")
columna.addWidget(lbl_titulo)

txt_cedula = QLineEdit()
txt_cedula.setPlaceholderText("Ingrese la cédula (10 dígitos)")

txt_nombre = QLineEdit()
txt_nombre.setPlaceholderText("Ingrese el nombre")

txt_telefono = QLineEdit()
txt_telefono.setPlaceholderText("Ingrese el teléfono")

txt_direccion = QTextEdit()
txt_direccion.setPlaceholderText("Ingrese la dirección")
txt_direccion.setMaximumHeight(60)

cmb_cuenta = QComboBox()
cmb_cuenta.addItems(["Ahorros", "Corriente"])

chk_terminos = QCheckBox("Acepto los términos y condiciones")

fila_genero = QHBoxLayout()
rb_masculino = QRadioButton("Masculino")
rb_femenino = QRadioButton("Femenino")
fila_genero.addWidget(rb_masculino)
fila_genero.addWidget(rb_femenino)

formulario = QFormLayout()
formulario.addRow("Cédula:", txt_cedula)
formulario.addRow("Nombre:", txt_nombre)
formulario.addRow("Teléfono:", txt_telefono)
formulario.addRow("Dirección:", txt_direccion)
formulario.addRow("Tipo de cuenta:", cmb_cuenta)
formulario.addRow("Género:", fila_genero)

columna.addLayout(formulario)
columna.addWidget(chk_terminos)

fila_botones = QHBoxLayout()
btn_guardar = QPushButton("Guardar socio")
btn_limpiar = QPushButton("Limpiar formulario")
btn_eliminar = QPushButton("Eliminar socio")
fila_botones.addWidget(btn_guardar)
fila_botones.addWidget(btn_limpiar)
fila_botones.addWidget(btn_eliminar)
columna.addLayout(fila_botones)

tabla = QTableWidget(0, 6)
tabla.setHorizontalHeaderLabels(["Cédula", "Nombre", "Teléfono", "Tipo de cuenta", "Género", "Dirección"])
columna.addWidget(tabla)

lbl_total = QLabel("Total de socios registrados: 0")
columna.addWidget(lbl_total)

def actualizar_total():
    lbl_total.setText(f"Total de socios registrados: {tabla.rowCount()}")

def limpiar_formulario():
    txt_cedula.clear()
    txt_nombre.clear()
    txt_telefono.clear()
    txt_direccion.clear()
    cmb_cuenta.setCurrentIndex(0)
    rb_masculino.setAutoExclusive(False)
    rb_femenino.setAutoExclusive(False)
    rb_masculino.setChecked(False)
    rb_femenino.setChecked(False)
    rb_masculino.setAutoExclusive(True)
    rb_femenino.setAutoExclusive(True)
    chk_terminos.setChecked(False)

def guardar_socio():
    cedula = txt_cedula.text().strip()
    nombre = txt_nombre.text().strip()
    telefono = txt_telefono.text().strip()
    direccion = txt_direccion.toPlainText().strip()
    tipo_cuenta = cmb_cuenta.currentText()

    if rb_masculino.isChecked():
        genero = "Masculino"
    elif rb_femenino.isChecked():
        genero = "Femenino"
    else:
        genero = ""

    if not cedula or not nombre or not telefono or not direccion:
        QMessageBox.warning(ventana, "Campos incompletos", "Complete cédula, nombre, teléfono y dirección.")
        return

    if len(cedula) != 10 or not cedula.isdigit():
        QMessageBox.warning(ventana, "Cédula inválida", "La cédula debe tener exactamente 10 dígitos numéricos.")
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
    tabla.setItem(fila, 2, QTableWidgetItem(telefono))
    tabla.setItem(fila, 3, QTableWidgetItem(tipo_cuenta))
    tabla.setItem(fila, 4, QTableWidgetItem(genero))
    tabla.setItem(fila, 5, QTableWidgetItem(direccion))

    actualizar_total()
    QMessageBox.information(ventana, "Guardado", "Socio registrado correctamente.")
    limpiar_formulario()

def eliminar_socio():
    fila = tabla.currentRow()
    if fila < 0:
        QMessageBox.warning(ventana, "Selección requerida", "Seleccione una fila de la tabla para eliminar.")
        return
    tabla.removeRow(fila)
    actualizar_total()

btn_guardar.clicked.connect(guardar_socio)
btn_limpiar.clicked.connect(limpiar_formulario)
btn_eliminar.clicked.connect(eliminar_socio)

contenedor.setLayout(columna)
ventana.setCentralWidget(contenedor)
ventana.show()
sys.exit(app.exec())