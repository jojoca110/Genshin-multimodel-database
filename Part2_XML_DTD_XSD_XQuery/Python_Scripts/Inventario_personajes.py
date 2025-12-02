import xml.dom.minidom as md
import random
from xml.dom.minidom import getDOMImplementation
import math


# Funciones de utilidad
def calcular_valor_escalonado(nivel_actual, valores_por_nivel):
    """Calcula un valor basado en niveles específicos."""
    niveles = sorted(valores_por_nivel.keys())
    for i, nivel in enumerate(niveles):
        if nivel_actual <= nivel:
            if i == 0:
                return valores_por_nivel[nivel]

            nivel_anterior = niveles[i - 1]
            valor_anterior = valores_por_nivel[nivel_anterior]
            valor_actual = valores_por_nivel[nivel]

            # Interpolación
            factor = (nivel_actual - nivel_anterior) / (nivel - nivel_anterior)
            return valor_anterior + (valor_actual - valor_anterior) * factor

    # Si es mayor que el último nivel
    return valores_por_nivel[niveles[-1]]


def cargar_jugadores():
    """Carga los datos de jugadores desde el archivo XML."""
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


def cargar_personajes():
    """Carga los datos de personajes desde el archivo XML."""
    try:
        dom = md.parse("personajes.xml")
        personajes = []
        for personaje_node in dom.getElementsByTagName("personaje"):
            personaje_id = personaje_node.getAttribute("id")
            nombre = personaje_node.getElementsByTagName("nombre")[0].firstChild.nodeValue
            elemento = personaje_node.getElementsByTagName("elemento")[0].firstChild.nodeValue
            rareza = int(personaje_node.getElementsByTagName("rareza")[0].firstChild.nodeValue)
            tipo_arma = personaje_node.getElementsByTagName("tipo_arma")[0].firstChild.nodeValue

            # Habilidades
            habilidades = {}
            habilidades_node = personaje_node.getElementsByTagName("habilidades")[0]
            for tipo_hab in ["normal", "elemental", "definitiva"]:
                hab_nodes = habilidades_node.getElementsByTagName(tipo_hab)
                if hab_nodes:
                    habilidades[tipo_hab] = hab_nodes[0].firstChild.nodeValue

            personajes.append({
                "id": personaje_id,
                "nombre": nombre,
                "elemento": elemento,
                "rareza": rareza,
                "tipo_arma": tipo_arma,
                "habilidades": habilidades
            })
        return personajes
    except Exception as e:
        print(f"Error al cargar personajes: {e}")
        return []


def cargar_armas_jugador():
    """Carga las armas de cada jugador desde el archivo XML."""
    try:
        dom = md.parse("inventario_armas.xml")
        armas_por_jugador = {}

        for jugador_node in dom.getElementsByTagName("jugador"):
            jugador_id = jugador_node.getAttribute("id")
            armas_jugador = {}

            for arma_node in jugador_node.getElementsByTagName("arma"):
                arma_id = arma_node.getAttribute("id")
                nombre = arma_node.getElementsByTagName("nombre")[0].firstChild.nodeValue
                tipo = arma_node.getElementsByTagName("tipo")[0].firstChild.nodeValue
                rareza = int(arma_node.getElementsByTagName("rareza")[0].firstChild.nodeValue)
                nivel = int(arma_node.getElementsByTagName("nivel")[0].firstChild.nodeValue)
                refinamiento = int(arma_node.getElementsByTagName("refinamiento")[0].firstChild.nodeValue)

                # Valores adicionales que podrían ser útiles
                ataque_base = float(arma_node.getElementsByTagName("ataque_base")[0].firstChild.nodeValue)
                stat_sec_node = arma_node.getElementsByTagName("stat_secundario")[0]
                stat_sec_tipo = stat_sec_node.getAttribute("tipo")
                stat_sec_valor = float(stat_sec_node.firstChild.nodeValue)

                armas_jugador[arma_id] = {
                    "id": arma_id,
                    "nombre": nombre,
                    "tipo": tipo,
                    "rareza": rareza,
                    "nivel": nivel,
                    "refinamiento": refinamiento,
                    "ataque_base": ataque_base,
                    "stat_secundario_tipo": stat_sec_tipo,
                    "stat_secundario_valor": stat_sec_valor,
                    "equipada": False  # Inicialmente no está equipada
                }

            armas_por_jugador[jugador_id] = armas_jugador

        return armas_por_jugador
    except Exception as e:
        print(f"Error al cargar armas por jugador: {e}")
        return {}


def cargar_artefactos_jugador():
    """Carga los artefactos de cada jugador desde el archivo XML."""
    try:
        dom = md.parse("inventario_artefactos.xml")
        artefactos_por_jugador = {}

        for jugador_node in dom.getElementsByTagName("jugador"):
            jugador_id = jugador_node.getAttribute("id")
            artefactos_jugador = {}

            for artefacto_node in jugador_node.getElementsByTagName("artefacto"):
                artefacto_id = artefacto_node.getAttribute("id")
                nombre = artefacto_node.getElementsByTagName("nombre")[0].firstChild.nodeValue
                tipo = artefacto_node.getElementsByTagName("tipo")[0].firstChild.nodeValue
                set_nombre = artefacto_node.getElementsByTagName("set")[0].firstChild.nodeValue
                rareza = int(artefacto_node.getElementsByTagName("rareza")[0].firstChild.nodeValue)
                nivel = int(artefacto_node.getElementsByTagName("nivel")[0].firstChild.nodeValue)

                stat_principal_node = artefacto_node.getElementsByTagName("stat_principal")[0]
                stat_principal_tipo = stat_principal_node.getAttribute("tipo")

                stats_secundarios = []
                for stat_node in artefacto_node.getElementsByTagName("stats_secundarios")[0].getElementsByTagName(
                        "stat"):
                    stat_tipo = stat_node.getAttribute("tipo")
                    valor = float(stat_node.firstChild.nodeValue)
                    stats_secundarios.append({"tipo": stat_tipo, "valor": valor})

                artefactos_jugador[artefacto_id] = {
                    "id": artefacto_id,
                    "nombre": nombre,
                    "tipo": tipo,
                    "set": set_nombre,
                    "rareza": rareza,
                    "nivel": nivel,
                    "stat_principal": stat_principal_tipo,
                    "stats_secundarios": stats_secundarios,
                    "equipado": False  # Inicialmente no está equipado
                }

            artefactos_por_jugador[jugador_id] = artefactos_jugador

        return artefactos_por_jugador
    except Exception as e:
        print(f"Error al cargar artefactos por jugador: {e}")
        return {}


# Generar un nivel para un personaje basado en el nivel del jugador
def generar_nivel_personaje(nivel_jugador):
    # Calcular el nivel máximo posible basado en el nivel del jugador
    nivel_max = min(90, nivel_jugador * 1.5)

    # Niveles comunes de personajes (puntos de ascensión)
    niveles_comunes = [1, 20, 40, 50, 60, 70, 80, 90]
    niveles_posibles = [n for n in niveles_comunes if n <= nivel_max]

    # Seleccionar un nivel base
    nivel_base = random.choice(niveles_posibles)

    # Agregar variación al nivel si no es 90 y no es el último nivel posible
    if nivel_base < 90 and niveles_posibles.index(nivel_base) < len(niveles_posibles) - 1:
        nivel_siguiente = niveles_posibles[niveles_posibles.index(nivel_base) + 1]
        variacion = random.randint(0, min(10, nivel_siguiente - nivel_base))
        return nivel_base + variacion
    else:
        return nivel_base


# Generar niveles de talentos basados en el nivel del personaje
def generar_niveles_talentos(nivel_personaje):
    # Nivel máximo de talento basado en nivel de personaje
    if nivel_personaje < 50:
        max_nivel_talento = 1
    elif nivel_personaje < 60:
        max_nivel_talento = 2
    elif nivel_personaje < 70:
        max_nivel_talento = 4
    elif nivel_personaje < 80:
        max_nivel_talento = 6
    elif nivel_personaje < 90:
        max_nivel_talento = 8
    else:
        max_nivel_talento = 10

    # Generar niveles para los tres talentos
    return {
        "normal": random.randint(1, max_nivel_talento),
        "elemental": random.randint(1, max_nivel_talento),
        "definitiva": random.randint(1, max_nivel_talento)
    }


# Generar constelaciones basadas en la rareza
def generar_constelaciones(rareza):
    if rareza == 5:
        # Personajes 5★ tienen menos constelaciones en promedio
        return random.choices([0, 1, 2, 3, 4, 5, 6], weights=[60, 20, 10, 5, 3, 1, 1])[0]
    else:
        # Personajes 4★ tienen más constelaciones en promedio
        return random.choices([0, 1, 2, 3, 4, 5, 6], weights=[40, 15, 10, 10, 10, 10, 5])[0]


# Asignar armas a personajes
def asignar_arma(personaje, armas_disponibles):
    # Filtrar armas por tipo compatible
    armas_compatibles = [arma_id for arma_id, arma in armas_disponibles.items()
                         if arma["tipo"] == personaje["tipo_arma"] and not arma["equipada"]]

    if armas_compatibles:
        # Priorizar armas de mayor rareza para personajes de mayor rareza
        armas_filtradas = [arma_id for arma_id in armas_compatibles
                           if armas_disponibles[arma_id]["rareza"] >= personaje["rareza"]]
        if not armas_filtradas:
            armas_filtradas = armas_compatibles

        # Seleccionar una arma al azar
        arma_id_seleccionada = random.choice(armas_filtradas)
        armas_disponibles[arma_id_seleccionada]["equipada"] = True
        return arma_id_seleccionada

    return None


# Asignar artefactos a personajes
def asignar_artefactos(personaje, artefactos_disponibles):
    artefactos_asignados = {}

    # Obtener todos los tipos de artefactos
    tipos_artefactos = ["Flor", "Pluma", "Reloj", "Caliz", "Corona"]

    # Intentar maximizar bonus de set
    sets_posibles = {}
    for artefacto_id, artefacto in artefactos_disponibles.items():
        if not artefacto["equipado"]:
            set_nombre = artefacto["set"]
            if set_nombre not in sets_posibles:
                sets_posibles[set_nombre] = []
            sets_posibles[set_nombre].append(artefacto_id)

    # Encontrar sets con más piezas disponibles
    sets_ordenados = sorted(sets_posibles.items(), key=lambda x: len(x[1]), reverse=True)

    set_principal = None
    set_secundario = None

    if sets_ordenados and len(sets_ordenados[0][1]) >= 4:
        # Si hay un set con al menos 4 piezas, usarlo como principal
        set_principal = sets_ordenados[0][0]
        if len(sets_ordenados) > 1:
            set_secundario = sets_ordenados[1][0]
    elif len(sets_ordenados) >= 2 and len(sets_ordenados[0][1]) >= 2 and len(sets_ordenados[1][1]) >= 2:
        # Si hay al menos dos sets con 2+ piezas, usarlos
        set_principal = sets_ordenados[0][0]
        set_secundario = sets_ordenados[1][0]
    elif sets_ordenados:
        # Usar el set con más piezas como principal
        set_principal = sets_ordenados[0][0]

    # Asignar artefactos por tipo
    for tipo in tipos_artefactos:
        artefactos_tipo = {id: a for id, a in artefactos_disponibles.items()
                           if a["tipo"] == tipo and not a["equipado"]}

        if not artefactos_tipo:
            continue

        # Priorizar artefactos del set principal o secundario
        artefactos_set_principal = {id: a for id, a in artefactos_tipo.items() if a["set"] == set_principal}
        artefactos_set_secundario = {id: a for id, a in artefactos_tipo.items() if a["set"] == set_secundario}

        artefacto_id_seleccionado = None

        if artefactos_set_principal and (len([id for id in artefactos_asignados.values()
                                              if artefactos_disponibles[id]["set"] == set_principal]) < 4):
            # Priorizar completar el set principal hasta 4 piezas
            artefacto_id_seleccionado = max(artefactos_set_principal.keys(),
                                            key=lambda id: artefactos_disponibles[id]["nivel"])
        elif artefactos_set_secundario and set_secundario and not any(artefactos_disponibles[id]["tipo"] == tipo
                                                                      and artefactos_disponibles[id][
                                                                          "set"] == set_secundario
                                                                      for id in artefactos_asignados.values()):
            # Completar el set secundario con 2 piezas
            artefacto_id_seleccionado = max(artefactos_set_secundario.keys(),
                                            key=lambda id: artefactos_disponibles[id]["nivel"])
        else:
            # Seleccionar el mejor artefacto disponible (mayor nivel y rareza)
            artefacto_id_seleccionado = max(artefactos_tipo.keys(),
                                            key=lambda id: (artefactos_disponibles[id]["nivel"],
                                                            artefactos_disponibles[id]["rareza"]))

        artefactos_disponibles[artefacto_id_seleccionado]["equipado"] = True
        artefactos_asignados[tipo] = artefacto_id_seleccionado

    # Retornar IDs de artefactos asignados
    return artefactos_asignados


# Función principal para generar el inventario de personajes
def generar_inventario_personajes():
    # Cargar datos
    jugadores = cargar_jugadores()
    personajes_data = cargar_personajes()
    armas_por_jugador = cargar_armas_jugador()
    artefactos_por_jugador = cargar_artefactos_jugador()

    # Crear documento XML
    impl = getDOMImplementation()
    doc = impl.createDocument(None, "inventario_personajes", None)
    root = doc.documentElement

    # Para cada jugador, generar su inventario de personajes
    for jugador in jugadores:
        jugador_id = jugador["id"]
        nivel_jugador = jugador["nivel"]

        jugador_node = doc.createElement("jugador")
        jugador_node.setAttribute("id", jugador_id)
        jugador_node.setAttribute("nombre", jugador["nombre"])

        # Determinar cuántos personajes tiene este jugador
        num_personajes_5star = random.randint(1, min(10, nivel_jugador // 5))
        num_personajes_4star = random.randint(5, min(20, nivel_jugador // 3))

        # Seleccionar personajes para este jugador
        personajes_5star = [p for p in personajes_data if p["rareza"] == 5]
        personajes_4star = [p for p in personajes_data if p["rareza"] == 4]

        if len(personajes_5star) > num_personajes_5star:
            personajes_5star = random.sample(personajes_5star, num_personajes_5star)

        if len(personajes_4star) > num_personajes_4star:
            personajes_4star = random.sample(personajes_4star, num_personajes_4star)

        personajes_jugador = personajes_5star + personajes_4star

        # Obtener armas y artefactos disponibles
        armas_jugador = armas_por_jugador.get(jugador_id, {})
        artefactos_jugador = artefactos_por_jugador.get(jugador_id, {})

        # Generar nodo de personajes
        personajes_node = doc.createElement("personajes")

        for i, personaje_data in enumerate(personajes_jugador):
            personaje_node = doc.createElement("personaje")
            personaje_node.setAttribute("id", str(i + 1))

            # ID del personaje base
            id_personaje = doc.createElement("id_personaje")
            id_personaje.appendChild(doc.createTextNode(personaje_data["id"]))
            personaje_node.appendChild(id_personaje)

            # Nombre
            nombre = doc.createElement("nombre")
            nombre.appendChild(doc.createTextNode(personaje_data["nombre"]))
            personaje_node.appendChild(nombre)

            # Elemento
            elemento = doc.createElement("elemento")
            elemento.appendChild(doc.createTextNode(personaje_data["elemento"]))
            personaje_node.appendChild(elemento)

            # Rareza
            rareza = doc.createElement("rareza")
            rareza.appendChild(doc.createTextNode(str(personaje_data["rareza"])))
            personaje_node.appendChild(rareza)

            # Nivel
            nivel_value = generar_nivel_personaje(nivel_jugador)
            nivel = doc.createElement("nivel")
            nivel.appendChild(doc.createTextNode(str(nivel_value)))
            personaje_node.appendChild(nivel)

            # Niveles de talentos
            niveles_talentos = generar_niveles_talentos(nivel_value)
            talentos_node = doc.createElement("talentos")

            for tipo_talento, nivel_talento in niveles_talentos.items():
                talento = doc.createElement(tipo_talento)
                talento.appendChild(doc.createTextNode(str(nivel_talento)))
                talentos_node.appendChild(talento)

            personaje_node.appendChild(talentos_node)

            # Constelaciones
            const_value = generar_constelaciones(personaje_data["rareza"])
            constelaciones = doc.createElement("constelaciones")
            constelaciones.appendChild(doc.createTextNode(str(const_value)))
            personaje_node.appendChild(constelaciones)

            # Asignar arma
            id_arma = asignar_arma(personaje_data, armas_jugador)
            if id_arma:
                arma_info = armas_jugador[id_arma]
                arma_node = doc.createElement("arma_equipada")
                arma_node.setAttribute("id", str(id_arma))

                # Nombre del arma
                arma_nombre = doc.createElement("nombre")
                arma_nombre.appendChild(doc.createTextNode(arma_info["nombre"]))
                arma_node.appendChild(arma_nombre)

                # Nivel del arma
                arma_nivel = doc.createElement("nivel")
                arma_nivel.appendChild(doc.createTextNode(str(arma_info["nivel"])))
                arma_node.appendChild(arma_nivel)

                personaje_node.appendChild(arma_node)

            # Asignar artefactos
            artefactos_asignados = asignar_artefactos(personaje_data, artefactos_jugador)
            if artefactos_asignados:
                artefactos_node = doc.createElement("artefactos_equipados")

                for tipo, id_artefacto in artefactos_asignados.items():
                    artefacto_info = artefactos_jugador[id_artefacto]

                    artefacto_node = doc.createElement(tipo.lower())
                    artefacto_node.setAttribute("id", str(id_artefacto))

                    # Nombre del artefacto
                    artefacto_nombre = doc.createElement("nombre")
                    artefacto_nombre.appendChild(doc.createTextNode(artefacto_info["nombre"]))
                    artefacto_node.appendChild(artefacto_nombre)

                    # Nivel del artefacto
                    artefacto_nivel = doc.createElement("nivel")
                    artefacto_nivel.appendChild(doc.createTextNode(str(artefacto_info["nivel"])))
                    artefacto_node.appendChild(artefacto_nivel)

                    # Stat principal
                    stat_principal = doc.createElement("stat_principal")
                    stat_principal.setAttribute("tipo", artefacto_info["stat_principal"])
                    stat_principal.appendChild(doc.createTextNode(artefacto_info["stat_principal"]))
                    artefacto_node.appendChild(stat_principal)

                    # Stats secundarios
                    stats_secundarios = doc.createElement("stats_secundarios")
                    for stat in artefacto_info["stats_secundarios"]:
                        stat_node = doc.createElement("stat")
                        stat_node.setAttribute("tipo", stat["tipo"])
                        stat_node.appendChild(doc.createTextNode(str(stat["valor"])))
                        stats_secundarios.appendChild(stat_node)
                    artefacto_node.appendChild(stats_secundarios)

                    artefactos_node.appendChild(artefacto_node)

                personaje_node.appendChild(artefactos_node)

            personajes_node.appendChild(personaje_node)

        jugador_node.appendChild(personajes_node)
        root.appendChild(jugador_node)

    # Guardar documento
    with open("inventario_personajes.xml", "w", encoding="utf-8") as f:
        f.write(doc.toprettyxml(indent="  "))

    print("Archivo inventario_personajes.xml generado con éxito")


# Ejecutar función principal
if __name__ == "__main__":
    generar_inventario_personajes()