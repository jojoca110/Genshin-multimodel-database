import random
from datetime import datetime, timedelta
import xml.dom.minidom as md
from xml.dom.minidom import getDOMImplementation
import math


# Cargar datos de jugadores con sus personajes, armas y artefactos
def cargar_jugadores_con_personajes():
    jugadores = {}

    try:
        # Cargar jugadores básicos
        dom_jugadores = md.parse("jugadores.xml")
        for jugador_node in dom_jugadores.getElementsByTagName("jugador"):
            jugador_id = jugador_node.getAttribute("id")
            nombre = jugador_node.getElementsByTagName("nombre_usuario")[0].firstChild.nodeValue
            nivel = int(jugador_node.getElementsByTagName("nivel")[0].firstChild.nodeValue)

            jugadores[jugador_id] = {
                "id": jugador_id,
                "nombre": nombre,
                "nivel": nivel,
                "personajes": [],
                "armas": {},
                "artefactos": {}
            }

        # Cargar personajes de cada jugador
        dom_inventario = md.parse("inventario_personajes.xml")
        for jugador_node in dom_inventario.getElementsByTagName("jugador"):
            jugador_id = jugador_node.getAttribute("id")
            if jugador_id not in jugadores:
                continue

            for personaje_node in jugador_node.getElementsByTagName("personaje"):
                personaje_id = personaje_node.getAttribute("id")
                nivel = int(personaje_node.getElementsByTagName("nivel")[0].firstChild.nodeValue)
                nombre = personaje_node.getElementsByTagName("nombre")[0].firstChild.nodeValue
                elemento = personaje_node.getElementsByTagName("elemento")[0].firstChild.nodeValue
                rareza = int(personaje_node.getElementsByTagName("rareza")[0].firstChild.nodeValue)

                # Talentos
                talentos_node = personaje_node.getElementsByTagName("talentos")[0]
                talentos = {}
                for tipo_talento in ["normal", "elemental", "definitiva"]:
                    talent_nodes = talentos_node.getElementsByTagName(tipo_talento)
                    if talent_nodes:
                        talentos[tipo_talento] = int(talent_nodes[0].firstChild.nodeValue)

                # Constelaciones
                constelaciones = 0
                const_nodes = personaje_node.getElementsByTagName("constelaciones")
                if const_nodes:
                    constelaciones = int(const_nodes[0].firstChild.nodeValue)

                # Arma equipada
                arma_id = None
                arma_nodes = personaje_node.getElementsByTagName("arma_equipada")
                if arma_nodes:
                    arma_id = arma_nodes[0].getAttribute("id")

                # Artefactos equipados
                artefactos = {}
                artefactos_node = personaje_node.getElementsByTagName("artefactos_equipados")
                if artefactos_node:
                    for tipo in ["flor", "pluma", "reloj", "caliz", "corona"]:
                        tipo_nodes = artefactos_node[0].getElementsByTagName(tipo)
                        if tipo_nodes:
                            artefactos[tipo] = tipo_nodes[0].getAttribute("id")

                personaje = {
                    "id": personaje_id,
                    "nombre": nombre,
                    "elemento": elemento,
                    "rareza": rareza,
                    "nivel": nivel,
                    "talentos": talentos,
                    "constelaciones": constelaciones,
                    "arma_id": arma_id,
                    "artefactos": artefactos
                }

                jugadores[jugador_id]["personajes"].append(personaje)

        # Cargar armas
        dom_armas = md.parse("inventario_armas.xml")
        for jugador_node in dom_armas.getElementsByTagName("jugador"):
            jugador_id = jugador_node.getAttribute("id")
            if jugador_id not in jugadores:
                continue

            for arma_node in jugador_node.getElementsByTagName("arma"):
                arma_id = arma_node.getAttribute("id")

                jugadores[jugador_id]["armas"][arma_id] = {
                    "id": arma_id,
                    "nombre": arma_node.getElementsByTagName("nombre")[0].firstChild.nodeValue,
                    "tipo": arma_node.getElementsByTagName("tipo")[0].firstChild.nodeValue,
                    "rareza": int(arma_node.getElementsByTagName("rareza")[0].firstChild.nodeValue),
                    "nivel": int(arma_node.getElementsByTagName("nivel")[0].firstChild.nodeValue),
                    "refinamiento": int(arma_node.getElementsByTagName("refinamiento")[0].firstChild.nodeValue)
                }

        # Cargar artefactos
        dom_artefactos = md.parse("inventario_artefactos.xml")
        for jugador_node in dom_artefactos.getElementsByTagName("jugador"):
            jugador_id = jugador_node.getAttribute("id")
            if jugador_id not in jugadores:
                continue

            for artefacto_node in jugador_node.getElementsByTagName("artefacto"):
                artefacto_id = artefacto_node.getAttribute("id")

                # Obtener stats secundarios
                stats_secundarios = []
                stats_node = artefacto_node.getElementsByTagName("stats_secundarios")[0]
                for stat_node in stats_node.getElementsByTagName("stat"):
                    stat_tipo = stat_node.getAttribute("tipo")
                    valor = float(stat_node.firstChild.nodeValue)
                    stats_secundarios.append({"tipo": stat_tipo, "valor": valor})

                jugadores[jugador_id]["artefactos"][artefacto_id] = {
                    "id": artefacto_id,
                    "nombre": artefacto_node.getElementsByTagName("nombre")[0].firstChild.nodeValue,
                    "tipo": artefacto_node.getElementsByTagName("tipo")[0].firstChild.nodeValue,
                    "set": artefacto_node.getElementsByTagName("set")[0].firstChild.nodeValue,
                    "rareza": int(artefacto_node.getElementsByTagName("rareza")[0].firstChild.nodeValue),
                    "nivel": int(artefacto_node.getElementsByTagName("nivel")[0].firstChild.nodeValue),
                    "stat_principal": artefacto_node.getElementsByTagName("stat_principal")[0].getAttribute("tipo"),
                    "stats_secundarios": stats_secundarios
                }

    except Exception as e:
        print(f"Error cargando datos: {e}")

    return jugadores


# Función para calcular la fuerza de un personaje
def calcular_fuerza_personaje(personaje, arma, artefactos):
    # Nivel base
    fuerza = personaje["nivel"] * 10

    # Rareza
    fuerza += (personaje["rareza"] - 3) * 50  # 4★ = +50, 5★ = +100

    # Constelaciones
    fuerza += personaje["constelaciones"] * 15

    # Talentos
    for nivel_talento in personaje["talentos"].values():
        fuerza += nivel_talento * 5

    # Arma
    if arma:
        fuerza += arma["nivel"] * 2
        fuerza += arma["rareza"] * 10
        fuerza += arma["refinamiento"] * 5

    # Artefactos
    if artefactos:
        # Calcular bonus de set
        sets_count = {}
        for artefacto in artefactos.values():
            set_name = artefacto["set"]
            sets_count[set_name] = sets_count.get(set_name, 0) + 1

        # Aplicar bonus por conjuntos de artefactos (2 piezas y 4 piezas)
        for set_name, count in sets_count.items():
            if count >= 2:
                fuerza += 30  # Bonus por 2 piezas
            if count >= 4:
                fuerza += 60  # Bonus adicional por 4 piezas

        # Sumar puntos por cada artefacto
        for artefacto in artefactos.values():
            fuerza += artefacto["nivel"] * 3
            fuerza += artefacto["rareza"] * 5

            # Bonus por stats secundarios de calidad
            for stat in artefacto["stats_secundarios"]:
                if stat["tipo"] in ["CRIT Rate%", "CRIT DMG%", "ATK%", "Elemental DMG%"]:
                    fuerza += 5

    return fuerza


# Función para cargar dominios y sus sets
def cargar_dominios():
    try:
        # Intentar cargar desde sets_artefactos.xml si existe
        try:
            dom = md.parse("sets_artefactos.xml")
            sets_por_dominio = {}

            # Construir mapa de sets
            sets_info = {}
            for set_node in dom.getElementsByTagName("set"):
                set_id = set_node.getAttribute("id")
                set_nombre = set_node.getElementsByTagName("nombre")[0].firstChild.nodeValue
                sets_info[set_nombre] = set_id

            # Dominios y sus sets
            dominios = {
                "Dominio de Guyun": {
                    "sets": ["Petra Arcaica", "Retroceso del Meteorito"],
                    "elemento_recomendado": "Electro",
                },
                "Jardín Estival": {
                    "sets": ["Furia del Trueno", "Domador de Truenos"],
                    "elemento_recomendado": "Pyro",
                },
                "Pico de Vindagnyr": {
                    "sets": ["Nómada del Invierno", "Corazón de las Profundidades"],
                    "elemento_recomendado": "Pyro",
                },
                "Guardia de la Montaña": {
                    "sets": ["Tenacidad de la Geoarmada", "Llamas Albinas"],
                    "elemento_recomendado": "Hydro",
                },
                "Valle de los Recuerdos": {
                    "sets": ["Sombra Verde Esmeralda", "Doncella Amada"],
                    "elemento_recomendado": "Cryo",
                },
                "Palacio Oculto de la Fórmula de Zhou": {
                    "sets": ["Bruja Carmesí en Llamas", "Virtuoso Corredor de Lava"],
                    "elemento_recomendado": "Hydro",
                },
                "Estanque Claro y Caverna de la Montaña": {
                    "sets": ["Caballería Sanguinaria", "Ritual Antiguo de la Nobleza"],
                    "elemento_recomendado": "Geo",
                },
                "Valle entre Montañas": {
                    "sets": ["Deceso del Cinabrio", "Eco del Sacrificio"],
                    "elemento_recomendado": "Electro",
                },
                "Estupa Pratyekabuddha": {
                    "sets": ["Recuerdos del Bosque", "Sueños Áureos"],
                    "elemento_recomendado": "Cryo",
                },
                "Aureópoli": {
                    "sets": ["Épica del Pabellón del Desierto", "Flor Olvidada del Paraíso"],
                    "elemento_recomendado": "Anemo",
                },
                "Fortaleza Hierrofundido": {
                    "sets": ["Sueño de la Ninfa", "Fulgor de Vorukasha"],
                    "elemento_recomendado": "Dendro",
                },
                "Teatro Apagado": {
                    "sets": ["Fragmento de la Armonía Fantasiosa", "Ensoñación Inacabada"],
                    "elemento_recomendado": "Geo",
                },
                "Terminación del Pecado": {
                    "sets": ["Cazador Fantasmal", "Compañía Dorada"],
                    "elemento_recomendado": "Hydro",
                },
                "Urbe de las Cascadas": {
                    "sets": ["Son de Antaño", "Murmullo del Bosque Reverberante"],
                    "elemento_recomendado": "Geo",
                },
                "Jardín de otoño": {
                    "sets": ["Reminiscencia de la Purificación", "Emblema del Destino"],
                    "elemento_recomendado": "Cryo",
                },
                "Corte de la Hibernación": {
                    "sets": ["Cáscara de Sueños Opulentos", "Perla Oceánica"],
                    "elemento_recomendado": "Electro",
                },
                "Santuario de los Espíritus Iridiscentes": {
                    "sets": ["Pergamino del Héroe de la Ciudad de las Cenizas", "Códice de Obsidiana"],
                    "elemento_recomendado": "Pyro",
                },
                "Muelle de Mampostería Abandonado": {
                    "sets": ["Juramento de la Noche", "Réquiem del Corredor"],
                    "elemento_recomendado": "Anemo"
                }
            }

            return dominios

        except Exception as e:
            print(f"Error cargando sets_artefactos.xml: {e}")
            # Usar datos predefinidos si no hay archivo
            return {
                "Dominio de Guyun": {
                    "sets": ["Petra Arcaica", "Retroceso del Meteorito"],
                    "elemento_recomendado": "Electro",
                },
                "Jardín Estival": {
                    "sets": ["Furia del Trueno", "Domador de Truenos"],
                    "elemento_recomendado": "Pyro",
                },
                "Pico de Vindagnyr": {
                    "sets": ["Nómada del Invierno", "Corazón de las Profundidades"],
                    "elemento_recomendado": "Pyro",
                },
                "Guardia de la Montaña": {
                    "sets": ["Tenacidad de la Geoarmada", "Llamas Albinas"],
                    "elemento_recomendado": "Hydro",
                },
                "Valle de los Recuerdos": {
                    "sets": ["Sombra Verde Esmeralda", "Doncella Amada"],
                    "elemento_recomendado": "Cryo",
                },
                "Palacio Oculto de la Fórmula de Zhou": {
                    "sets": ["Bruja Carmesí en Llamas", "Virtuoso Corredor de Lava"],
                    "elemento_recomendado": "Hydro",
                },
                "Estanque Claro y Caverna de la Montaña": {
                    "sets": ["Caballería Sanguinaria", "Ritual Antiguo de la Nobleza"],
                    "elemento_recomendado": "Geo",
                },
                "Valle entre Montañas": {
                    "sets": ["Deceso del Cinabrio", "Eco del Sacrificio"],
                    "elemento_recomendado": "Electro",
                }
            }
    except Exception as e:
        print(f"Error cargando dominios: {e}")
        return {}


# Tipos de artefactos
tipos_artefactos = ["Flor", "Pluma", "Reloj", "Cáliz", "Corona"]


# Función para fecha aleatoria
def fecha_aleatoria():
    dias_atras = random.randint(0, 30)
    fecha = datetime.now() - timedelta(days=dias_atras)
    return fecha.strftime("%Y-%m-%d")


# Función para calcular probabilidad de victoria
def calcular_prob_victoria(personajes_equipo, elemento_recomendado, nivel_jugador):
    # Contar cuántos personajes tienen el elemento recomendado
    contador_elemento = sum(1 for p in personajes_equipo if p["elemento"] == elemento_recomendado)

    # Calcular fuerza total del equipo
    fuerza_total = sum(p["fuerza"] for p in personajes_equipo)

    # Nivel de dificultad base por dominio (basado en mundo del jugador y nivel de los personajes)
    nivel_medio = sum(p["nivel"] for p in personajes_equipo) / len(personajes_equipo)

    # Dificultad base adaptada al nivel del equipo
    dificultad_base = nivel_medio * 40

    # Calcular probabilidad basada en fuerza vs dificultad y bonus de elemento
    prob_base = min(0.9, max(0.2, fuerza_total / dificultad_base))

    # Ajustar por elementos recomendados
    prob_final = prob_base + (contador_elemento * 0.1)

    # Considerar también el nivel del jugador
    nivel_jugador_factor = min(1.2, max(0.8, nivel_jugador / 50))
    prob_final *= nivel_jugador_factor

    return min(0.95, max(0.05, prob_final))


# Función para generar un nuevo artefacto
def generar_artefacto(id_artefacto, set_nombre, rareza=5):
    tipo_artefacto = random.choice(tipos_artefactos)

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
    elif tipo_artefacto == "Cáliz":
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

    # Generar substats iniciales (3 o 4 para nivel 0)
    tiene_4_substats = random.random() < 0.2  # 20% de probabilidad de tener 4 substats iniciales
    num_substats = 4 if tiene_4_substats else 3

    # Opciones de substats
    opciones_substats = ["HP", "ATK", "DEF", "HP%", "ATK%", "DEF%", "EM", "ER%", "CRIT Rate%", "CRIT DMG%"]

    # Filtrar para no duplicar stat principal
    if stat_principal in opciones_substats:
        opciones_substats.remove(stat_principal)

    # Seleccionar substats aleatorios
    substats = []
    for _ in range(num_substats):
        if not opciones_substats:
            break

        stat_tipo = random.choice(opciones_substats)
        opciones_substats.remove(stat_tipo)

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

        valor = random.choice(substat_values[stat_tipo])
        substats.append({"tipo": stat_tipo, "valor": round(valor, 1)})

    return {
        "id": id_artefacto,
        "nombre": f"{tipo_artefacto} de {set_nombre}",
        "tipo": tipo_artefacto,
        "set": set_nombre,
        "rareza": rareza,
        "nivel": 0,  # Artefactos nuevos empiezan en nivel 0
        "stat_principal": stat_principal,
        "stats_secundarios": substats
    }


# Función para generar un combate
def generar_combate(id_combate, jugador, dominios):
    # Seleccionar dominio aleatorio
    nombre_dominio = random.choice(list(dominios.keys()))
    info_dominio = dominios[nombre_dominio]

    # Calcular la fuerza de cada personaje en el juego
    for personaje in jugador["personajes"]:
        arma = jugador["armas"].get(personaje["arma_id"], None)

        artefactos_personaje = {}
        for tipo, artefacto_id in personaje["artefactos"].items():
            if artefacto_id in jugador["artefactos"]:
                artefactos_personaje[tipo] = jugador["artefactos"][artefacto_id]

        personaje["fuerza"] = calcular_fuerza_personaje(personaje, arma, artefactos_personaje)

    # Seleccionar 4 personajes aleatorios para el equipo, priorizando los más fuertes
    personajes_disponibles = sorted(jugador["personajes"], key=lambda p: p["fuerza"], reverse=True)
    # Priorizar los mejores, pero permitir algo de variedad
    if len(personajes_disponibles) > 8:
        # 75% de probabilidad de seleccionar personajes entre los 8 mejores
        personajes_candidatos = random.choices(
            [personajes_disponibles[:8], personajes_disponibles[8:]],
            weights=[0.75, 0.25]
        )[0]
    else:
        personajes_candidatos = personajes_disponibles

    # Asegurar que tenemos al menos 4 personajes
    if len(personajes_candidatos) < 4:
        personajes_candidatos = personajes_disponibles

    # Seleccionar equipo
    if len(personajes_candidatos) > 4:
        equipo = random.sample(personajes_candidatos, 4)
    else:
        equipo = personajes_candidatos

    # Calcular probabilidad de victoria
    prob_victoria = calcular_prob_victoria(equipo, info_dominio["elemento_recomendado"], int(jugador["nivel"]))

    # Determinar si ganó o perdió
    es_victoria = random.random() < prob_victoria

    # Generar tiempo de combate
    if es_victoria:
        tiempo_combate = random.randint(60, 180) if random.random() < 0.7 else random.randint(180, 300)
    else:
        tiempo_combate = random.randint(240, 300)

    # Generar resina gastada
    resina_gastada = random.choice([20, 40]) if es_victoria else 0

    # Generar recompensas (artefactos) si ganó
    recompensas = []
    if es_victoria:
        # Determinar número de artefactos 5★ según resina
        if resina_gastada == 20:
            num_artefactos_5star = 1 if random.random() > 0.2 else 2
        else:
            prob = random.random()
            if prob < 0.6:
                num_artefactos_5star = 2
            elif prob < 0.9:
                num_artefactos_5star = 3
            else:
                num_artefactos_5star = 4

        # Generar artefactos nuevos
        for i in range(num_artefactos_5star):
            set_nombre = random.choice(info_dominio["sets"])
            id_artefacto = f"{id_combate}_{i + 1}"  # ID único para este artefacto
            artefacto = generar_artefacto(id_artefacto, set_nombre)
            recompensas.append(artefacto)

        # Mora
        mora_cantidad = random.randint(2000, 2500) * (resina_gastada // 20)
    else:
        mora_cantidad = 0

    # Crear nodo de combate
    combate = {
        "id": id_combate,
        "jugador_id": jugador["id"],
        "jugador_nombre": jugador["nombre"],
        "fecha": fecha_aleatoria(),
        "dominio": nombre_dominio,
        "tipo": "Artefactos",
        "equipo": equipo,
        "tiempo": tiempo_combate,
        "resultado": "Victoria" if es_victoria else "Derrota",
        "resina_gastada": resina_gastada,
        "recompensas": {
            "artefactos": recompensas,
            "mora": mora_cantidad
        }
    }

    return combate


# Función para generar y guardar combates
def generar_combates_xml():
    # Cargar datos
    jugadores = cargar_jugadores_con_personajes()
    dominios = cargar_dominios()

    # Crear documento XML
    impl = getDOMImplementation()
    doc = impl.createDocument(None, "combates", None)
    root = doc.documentElement

    # Generar combates
    id_combate = 1
    total_combates = 0

    # Continuar hasta generar al menos 100 combates
    while total_combates < 100:
        for jugador_id, jugador in jugadores.items():
            # Generar entre 5 y 15 combates por jugador
            num_combates = random.randint(5, 15)

            for _ in range(num_combates):
                if total_combates >= 100:
                    break

                combate = generar_combate(id_combate, jugador, dominios)

                # Crear nodo de combate
                combate_node = doc.createElement("combate")
                combate_node.setAttribute("id", str(combate["id"]))

                # Jugador
                jugador_node = doc.createElement("jugador")
                jugador_node.appendChild(doc.createTextNode(combate["jugador_nombre"]))
                combate_node.appendChild(jugador_node)

                # Fecha
                fecha_node = doc.createElement("fecha")
                fecha_node.appendChild(doc.createTextNode(combate["fecha"]))
                combate_node.appendChild(fecha_node)

                # Dominio
                dominio_node = doc.createElement("dominio")
                dominio_node.appendChild(doc.createTextNode(combate["dominio"]))
                combate_node.appendChild(dominio_node)

                # Tipo
                tipo_node = doc.createElement("tipo")
                tipo_node.appendChild(doc.createTextNode(combate["tipo"]))
                combate_node.appendChild(tipo_node)

                # Equipo
                equipo_node = doc.createElement("equipo")
                for personaje in combate["equipo"]:
                    personaje_node = doc.createElement("personaje")
                    personaje_node.setAttribute("elemento", personaje["elemento"])
                    personaje_node.appendChild(doc.createTextNode(personaje["nombre"]))
                    equipo_node.appendChild(personaje_node)
                combate_node.appendChild(equipo_node)

                # Tiempo
                tiempo_node = doc.createElement("tiempo")
                tiempo_node.appendChild(doc.createTextNode(str(combate["tiempo"])))
                combate_node.appendChild(tiempo_node)

                # Resultado
                resultado_node = doc.createElement("resultado")
                resultado_node.appendChild(doc.createTextNode(combate["resultado"]))
                combate_node.appendChild(resultado_node)

                # Resina gastada (solo si es victoria)
                if combate["resultado"] == "Victoria":
                    resina_node = doc.createElement("resina_gastada")
                    resina_node.appendChild(doc.createTextNode(str(combate["resina_gastada"])))
                    combate_node.appendChild(resina_node)

                    # Recompensas
                    recompensas_node = doc.createElement("recompensas")

                    # Artefactos
                    for artefacto in combate["recompensas"]["artefactos"]:
                        artefacto_node = doc.createElement("artefacto")
                        artefacto_node.setAttribute("id", str(artefacto["id"]))
                        artefacto_node.setAttribute("rareza", str(artefacto["rareza"]))
                        artefacto_node.setAttribute("tipo", artefacto["tipo"])
                        artefacto_node.setAttribute("set", artefacto["set"])
                        artefacto_node.setAttribute("nombre", artefacto["nombre"])
                        artefacto_node.setAttribute("nivel", str(artefacto["nivel"]))

                        # Stat principal
                        stat_principal_node = doc.createElement("stat_principal")
                        stat_principal_node.setAttribute("tipo", artefacto["stat_principal"])
                        stat_principal_node.appendChild(doc.createTextNode(artefacto["stat_principal"]))
                        artefacto_node.appendChild(stat_principal_node)

                        # Stats secundarios
                        stats_secundarios_node = doc.createElement("stats_secundarios")
                        for stat in artefacto["stats_secundarios"]:
                            stat_node = doc.createElement("stat")
                            stat_node.setAttribute("tipo", stat["tipo"])
                            stat_node.appendChild(doc.createTextNode(str(stat["valor"])))
                            stats_secundarios_node.appendChild(stat_node)
                        artefacto_node.appendChild(stats_secundarios_node)

                        recompensas_node.appendChild(artefacto_node)

                    # Mora
                    mora_node = doc.createElement("mora")
                    mora_node.appendChild(doc.createTextNode(str(combate["recompensas"]["mora"])))
                    recompensas_node.appendChild(mora_node)

                    combate_node.appendChild(recompensas_node)

                root.appendChild(combate_node)
                id_combate += 1
                total_combates += 1

    # Guardar archivo XML
    with open("combates.xml", "w", encoding="utf-8") as f:
        f.write(doc.toprettyxml(indent="  "))

    print(f"Archivo combates.xml generado con éxito con {total_combates} combates")


# Ejecutar la función principal
if __name__ == "__main__":
    generar_combates_xml()