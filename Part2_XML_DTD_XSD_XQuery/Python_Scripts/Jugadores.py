import random
from datetime import datetime, timedelta
import xml.dom.minidom as md

# Lista de jugadores
jugadores_data = [
    {"id": 1, "nombre": "TravelerMain", "nivel": 55, "mundo": 8},
    {"id": 2, "nombre": "PaimonLover", "nivel": 45, "mundo": 6},
    {"id": 3, "nombre": "RexLapis", "nivel": 60, "mundo": 8}
]


# Función para fecha aleatoria
def fecha_registro_aleatoria():
    start_date = datetime(2020, 9, 28)
    end_date = datetime(2022, 12, 31)
    delta = end_date - start_date
    random_days = random.randrange(delta.days)
    return (start_date + timedelta(days=random_days)).strftime("%Y-%m-%d")


# Función para última conexión aleatoria
def ultima_conexion_aleatoria():
    dias_atras = random.randint(0, 30)
    fecha = datetime.now() - timedelta(days=dias_atras, hours=random.randint(0, 23))
    return fecha.strftime("%Y-%m-%dT%H:%M:%S")


# Crear documento
impl = md.getDOMImplementation()
doc = impl.createDocument(None, "jugadores", None)
root = doc.documentElement

# Generar nodos para cada jugador
for jugador in jugadores_data:
    jugador_node = doc.createElement("jugador")
    jugador_node.setAttribute("id", str(jugador["id"]))

    nombre = doc.createElement("nombre_usuario")
    nombre.appendChild(doc.createTextNode(jugador["nombre"]))
    jugador_node.appendChild(nombre)

    nivel = doc.createElement("nivel")
    nivel.appendChild(doc.createTextNode(str(jugador["nivel"])))
    jugador_node.appendChild(nivel)

    mundo = doc.createElement("mundo_nivel")
    mundo.appendChild(doc.createTextNode(str(jugador["mundo"])))
    jugador_node.appendChild(mundo)

    registro = doc.createElement("fecha_registro")
    registro.appendChild(doc.createTextNode(fecha_registro_aleatoria()))
    jugador_node.appendChild(registro)

    conexion = doc.createElement("ultima_conexion")
    conexion.appendChild(doc.createTextNode(ultima_conexion_aleatoria()))
    jugador_node.appendChild(conexion)

    root.appendChild(jugador_node)

# Guardar el documento
with open("jugadores.xml", "w", encoding="utf-8") as f:
    f.write(doc.toprettyxml(indent="  "))

print("Archivo jugadores.xml generado")