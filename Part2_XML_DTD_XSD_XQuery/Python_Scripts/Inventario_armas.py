import xml.dom.minidom as md
import random


def generar_inventario_armas_xml():
    # Cargar jugadores.xml
    try:
        jugadores_dom = md.parse("jugadores.xml")
        jugadores_data = []
        for jugador_node in jugadores_dom.getElementsByTagName("jugador"):
            jugador_id = jugador_node.getAttribute("id")
            nombre_nodes = jugador_node.getElementsByTagName("nombre_usuario")
            if nombre_nodes:
                nombre = nombre_nodes[0].firstChild.nodeValue
                jugadores_data.append({"id": jugador_id, "nombre": nombre})
    except Exception as e:
        print(f"Error al cargar jugadores.xml: {e}")
        jugadores_data = [
            {"id": "1", "nombre": "TravelerMain"},
            {"id": "2", "nombre": "PaimonLover"},
            {"id": "3", "nombre": "RexLapis"}
        ]

    # Cargar armas.xml
    try:
        armas_dom = md.parse("armas.xml")
        armas_data = []
        for arma_node in armas_dom.getElementsByTagName("arma"):
            arma_id = arma_node.getAttribute("id")
            nombre = arma_node.getElementsByTagName("nombre")[0].firstChild.nodeValue
            tipo = arma_node.getElementsByTagName("tipo_arma")[0].firstChild.nodeValue
            rareza = int(arma_node.getElementsByTagName("rareza")[0].firstChild.nodeValue)
            ataque_base_1 = float(arma_node.getElementsByTagName("ataque_base_1")[0].firstChild.nodeValue)
            ataque_base_90 = float(arma_node.getElementsByTagName("ataque_base_90")[0].firstChild.nodeValue)
            stat_tipo = arma_node.getElementsByTagName("stat_secundario_tipo")[0].firstChild.nodeValue
            stat_1 = float(arma_node.getElementsByTagName("stat_secundario_1")[0].firstChild.nodeValue)
            stat_90 = float(arma_node.getElementsByTagName("stat_secundario_90")[0].firstChild.nodeValue)

            armas_data.append({
                "id": arma_id,
                "nombre": nombre,
                "tipo": tipo,
                "rareza": rareza,
                "ataque_base_1": ataque_base_1,
                "ataque_base_90": ataque_base_90,
                "stat_secundario_tipo": stat_tipo,
                "stat_secundario_1": stat_1,
                "stat_secundario_90": stat_90
            })
    except Exception as e:
        print(f"Error al cargar armas.xml: {e}")

    # Niveles de ascensión estándar
    niveles_ascension = [1, 20, 40, 50, 60, 70, 80, 90]

    # Función para calcular ataque base según nivel
    def calcular_ataque_base(arma_data, nivel):
        # Interpolación lineal
        base_1 = arma_data["ataque_base_1"]
        base_90 = arma_data["ataque_base_90"]
        return round(base_1 + (base_90 - base_1) * ((nivel - 1) / 89), 1)

    # Función para calcular stat secundario según nivel
    def calcular_stat_secundario(arma_data, nivel):
        # Interpolación lineal
        stat_1 = arma_data["stat_secundario_1"]
        stat_90 = arma_data["stat_secundario_90"]
        return round(stat_1 + (stat_90 - stat_1) * ((nivel - 1) / 89), 1)

    # Crear documento XML
    impl = md.getDOMImplementation()
    doc = impl.createDocument(None, "inventario_armas", None)
    root = doc.documentElement

    # Para cada jugador, generar inventario de armas
    for jugador in jugadores_data:
        jugador_node = doc.createElement("jugador")
        jugador_node.setAttribute("id", jugador["id"])
        jugador_node.setAttribute("nombre", jugador["nombre"])

        # Decidir cuántas armas tiene este jugador (entre 10-20)
        num_armas = random.randint(10, 20)

        # Lista para rastrear qué armas ya tiene
        armas_obtenidas = []

        # Generar armas para este jugador
        for i in range(num_armas):
            # Decidir si obtener un arma nueva o una copia de una existente
            if not armas_obtenidas or random.random() < 0.90:  # 70% probabilidad de arma nueva
                arma_data = random.choice(armas_data)
                while arma_data in armas_obtenidas and len(armas_obtenidas) < len(armas_data):
                    arma_data = random.choice(armas_data)
                armas_obtenidas.append(arma_data)
            else:
                # Obtener una copia de un arma que ya tiene
                arma_data = random.choice(armas_obtenidas)

            arma_node = doc.createElement("arma")
            arma_node.setAttribute("id", str(i + 1))  # ID único en el inventario

            # ID del arma base
            id_arma_base = doc.createElement("id_arma")
            id_arma_base.appendChild(doc.createTextNode(str(arma_data["id"])))
            arma_node.appendChild(id_arma_base)

            # Nombre
            nombre = doc.createElement("nombre")
            nombre.appendChild(doc.createTextNode(arma_data["nombre"]))
            arma_node.appendChild(nombre)

            # Tipo
            tipo = doc.createElement("tipo")
            tipo.appendChild(doc.createTextNode(arma_data["tipo"]))
            arma_node.appendChild(tipo)

            # Rareza
            rareza = doc.createElement("rareza")
            rareza.appendChild(doc.createTextNode(str(arma_data["rareza"])))
            arma_node.appendChild(rareza)

            # Nivel - preferencia por niveles de ascensión
            nivel_cercano = random.choice(niveles_ascension)
            variacion = random.randint(-5, 5)
            nivel_value = max(1, min(90, nivel_cercano + variacion))

            nivel = doc.createElement("nivel")
            nivel.appendChild(doc.createTextNode(str(nivel_value)))
            arma_node.appendChild(nivel)

            # Ataque base calculado
            ataque_base = doc.createElement("ataque_base")
            ataque_base.appendChild(doc.createTextNode(str(calcular_ataque_base(arma_data, nivel_value))))
            arma_node.appendChild(ataque_base)

            # Stat secundario
            stat_sec_node = doc.createElement("stat_secundario")
            stat_sec_node.setAttribute("tipo", arma_data["stat_secundario_tipo"])
            stat_sec_node.appendChild(doc.createTextNode(str(calcular_stat_secundario(arma_data, nivel_value))))
            arma_node.appendChild(stat_sec_node)

            # Refinamiento (1-5)
            refinamiento_value = random.randint(1, 5)
            refinamiento = doc.createElement("refinamiento")
            refinamiento.appendChild(doc.createTextNode(str(refinamiento_value)))
            arma_node.appendChild(refinamiento)

            jugador_node.appendChild(arma_node)

        root.appendChild(jugador_node)

    # Guardar documento
    with open("inventario_armas.xml", "w", encoding="utf-8") as f:
        f.write(doc.toprettyxml(indent="  "))

    print("Archivo inventario_armas.xml generado con éxito")


# Ejecutar la función
generar_inventario_armas_xml()