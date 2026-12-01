# 1-3 · sys, import, app y ventana
import sys
from PyQt6.QtWidgets import (QApplication, QMainWindow, QWidget, QLabel,
                             QLineEdit, QTextEdit, QComboBox, QCheckBox,
                             QRadioButton, QPushButton, QTableWidget,
                             QTableWidgetItem, QMessageBox,
                             QVBoxLayout, QHBoxLayout, QFormLayout)

app = QApplication(sys.argv)
ventana = QMainWindow()
ventana.setWindowTitle("Sistema de Registro de Socios")
ventana.resize(750, 650)

# 4 · contenedor y columna
contenedor = QWidget()
columna = QVBoxLayout()

# 5 · QLabel título
lbl_titulo = QLabel("REGISTRO DE SOCIOS")
columna.addWidget(lbl_titulo)

# 6 · QLineEdit cédula, nombre y teléfono (Reto 1)
txt_cedula = QLineEdit()
txt_cedula.setPlaceholderText("Ingrese la cédula")

txt_nombre = QLineEdit()
txt_nombre.setPlaceholderText("Ingrese el nombre")

txt_telefono = QLineEdit()
txt_telefono.setPlaceholderText("Ingrese el teléfono")

# 7 · QTextEdit dirección
txt_direccion = QTextEdit()
txt_direccion.setPlaceholderText("Ingrese la dirección")
txt_direccion.setMaximumHeight(60)

# 8 · QComboBox tipo de cuenta
cbx_tipo_cuenta = QComboBox()
cbx_tipo_cuenta.addItems(["Ahorros", "Corriente"])

# 9-10 · QCheckBox y QRadioButton
rb_masculino = QRadioButton("Masculino")
rb_femenino = QRadioButton("Femenino")
fila_genero = QHBoxLayout()
fila_genero.addWidget(rb_masculino)
fila_genero.addWidget(rb_femenino)

chk_terminos = QCheckBox("Acepto los términos y condiciones")

# 11 · QFormLayout
formulario = QFormLayout()
formulario.addRow("Cédula:", txt_cedula)
formulario.addRow("Nombre:", txt_nombre)
formulario.addRow("Teléfono:", txt_telefono)
formulario.addRow("Dirección:", txt_direccion)
formulario.addRow("Tipo de cuenta:", cbx_tipo_cuenta)
formulario.addRow("Género:", fila_genero)
formulario.addRow("", chk_terminos)
columna.addLayout(formulario)

# 12 · QPushButton (incluye Reto 3: Eliminar socio)
btn_guardar = QPushButton("Guardar socio")
btn_limpiar = QPushButton("Limpiar formulario")
btn_eliminar = QPushButton("Eliminar socio")

fila_botones = QHBoxLayout()
fila_botones.addWidget(btn_guardar)
fila_botones.addWidget(btn_limpiar)
fila_botones.addWidget(btn_eliminar)
columna.addLayout(fila_botones)

# 13 · QTableWidget (Reto 1: 6 columnas)
tabla = QTableWidget(0, 6)
tabla.setHorizontalHeaderLabels(["Cédula", "Nombre", "Teléfono", "Tipo de cuenta", "Género", "Dirección"])
columna.addWidget(tabla)

# Reto 4 · QLabel total de socios registrados
lbl_total = QLabel("Total de socios registrados: 0")
columna.addWidget(lbl_total)

# 15 · limpiar_formulario()
def limpiar_formulario():
    txt_cedula.clear()
    txt_nombre.clear()
    txt_telefono.clear()
    txt_direccion.clear()
    cbx_tipo_cuenta.setCurrentIndex(0)
    rb_masculino.setChecked(False)
    rb_femenino.setChecked(False)
    chk_terminos.setChecked(False)

# 14 · guardar_socio() (incluye Reto 1, Reto 2 y Reto 4)
def guardar_socio():
    cedula = txt_cedula.text()
    nombre = txt_nombre.text()
    telefono = txt_telefono.text()
    direccion = txt_direccion.toPlainText()
    tipo_cuenta = cbx_tipo_cuenta.currentText()

    if cedula == "" or nombre == "" or telefono == "" or direccion == "":
        QMessageBox.warning(ventana, "Advertencia", "Complete todos los campos")
        return

    # Reto 2: validar que la cédula tenga 10 dígitos
    if len(cedula) != 10 or not cedula.isdigit():
        QMessageBox.warning(ventana, "Advertencia", "La cédula debe tener 10 dígitos numéricos")
        return

    if not rb_masculino.isChecked() and not rb_femenino.isChecked():
        QMessageBox.warning(ventana, "Advertencia", "Seleccione el género")
        return

    if not chk_terminos.isChecked():
        QMessageBox.warning(ventana, "Advertencia", "Debe aceptar los términos y condiciones")
        return

    genero = "Masculino" if rb_masculino.isChecked() else "Femenino"

    fila = tabla.rowCount()
    tabla.insertRow(fila)
    tabla.setItem(fila, 0, QTableWidgetItem(cedula))
    tabla.setItem(fila, 1, QTableWidgetItem(nombre))
    tabla.setItem(fila, 2, QTableWidgetItem(telefono))
    tabla.setItem(fila, 3, QTableWidgetItem(tipo_cuenta))
    tabla.setItem(fila, 4, QTableWidgetItem(genero))
    tabla.setItem(fila, 5, QTableWidgetItem(direccion))

    lbl_total.setText(f"Total de socios registrados: {tabla.rowCount()}")
    QMessageBox.information(ventana, "Correcto", "Socio registrado correctamente")
    limpiar_formulario()

# Reto 3 · eliminar_socio()
def eliminar_socio():
    fila_actual = tabla.currentRow()
    if fila_actual == -1:
        QMessageBox.warning(ventana, "Advertencia", "Seleccione una fila para eliminar")
        return
    tabla.removeRow(fila_actual)
    lbl_total.setText(f"Total de socios registrados: {tabla.rowCount()}")

# 16 · clicked.connect
btn_guardar.clicked.connect(guardar_socio)
btn_limpiar.clicked.connect(limpiar_formulario)
btn_eliminar.clicked.connect(eliminar_socio)

# 17 · setLayout, setCentralWidget, show, exec
contenedor.setLayout(columna)
ventana.setCentralWidget(contenedor)
ventana.show()
sys.exit(app.exec())