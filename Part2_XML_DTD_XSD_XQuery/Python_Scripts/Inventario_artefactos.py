import xml.dom.minidom as md
import random
import math


# Función para cargar datos de jugadores
def cargar_jugadores():
    try:
        dom = md.parse("jugadores.xml")
        jugadores = []
        for jugador_node in dom.getElementsByTagName("jugador"):
            jugador_id = jugador_node.getAttribute("id")
            nombre = jugador_node.getElementsByTagName("nombre_usuario")[0].firstChild.nodeValue
            nivel = int(jugador_node.getElementsByTagName("nivel")[0].firstChild.nodeValue)
            jugadores.append({"id": jugador_id, "nombre": nombre, "nivel": nivel})
        return jugadores
    except Exception as e:
        print(f"Error al cargar jugadores: {e}")
        return []


# Valores posibles para substats
substat_values = {
    "HP": [209.13, 239.00, 268.88, 298.75],
    "ATK": [13.62, 15.56, 17.51, 19.45],
    "DEF": [16.20, 18.52, 20.83, 23.15],
    "HP%": [4.08, 4.66, 5.25, 5.83],
    "ATK%": [4.08, 4.66, 5.25, 5.83],
    "DEF%": [5.10, 5.83, 6.56, 7.29],
    "EM": [16.32, 18.65, 20.98, 23.31],
    "ER%": [4.53, 5.18, 5.83, 6.48],
    "CRIT Rate%": [2.72, 3.11, 3.50, 3.89],
    "CRIT DMG%": [5.44, 6.22, 6.99, 7.77],
}


# Función para generar un substat aleatorio
def generar_substat_aleatorio(stats_principales, stats_existentes):
    # Opciones de substats válidas (no duplicadas y no iguales a stats principales)
    opciones_validas = [
        "HP", "ATK", "DEF", "HP%", "ATK%", "DEF%", "EM", "ER%", "CRIT Rate%", "CRIT DMG%"
    ]

    # Filtrar opciones inválidas
    for stat in stats_principales + stats_existentes:
        if stat in opciones_validas:
            opciones_validas.remove(stat)
        # Manejar casos especiales (ATK vs ATK%, etc.)
        elif stat == "ATK" and "ATK%" in opciones_validas:
            pass  # Permitir tener ATK% si el principal es ATK
        elif stat == "ATK%" and "ATK" in opciones_validas:
            pass  # Permitir tener ATK si el principal es ATK%
        elif stat == "HP" and "HP%" in opciones_validas:
            pass  # Permitir tener HP% si el principal es HP
        elif stat == "HP%" and "HP" in opciones_validas:
            pass  # Permitir tener HP si el principal es HP%
        elif stat == "DEF" and "DEF%" in opciones_validas:
            pass  # Permitir tener DEF% si el principal es DEF
        elif stat == "DEF%" and "DEF" in opciones_validas:
            pass  # Permitir tener DEF si el principal es DEF%

    # Seleccionar un substat aleatorio de las opciones válidas
    stat_tipo = random.choice(opciones_validas)

    # Seleccionar un valor aleatorio para este substat
    valor = random.choice(substat_values[stat_tipo])

    return stat_tipo, round(valor, 1)


# Función para generar stats de artefacto según nivel
def generar_stats_artefacto(tipo_artefacto, nivel):
    # Determinar stat principal según tipo
    if tipo_artefacto == "Flor":
        stat_principal = "HP"
    elif tipo_artefacto == "Pluma":
        stat_principal = "ATK"
    elif tipo_artefacto == "Reloj":
        # Probabilidades para Reloj
        opciones = ["HP%", "ATK%", "DEF%", "ER%", "EM"]
        probabilidades = [0.2668, 0.2666, 0.2666, 0.10, 0.10]
        stat_principal = random.choices(opciones, weights=probabilidades)[0]
    elif tipo_artefacto == "Caliz":
        # Probabilidades para Cáliz
        opciones = ["HP%", "ATK%", "DEF%", "Pyro DMG%", "Electro DMG%", "Cryo DMG%",
                    "Hydro DMG%", "Dendro DMG%", "Anemo DMG%", "Geo DMG%", "Físico DMG%", "EM"]
        probabilidades = [0.1925, 0.1925, 0.19, 0.05, 0.05, 0.05, 0.05, 0.05, 0.05, 0.05, 0.05, 0.025]
        stat_principal = random.choices(opciones, weights=probabilidades)[0]
    else:  # Corona
        # Probabilidades para Corona
        opciones = ["HP%", "ATK%", "DEF%", "CRIT Rate%", "CRIT DMG%", "Bono Curación%", "EM"]
        probabilidades = [0.22, 0.22, 0.22, 0.10, 0.10, 0.10, 0.04]
        stat_principal = random.choices(opciones, weights=probabilidades)[0]

    # Determinar número inicial de substats (3 o 4)
    tiene_4_substats_iniciales = random.random() < 0.2  # 20% de probabilidad
    num_initial_substats = 4 if tiene_4_substats_iniciales else 3

    # Calcular cuántas mejoras de substats hay según nivel
    mejoras = min(nivel // 4, 5)  # Max 5 mejoras (nivel 20)

    # Si comenzó con 3 substats, una mejora añade el 4to substat
    if not tiene_4_substats_iniciales and mejoras > 0:
        num_substats = 4
        mejoras_a_valores = mejoras - 1  # Una mejora se usa para añadir el 4to substat
    else:
        num_substats = num_initial_substats
        mejoras_a_valores = mejoras

    # Generar substats iniciales
    substats = []
    for i in range(min(num_initial_substats, 4)):  # Max 4 substats
        stat_tipo, valor = generar_substat_aleatorio([stat_principal], [s[0] for s in substats])
        substats.append((stat_tipo, valor))

    # Añadir 4to substat si es necesario
    if not tiene_4_substats_iniciales and mejoras > 0 and len(substats) < 4:
        stat_tipo, valor = generar_substat_aleatorio([stat_principal], [s[0] for s in substats])
        substats.append((stat_tipo, valor))

    # Aplicar mejoras a valores existentes
    for _ in range(mejoras_a_valores):
        if substats:  # Asegurarse de que hay substats para mejorar
            # Seleccionar un substat aleatorio para mejorar
            index = random.randrange(len(substats))
            stat_tipo, valor_actual = substats[index]

            # Añadir un valor aleatorio adicional
            valor_adicional = random.choice(substat_values[stat_tipo])
            nuevo_valor = round(valor_actual + valor_adicional, 1)

            # Actualizar el substat
            substats[index] = (stat_tipo, nuevo_valor)

    return stat_principal, substats


def generar_inventario_artefactos():
    # Sets de artefactos disponibles desde sets_artefactos.xml
    sets_artefactos = []
    try:
        dom = md.parse("sets_artefactos.xml")
        for set_node in dom.getElementsByTagName("set"):
            nombre = set_node.getElementsByTagName("nombre")[0].firstChild.nodeValue
            sets_artefactos.append(nombre)
    except Exception as e:
        # Usar sets de respaldo si no se puede cargar el archivo
        print(f"Error al cargar sets_artefactos.xml: {e}")
        sets_artefactos = [
            "Ritual Antiguo de la Nobleza", "Caballería Sanguinaria", "Doncella Amada",
            "Sombra verde Esmeralda", "Petra Arcaica", "Retroceso del Meteorito",
            "Domador de Truenos", "Furia del Trueno", "Virtuoso Corredor de Lava",
            "Bruja Carmesí en Llamas", "Nómada del Invierno", "Corazón de las Profundidades"
        ]

    # Tipos de artefactos
    tipos_artefactos = ["Flor", "Pluma", "Reloj", "Caliz", "Corona"]

    # Cargar jugadores
    jugadores = cargar_jugadores()

    # Crear documento XML
    impl = md.getDOMImplementation()
    doc = impl.createDocument(None, "inventario_artefactos", None)
    root = doc.documentElement

    # Para cada jugador, generar inventario de artefactos
    for jugador in jugadores:
        jugador_id = jugador["id"]
        nivel_jugador = jugador["nivel"]

        jugador_node = doc.createElement("jugador")
        jugador_node.setAttribute("id", jugador_id)
        jugador_node.setAttribute("nombre", jugador["nombre"])

        # Determinar cuántos artefactos tiene este jugador (basado en su nivel)
        num_artefactos = random.randint(nivel_jugador, nivel_jugador * 2)

        # Limitar a un máximo razonable
        num_artefactos = min(100, num_artefactos)

        # Nodo para artefactos
        artefactos_node = doc.createElement("artefactos")

        for i in range(1, num_artefactos + 1):
            artefacto_node = doc.createElement("artefacto")
            artefacto_node.setAttribute("id", str(i))

            # Seleccionar set y tipo de artefacto aleatorios
            set_nombre = random.choice(sets_artefactos)
            tipo_artefacto = random.choice(tipos_artefactos)

            # Nombre del artefacto
            nombre = doc.createElement("nombre")
            nombre.appendChild(doc.createTextNode(f"{tipo_artefacto} de {set_nombre}"))
            artefacto_node.appendChild(nombre)

            # Tipo
            tipo = doc.createElement("tipo")
            tipo.appendChild(doc.createTextNode(tipo_artefacto))
            artefacto_node.appendChild(tipo)

            # Set
            set_node = doc.createElement("set")
            set_node.appendChild(doc.createTextNode(set_nombre))
            artefacto_node.appendChild(set_node)

            # Rareza (4★ o 5★)
            rareza_value = random.choices([4, 5], weights=[0.7, 0.3])[0]
            rareza = doc.createElement("rareza")
            rareza.appendChild(doc.createTextNode(str(rareza_value)))
            artefacto_node.appendChild(rareza)

            # Nivel (mayor probabilidad de niveles comunes: 0, 4, 8, 12, 16, 20)
            niveles_comunes = [0, 4, 8, 12, 16, 20]
            niveles_prob = [0.2, 0.15, 0.15, 0.2, 0.15, 0.15]

            # Jugadores de nivel más alto tienen más artefactos de nivel alto
            if nivel_jugador > 45:
                niveles_prob = [0.1, 0.1, 0.15, 0.2, 0.2, 0.25]

            nivel_value = random.choices(niveles_comunes, weights=niveles_prob)[0]
            nivel = doc.createElement("nivel")
            nivel.appendChild(doc.createTextNode(str(nivel_value)))
            artefacto_node.appendChild(nivel)

            # Generar stats principales y secundarios
            stat_principal_tipo, substats = generar_stats_artefacto(tipo_artefacto, nivel_value)

            # Stat principal
            stat_principal_node = doc.createElement("stat_principal")
            stat_principal_node.setAttribute("tipo", stat_principal_tipo)
            stat_principal_node.appendChild(doc.createTextNode(stat_principal_tipo))
            artefacto_node.appendChild(stat_principal_node)

            # Stats secundarios
            stats_secundarios_node = doc.createElement("stats_secundarios")

            for stat_tipo, valor in substats:
                stat_node = doc.createElement("stat")
                stat_node.setAttribute("tipo", stat_tipo)
                stat_node.appendChild(doc.createTextNode(str(valor)))
                stats_secundarios_node.appendChild(stat_node)

            artefacto_node.appendChild(stats_secundarios_node)
            artefactos_node.appendChild(artefacto_node)

        jugador_node.appendChild(artefactos_node)
        root.appendChild(jugador_node)

    # Guardar archivo XML
    with open("inventario_artefactos.xml", "w", encoding="utf-8") as f:
        f.write(doc.toprettyxml(indent="  "))

    print("Archivo inventario_artefactos.xml generado con éxito")


# Ejecutar la función principal
if __name__ == "__main__":
    generar_inventario_artefactos()