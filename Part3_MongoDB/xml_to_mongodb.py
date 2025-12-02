import xml.dom.minidom as md
import json
import os
import random
from datetime import datetime, timedelta


# Clase sustituta para ObjectId si no está instalada bson
class SimpleObjectId:
    def __init__(self):
        self.id = f"id_{random.randint(10000, 99999)}_{int(datetime.now().timestamp())}"

    def __str__(self):
        return self.id

    def __repr__(self):
        return f"ObjectId('{self.id}')"


# Intentar importar bson, si falla usar el sustituto
try:
    from bson import ObjectId
except ImportError:
    print("La biblioteca 'bson' no está instalada. Usando un generador de ID simple en su lugar.")
    ObjectId = SimpleObjectId


# Función para convertir ObjectId a formato serializable
def json_serial(obj):
    if isinstance(obj, ObjectId):
        return str(obj)
    raise TypeError(f"Type {type(obj)} not serializable")


# Función para procesar jugadores
def process_players(xml_file):
    try:
        dom = md.parse(xml_file)
        players = []
        player_map = {}

        for player_xml in dom.getElementsByTagName("jugador"):
            player_id = ObjectId()
            xml_id = player_xml.getAttribute("id")
            player_map[xml_id] = player_id

            player = {
                "_id": player_id,
                "uid": f"8{random.randint(10000000, 99999999)}",
                "username": player_xml.getElementsByTagName("nombre_usuario")[0].firstChild.nodeValue,
                "level": int(player_xml.getElementsByTagName("nivel")[0].firstChild.nodeValue),
                "world_level": int(player_xml.getElementsByTagName("mundo_nivel")[0].firstChild.nodeValue),
                "resources": {
                    "mora": random.randint(500000, 5000000),
                    "primogems": random.randint(0, 20000),
                    "resin": random.randint(0, 160)
                },
                "registration_date": player_xml.getElementsByTagName("fecha_registro")[0].firstChild.nodeValue,
                "last_login": player_xml.getElementsByTagName("ultima_conexion")[0].firstChild.nodeValue,
                "characters_count": 0,
                "weapons_count": 0,
                "artifacts_count": 0
            }

            players.append(player)

        return players, player_map
    except Exception as e:
        print(f"Error al procesar jugadores: {e}")
        return [], {}


# Función para cargar personajes base y armas
def load_base_characters(xml_file):
    try:
        dom = md.parse(xml_file)
        characters = {}

        for char_xml in dom.getElementsByTagName("personaje"):
            char_id = char_xml.getAttribute("id")

            # Datos básicos del personaje
            char_data = {
                "id": int(char_id),
                "name": char_xml.getElementsByTagName("nombre")[0].firstChild.nodeValue,
                "element": char_xml.getElementsByTagName("elemento")[0].firstChild.nodeValue,
                "rarity": int(char_xml.getElementsByTagName("rareza")[0].firstChild.nodeValue),
                "weapon_type": char_xml.getElementsByTagName("tipo_arma")[0].firstChild.nodeValue,
                "region": char_xml.getElementsByTagName("region")[0].firstChild.nodeValue
            }

            # Intentar obtener habilidades si existen
            habilidades_nodes = char_xml.getElementsByTagName("habilidades")
            if habilidades_nodes and habilidades_nodes[0].childNodes:
                char_data["skills"] = {}
                for skill_type in ["normal", "elemental", "definitiva"]:
                    skill_nodes = habilidades_nodes[0].getElementsByTagName(skill_type)
                    if skill_nodes and skill_nodes[0].firstChild:
                        char_data["skills"][skill_type] = skill_nodes[0].firstChild.nodeValue

            characters[char_id] = char_data

        return characters
    except Exception as e:
        print(f"Error al cargar personajes base: {e}")
        return {}


def load_base_weapons(xml_file):
    try:
        dom = md.parse(xml_file)
        weapons = {}

        for weapon_xml in dom.getElementsByTagName("arma"):
            weapon_id = weapon_xml.getAttribute("id")

            weapons[weapon_id] = {
                "id": int(weapon_id),
                "name": weapon_xml.getElementsByTagName("nombre")[0].firstChild.nodeValue,
                "type": weapon_xml.getElementsByTagName("tipo_arma")[0].firstChild.nodeValue,
                "rarity": int(weapon_xml.getElementsByTagName("rareza")[0].firstChild.nodeValue),
                "base_atk_1": float(weapon_xml.getElementsByTagName("ataque_base_1")[0].firstChild.nodeValue),
                "base_atk_90": float(weapon_xml.getElementsByTagName("ataque_base_90")[0].firstChild.nodeValue),
                "secondary_stat_type": weapon_xml.getElementsByTagName("stat_secundario_tipo")[0].firstChild.nodeValue,
                "secondary_stat_1": float(weapon_xml.getElementsByTagName("stat_secundario_1")[0].firstChild.nodeValue),
                "secondary_stat_90": float(
                    weapon_xml.getElementsByTagName("stat_secundario_90")[0].firstChild.nodeValue)
            }

        return weapons
    except Exception as e:
        print(f"Error al cargar armas base: {e}")
        return {}


# Función para cargar sets de artefactos y procesar personajes
def load_artifact_sets(xml_file):
    try:
        dom = md.parse(xml_file)
        sets = {}

        for set_xml in dom.getElementsByTagName("set"):
            set_id = set_xml.getAttribute("id")
            set_pieces = {}

            pieces_node = set_xml.getElementsByTagName("piezas")
            if pieces_node and pieces_node[0].childNodes:
                for piece_xml in pieces_node[0].getElementsByTagName("pieza"):
                    piece_type = piece_xml.getAttribute("tipo")
                    if piece_xml.firstChild:
                        piece_name = piece_xml.firstChild.nodeValue
                        set_pieces[piece_type] = piece_name

            sets[set_id] = {
                "id": int(set_id),
                "name": set_xml.getElementsByTagName("nombre")[0].firstChild.nodeValue,
                "bonus_2pc": set_xml.getElementsByTagName("bonus_2piezas")[0].firstChild.nodeValue,
                "bonus_4pc": set_xml.getElementsByTagName("bonus_4piezas")[0].firstChild.nodeValue,
                "pieces": set_pieces
            }

        return sets
    except Exception as e:
        print(f"Error al cargar sets de artefactos: {e}")
        return {}


# Función para procesar personajes de jugadores con equipamiento completo
def process_player_characters(players, player_map, base_characters, base_weapons, artifact_sets, inventory_xml):
    try:
        dom = md.parse(inventory_xml)
        player_characters = []

        # Contador para actualizar character_count
        character_counts = {str(player["_id"]): 0 for player in players}

        for player_xml in dom.getElementsByTagName("jugador"):
            player_xml_id = player_xml.getAttribute("id")
            player_id = player_map.get(player_xml_id)

            if player_id is None:
                continue  # Skip if player not found

            for char_xml in player_xml.getElementsByTagName("personaje"):
                character_id = ObjectId()
                id_personaje_node = char_xml.getElementsByTagName("id_personaje")[0]
                base_char_id = id_personaje_node.firstChild.nodeValue
                base_char = base_characters.get(base_char_id, {})

                # Character basic info
                character = {
                    "_id": character_id,
                    "player_id": player_id,
                    "character_id": int(base_char_id),
                    "name": char_xml.getElementsByTagName("nombre")[0].firstChild.nodeValue,
                    "element": char_xml.getElementsByTagName("elemento")[0].firstChild.nodeValue,
                    "rarity": int(char_xml.getElementsByTagName("rareza")[0].firstChild.nodeValue),
                    "level": int(char_xml.getElementsByTagName("nivel")[0].firstChild.nodeValue),
                    "friendship": random.randint(1, 10),
                    "constellations": int(char_xml.getElementsByTagName("constelaciones")[0].firstChild.nodeValue)
                }

                # Talents
                talents_node = char_xml.getElementsByTagName("talentos")
                if talents_node:
                    character["talents"] = {
                        "normal": int(talents_node[0].getElementsByTagName("normal")[0].firstChild.nodeValue),
                        "elemental": int(talents_node[0].getElementsByTagName("elemental")[0].firstChild.nodeValue),
                        "burst": int(talents_node[0].getElementsByTagName("definitiva")[0].firstChild.nodeValue)
                    }

                # Weapon
                weapon_nodes = char_xml.getElementsByTagName("arma_equipada")
                if weapon_nodes:
                    weapon_node = weapon_nodes[0]
                    weapon_id = weapon_node.getAttribute("id")

                    character["weapon"] = {
                        "id": ObjectId(),
                        "name": weapon_node.getElementsByTagName("nombre")[0].firstChild.nodeValue,
                        "type": base_char.get("weapon_type", "Unknown"),
                        "rarity": base_weapons.get(base_char_id, {}).get("rarity", 4),
                        "level": int(weapon_node.getElementsByTagName("nivel")[0].firstChild.nodeValue),
                        "refinement": random.randint(1, 5)
                    }

                # Artifacts
                artifacts_nodes = char_xml.getElementsByTagName("artefactos_equipados")
                if artifacts_nodes:
                    character["artifacts"] = {}
                    artifact_types = ["flor", "pluma", "reloj", "caliz", "corona"]

                    for artifact_type in artifact_types:
                        artifact_nodes = artifacts_nodes[0].getElementsByTagName(artifact_type)
                        if artifact_nodes:
                            artifact_node = artifact_nodes[0]
                            artifact_id = artifact_node.getAttribute("id")

                            # Determinar set basado en el nombre o usar uno aleatorio
                            try:
                                artifact_name = artifact_node.getElementsByTagName("nombre")[0].firstChild.nodeValue
                            except:
                                # Si no tiene nombre, generamos uno
                                set_name = random.choice(list(artifact_sets.values()))["name"]
                                artifact_name = f"{set_name} {artifact_type.capitalize()}"

                            set_name = None
                            for set_id, set_info in artifact_sets.items():
                                if set_info["name"] in artifact_name:
                                    set_name = set_info["name"]
                                    break

                            if not set_name:
                                set_name = random.choice(list(artifact_sets.values()))["name"]

                            # Stat principal
                            try:
                                stat_principal_node = artifact_node.getElementsByTagName("stat_principal")[0]
                                main_stat_type = stat_principal_node.getAttribute("tipo")
                            except:
                                # Si no tiene stat principal, generamos uno
                                if artifact_type == "flor":
                                    main_stat_type = "HP"
                                elif artifact_type == "pluma":
                                    main_stat_type = "ATK"
                                else:
                                    main_stat_type = random.choice(
                                        ["HP%", "ATK%", "DEF%", "ER%", "EM", "CRIT Rate%", "CRIT DMG%"])

                            # Stats secundarios
                            substats = []
                            try:
                                stats_sec_node = artifact_node.getElementsByTagName("stats_secundarios")[0]

                                for stat_node in stats_sec_node.getElementsByTagName("stat"):
                                    stat_type = stat_node.getAttribute("tipo")
                                    if stat_node.firstChild:
                                        stat_value = float(stat_node.firstChild.nodeValue)
                                        substats.append({"type": stat_type, "value": stat_value})
                            except:
                                # Si no tiene stats secundarios, generamos algunos
                                for _ in range(4):
                                    sub_type = random.choice(
                                        ["HP", "ATK", "DEF", "HP%", "ATK%", "DEF%", "ER%", "EM", "CRIT Rate%",
                                         "CRIT DMG%"])
                                    sub_value = round(random.uniform(2.0, 30.0), 1)
                                    substats.append({"type": sub_type, "value": sub_value})

                            character["artifacts"][artifact_type] = {
                                "id": ObjectId(),
                                "set": set_name,
                                "name": artifact_name,
                                "level": int(artifact_node.getElementsByTagName("nivel")[0].firstChild.nodeValue),
                                "rarity": 5,  # La mayoría de artefactos equipados son 5★
                                "main_stat": {"type": main_stat_type, "value": random.uniform(20.0, 50.0)},
                                "sub_stats": substats
                            }

                # Generate calculated stats
                character["stats"] = {
                    "HP": random.randint(10000, 30000),
                    "ATK": random.randint(1500, 4000),
                    "DEF": random.randint(500, 1500),
                    "Elemental Mastery": random.randint(0, 500),
                    "CRIT Rate": random.uniform(5.0, 80.0),
                    "CRIT DMG": random.uniform(50.0, 250.0),
                    "Energy Recharge": random.uniform(100.0, 200.0),
                    f"{character['element']} DMG Bonus": random.uniform(15.0, 80.0)
                }

                character["last_updated"] = datetime.now().isoformat()

                player_characters.append(character)
                character_counts[str(player_id)] += 1

        # Update character counts in player documents
        for player in players:
            player["characters_count"] = character_counts[str(player["_id"])]

        return player_characters
    except Exception as e:
        print(f"Error al procesar personajes de jugadores: {e}")
        return []


# Función para procesar inventario completo de armas y artefactos
def process_player_inventory(players, player_map, base_weapons, artifact_sets, weapons_xml, artifacts_xml):
    try:
        player_inventories = []

        # Contadores para actualizar weapons_count y artifacts_count
        weapon_counts = {str(player["_id"]): 0 for player in players}
        artifact_counts = {str(player["_id"]): 0 for player in players}

        # Procesar armas
        weapons_dom = md.parse(weapons_xml)

        # Crear mapa de armas por jugador
        armas_por_jugador = {}

        for player_xml in weapons_dom.getElementsByTagName("jugador"):
            player_xml_id = player_xml.getAttribute("id")
            player_id = player_map.get(player_xml_id)

            if player_id is None:
                continue

            armas_por_jugador[str(player_id)] = []

            for arma_xml in player_xml.getElementsByTagName("arma"):
                arma_id = arma_xml.getAttribute("id")

                # Intentar obtener id_arma si existe
                id_arma_nodes = arma_xml.getElementsByTagName("id_arma")
                id_arma_base = id_arma_nodes[0].firstChild.nodeValue if id_arma_nodes and id_arma_nodes[
                    0].firstChild else None

                arma = {
                    "id": ObjectId(),
                    "name": arma_xml.getElementsByTagName("nombre")[0].firstChild.nodeValue,
                    "type": arma_xml.getElementsByTagName("tipo")[0].firstChild.nodeValue,
                    "rarity": int(arma_xml.getElementsByTagName("rareza")[0].firstChild.nodeValue),
                    "level": int(arma_xml.getElementsByTagName("nivel")[0].firstChild.nodeValue),
                    "refinement": int(arma_xml.getElementsByTagName("refinamiento")[0].firstChild.nodeValue),
                    "base_atk": float(arma_xml.getElementsByTagName("ataque_base")[0].firstChild.nodeValue),
                    "secondary_stat": {
                        "type": arma_xml.getElementsByTagName("stat_secundario")[0].getAttribute("tipo"),
                        "value": float(arma_xml.getElementsByTagName("stat_secundario")[0].firstChild.nodeValue)
                    },
                    "equipped_by": None,
                    "acquisition_date": (datetime.now() - timedelta(days=random.randint(0, 365))).isoformat()
                }

                armas_por_jugador[str(player_id)].append(arma)
                weapon_counts[str(player_id)] += 1

        # Procesar artefactos
        artifacts_dom = md.parse(artifacts_xml)

        # Crear mapa de artefactos por jugador
        artefactos_por_jugador = {}

        for player_xml in artifacts_dom.getElementsByTagName("jugador"):
            player_xml_id = player_xml.getAttribute("id")
            player_id = player_map.get(player_xml_id)

            if player_id is None:
                continue

            artefactos_por_jugador[str(player_id)] = []

            for artefacto_xml in player_xml.getElementsByTagName("artefacto"):
                artefacto_id = artefacto_xml.getAttribute("id")

                # Stats secundarios
                stats_secundarios = []
                stats_node = artefacto_xml.getElementsByTagName("stats_secundarios")[0]

                for stat_node in stats_node.getElementsByTagName("stat"):
                    stat_tipo = stat_node.getAttribute("tipo")
                    valor = float(stat_node.firstChild.nodeValue)
                    stats_secundarios.append({"type": stat_tipo, "value": valor})

                artefacto = {
                    "id": ObjectId(),
                    "set": artefacto_xml.getElementsByTagName("set")[0].firstChild.nodeValue,
                    "type": artefacto_xml.getElementsByTagName("tipo")[0].firstChild.nodeValue,
                    "name": artefacto_xml.getElementsByTagName("nombre")[0].firstChild.nodeValue,
                    "rarity": int(artefacto_xml.getElementsByTagName("rareza")[0].firstChild.nodeValue),
                    "level": int(artefacto_xml.getElementsByTagName("nivel")[0].firstChild.nodeValue),
                    "main_stat": {
                        "type": artefacto_xml.getElementsByTagName("stat_principal")[0].getAttribute("tipo"),
                        "value": random.uniform(20.0, 50.0)  # Valor aproximado basado en nivel
                    },
                    "sub_stats": stats_secundarios,
                    "equipped_by": None,
                    "acquisition_date": (datetime.now() - timedelta(days=random.randint(0, 365))).isoformat()
                }

                artefactos_por_jugador[str(player_id)].append(artefacto)
                artifact_counts[str(player_id)] += 1

        # Crear inventarios por jugador
        for player in players:
            player_id_str = str(player["_id"])
            inventory = {
                "_id": ObjectId(),
                "player_id": player["_id"],
                "weapons": armas_por_jugador.get(player_id_str, []),
                "artifacts": artefactos_por_jugador.get(player_id_str, []),
                "last_updated": datetime.now().isoformat()
            }

            player_inventories.append(inventory)

            # Actualizar contadores
            player["weapons_count"] = weapon_counts.get(player_id_str, 0)
            player["artifacts_count"] = artifact_counts.get(player_id_str, 0)

        return player_inventories
    except Exception as e:
        print(f"Error al procesar inventario: {e}")
        import traceback
        traceback.print_exc()
        return []


# Función para generar combates desde el XML
def generate_combats(players, player_characters):
    try:
        dom = md.parse("combates.xml")
        combats = []

        for combat_xml in dom.getElementsByTagName("combate"):
            combat_id = combat_xml.getAttribute("id")

            # Encontrar el jugador
            jugador_nombre = combat_xml.getElementsByTagName("jugador")[0].firstChild.nodeValue
            player = None
            for p in players:
                if p["username"] == jugador_nombre:
                    player = p
                    break

            if not player:
                continue  # Saltar si no encontramos el jugador

            # Información básica del combate
            combat = {
                "_id": ObjectId(),
                "player_id": player["_id"],
                "date": combat_xml.getElementsByTagName("fecha")[0].firstChild.nodeValue,
                "domain": combat_xml.getElementsByTagName("dominio")[0].firstChild.nodeValue,
                "type": combat_xml.getElementsByTagName("tipo")[0].firstChild.nodeValue,
                "team": [],
                "duration": int(combat_xml.getElementsByTagName("tiempo")[0].firstChild.nodeValue),
                "result": combat_xml.getElementsByTagName("resultado")[0].firstChild.nodeValue
            }

            # Equipo de personajes
            team_node = combat_xml.getElementsByTagName("equipo")[0]
            for char_node in team_node.getElementsByTagName("personaje"):
                elemento = char_node.getAttribute("elemento")
                nombre = char_node.firstChild.nodeValue

                # Encontrar nivel del personaje (si está disponible en player_characters)
                nivel = 90  # Nivel por defecto
                character_id = None
                for pc in player_characters:
                    if pc["player_id"] == player["_id"] and pc["name"] == nombre:
                        nivel = pc["level"]
                        character_id = pc["character_id"]
                        break

                combat["team"].append({
                    "character_id": character_id,
                    "name": nombre,
                    "element": elemento,
                    "level": nivel
                })

            # Resina y recompensas (solo si es victoria)
            if combat["result"] == "Victoria":
                resina_nodes = combat_xml.getElementsByTagName("resina_gastada")
                if resina_nodes:
                    combat["resin_spent"] = int(resina_nodes[0].firstChild.nodeValue)

                recompensas_nodes = combat_xml.getElementsByTagName("recompensas")
                if recompensas_nodes:
                    combat["rewards"] = {
                        "artifacts": [],
                        "mora": int(recompensas_nodes[0].getElementsByTagName("mora")[0].firstChild.nodeValue)
                    }

                    # Artefactos obtenidos
                    for artefacto_node in recompensas_nodes[0].getElementsByTagName("artefacto"):
                        artefacto_id = artefacto_node.getAttribute("id")
                        rareza = int(artefacto_node.getAttribute("rareza"))
                        tipo = artefacto_node.getAttribute("tipo")
                        set_nombre = artefacto_node.getAttribute("set")
                        nombre = artefacto_node.getAttribute("nombre")
                        nivel = int(artefacto_node.getAttribute("nivel"))

                        # Stat principal
                        stat_principal_node = artefacto_node.getElementsByTagName("stat_principal")[0]
                        stat_principal_tipo = stat_principal_node.getAttribute("tipo")

                        # Stats secundarios
                        stats_secundarios = []
                        stats_sec_node = artefacto_node.getElementsByTagName("stats_secundarios")[0]
                        for stat_node in stats_sec_node.getElementsByTagName("stat"):
                            stat_tipo = stat_node.getAttribute("tipo")
                            valor = float(stat_node.firstChild.nodeValue)
                            stats_secundarios.append({"type": stat_tipo, "value": valor})

                        artefacto = {
                            "set": set_nombre,
                            "type": tipo,
                            "rarity": rareza,
                            "main_stat": {"type": stat_principal_tipo, "value": 0},
                            "sub_stats": stats_secundarios
                        }

                        combat["rewards"]["artifacts"].append(artefacto)

            combats.append(combat)

        return combats
    except Exception as e:
        print(f"Error al generar combates: {e}")
        import traceback
        traceback.print_exc()
        return []

# Función para generar estadísticas agregadas por jugador a partir de los combates
def generate_player_stats(players, combats):
    try:
        stats_by_player = {
            str(player["_id"]): {
                "_id": ObjectId(),
                "player_id": player["_id"],
                "username": player["username"],
                "total_combats": 0,
                "victories": 0,
                "defeats": 0,
                "total_resin_used": 0,
                "total_duration": 0,
                "avg_duration": 0,
                # Campos adicionales para preferencias de dominio
                "domain_preferences": [],
                # Campos adicionales para uso de personajes
                "character_usage": [],
                # Campos adicionales para recursos ganados
                "resources_earned": {
                    "artifacts": 0,
                    "mora": 0,
                    "artifacts_by_set": {}
                }
            } for player in players
        }

        # Diccionarios para rastrear conteos
        domain_counts = {}
        character_counts = {}
        artifact_set_counts = {}

        # Procesamos los combates para acumular estadísticas
        for combat in combats:
            player_id = str(combat["player_id"])
            stats = stats_by_player.get(player_id)

            if stats is None:
                continue

            # Estadísticas básicas
            stats["total_combats"] += 1
            stats["total_duration"] += combat.get("duration", 0)

            if combat.get("result") == "Victoria":
                stats["victories"] += 1
                stats["total_resin_used"] += combat.get("resin_spent", 0)

                # Acumular recursos ganados
                if "rewards" in combat:
                    # Contar artefactos
                    artifacts = combat["rewards"].get("artifacts", [])
                    stats["resources_earned"]["artifacts"] += len(artifacts)
                    stats["resources_earned"]["mora"] += combat["rewards"].get("mora", 0)

                    # Contar sets de artefactos
                    for artifact in artifacts:
                        set_name = artifact.get("set", "Unknown")
                        if set_name not in stats["resources_earned"]["artifacts_by_set"]:
                            stats["resources_earned"]["artifacts_by_set"][set_name] = 0
                        stats["resources_earned"]["artifacts_by_set"][set_name] += 1
            else:
                stats["defeats"] += 1

            # Rastrear dominios visitados
            domain = combat.get("domain", "Unknown")
            if player_id not in domain_counts:
                domain_counts[player_id] = {}
            if domain not in domain_counts[player_id]:
                domain_counts[player_id][domain] = 0
            domain_counts[player_id][domain] += 1

            # Rastrear personajes usados
            for team_member in combat.get("team", []):
                char_key = f"{player_id}_{team_member.get('character_id')}_{team_member.get('name')}"
                if char_key not in character_counts:
                    character_counts[char_key] = {
                        "player_id": player_id,
                        "character_id": team_member.get("character_id"),
                        "name": team_member.get("name"),
                        "count": 0
                    }
                character_counts[char_key]["count"] += 1

        # Calcular duración promedio y consolidar datos
        for player_id, stats in stats_by_player.items():
            # Duración promedio
            if stats["total_combats"] > 0:
                stats["avg_duration"] = round(stats["total_duration"] / stats["total_combats"], 2)

            # Top dominios visitados
            if player_id in domain_counts:
                domain_list = []
                for domain, count in domain_counts[player_id].items():
                    domain_list.append({"domain": domain, "visits": count})
                # Ordenar por número de visitas, descendente
                domain_list = sorted(domain_list, key=lambda x: x["visits"], reverse=True)
                stats["domain_preferences"] = domain_list[:5]  # Limitamos a los 5 principales

            # Top personajes usados
            char_list = []
            for char_data in character_counts.values():
                if char_data["player_id"] == player_id:
                    char_list.append({
                        "character_id": char_data["character_id"],
                        "name": char_data["name"],
                        "combats": char_data["count"]
                    })
            # Ordenar por uso, descendente
            char_list = sorted(char_list, key=lambda x: x["combats"], reverse=True)
            stats["character_usage"] = char_list[:5]  # Limitamos a los 5 principales

        return list(stats_by_player.values())
    except Exception as e:
        print(f"Error al generar estadísticas de jugadores: {e}")
        import traceback
        traceback.print_exc()
        return []

# Función para generar datos de juego de referencia completos
def generate_game_data(base_characters, base_weapons, artifact_sets):
    game_data = []

    # Convertir personajes a formato game_data
    for char_id, char in base_characters.items():
        char_doc = {
            "_id": ObjectId(),
            "type": "character",
            "id": int(char_id),
            "name": char["name"],
            "title": f"Character of {char['region']}",
            "element": char["element"],
            "weapon_type": char["weapon_type"],
            "rarity": char["rarity"],
            "region": char["region"],
            "release_date": (datetime.now() - timedelta(days=random.randint(30, 730))).isoformat()
        }

        if "skills" in char:
            char_doc["skills"] = char["skills"]

        # Materiales de ascensión aleatorios
        char_doc["ascension_materials"] = [
            f"{char['element']} Jewel",
            f"{char['region']} Local Specialty",
            "Common Enemy Drop"
        ]

        # Builds recomendadas
        suitable_weapons = [w for w in base_weapons.values() if w["type"] == char["weapon_type"]]
        if suitable_weapons:
            char_doc["recommended_builds"] = [
                {
                    "weapon": random.choice(suitable_weapons)["name"],
                    "artifacts": [random.choice(list(artifact_sets.values()))["name"]],
                    "main_stats": {
                        "sands": random.choice(["ATK%", "HP%", "ER%", "EM"]),
                        "goblet": f"{char['element']} DMG Bonus",
                        "circlet": random.choice(["CRIT Rate", "CRIT DMG"])
                    },
                    "sub_stats": ["CRIT Rate", "CRIT DMG", "ATK%", "ER%"]
                }
            ]

        game_data.append(char_doc)

    # Convertir armas a formato game_data
    for weapon_id, weapon in base_weapons.items():
        weapon_doc = {
            "_id": ObjectId(),
            "type": "weapon",
            "id": int(weapon_id),
            "name": weapon["name"],
            "weapon_type": weapon["type"],
            "rarity": weapon["rarity"],
            "base_atk_1": weapon["base_atk_1"],
            "base_atk_90": weapon["base_atk_90"],
            "secondary_stat_type": weapon["secondary_stat_type"],
            "secondary_stat_1": weapon["secondary_stat_1"],
            "secondary_stat_90": weapon["secondary_stat_90"],
            "obtain_method": "Gacha"
        }

        game_data.append(weapon_doc)

    # Convertir sets de artefactos a formato game_data
    for set_id, artifact_set in artifact_sets.items():
        set_doc = {
            "_id": ObjectId(),
            "type": "artifact_set",
            "id": int(set_id),
            "name": artifact_set["name"],
            "pieces": [],
            "bonus_2pc": artifact_set["bonus_2pc"],
            "bonus_4pc": artifact_set["bonus_4pc"],
            "recommended_for": []
        }

        # Añadir piezas
        for piece_type, piece_name in artifact_set["pieces"].items():
            set_doc["pieces"].append({
                "type": piece_type,
                "name": piece_name
            })

        # Añadir personajes recomendados según el elemento asociado al set
        matching_element_chars = []
        for char in base_characters.values():
            element_lower = char["element"].lower()
            bonus_text = (artifact_set["bonus_2pc"] + artifact_set["bonus_4pc"]).lower()
            if element_lower in bonus_text:
                matching_element_chars.append(char["name"])

        if matching_element_chars:
            # Si hay personajes con elemento correspondiente, usar esos
            set_doc["recommended_for"] = random.sample(
                matching_element_chars,
                min(3, len(matching_element_chars))
            )
        else:
            # Si no, usar personajes aleatorios
            all_chars = list(base_characters.values())
            if all_chars:
                recommended = random.sample(all_chars, min(3, len(all_chars)))
                set_doc["recommended_for"] = [char["name"] for char in recommended]

        game_data.append(set_doc)

    return game_data


# Función principal para generar todos los datos MongoDB
def generate_mongodb_data():
    print("Iniciando generación de datos MongoDB...")
    try:
        # Crear directorio para los archivos JSON si no existe
        output_dir = "mongodb_data"
        if not os.path.exists(output_dir):
            os.makedirs(output_dir)

        # Cargar datos de referencia
        print("Cargando datos base...")
        base_characters = load_base_characters("personajes.xml")
        base_weapons = load_base_weapons("armas.xml")
        artifact_sets = load_artifact_sets("sets_artefactos.xml")

        # Procesar jugadores
        print("Procesando jugadores...")
        players, player_map = process_players("jugadores.xml")

        # Procesar personajes de jugadores
        print("Procesando personajes de jugadores...")
        player_characters = process_player_characters(players, player_map, base_characters, base_weapons, artifact_sets,
                                                      "inventario_personajes.xml")

        # Procesar inventario
        print("Procesando inventarios...")
        player_inventories = process_player_inventory(players, player_map, base_weapons, artifact_sets,
                                                      "inventario_armas.xml", "inventario_artefactos.xml")

        # Generar combates
        print("Generando combates...")
        combats = generate_combats(players, player_characters)

        # Generar estadísticas de jugador
        print("Generando estadísticas de jugadores...")
        player_stats = generate_player_stats(players, combats)

        # Generar datos de juego
        print("Generando datos de referencia...")
        game_data = generate_game_data(base_characters, base_weapons, artifact_sets)

        # Guardar en archivos JSON
        print("Guardando archivos JSON...")

        # Guardar players
        with open(os.path.join(output_dir, "players.json"), "w", encoding="utf-8") as f:
            json.dump(players, f, indent=2, default=json_serial, ensure_ascii=False)

        # Guardar player_characters
        with open(os.path.join(output_dir, "player_characters.json"), "w", encoding="utf-8") as f:
            json.dump(player_characters, f, indent=2, default=json_serial, ensure_ascii=False)

        # Guardar player_inventories
        with open(os.path.join(output_dir, "player_inventories.json"), "w", encoding="utf-8") as f:
            json.dump(player_inventories, f, indent=2, default=json_serial, ensure_ascii=False)

        # Guardar combats
        with open(os.path.join(output_dir, "combats.json"), "w", encoding="utf-8") as f:
            json.dump(combats, f, indent=2, default=json_serial, ensure_ascii=False)

        # Guardar player_stats
        with open(os.path.join(output_dir, "player_stats.json"), "w", encoding="utf-8") as f:
            json.dump(player_stats, f, indent=2, default=json_serial, ensure_ascii=False)

        # Guardar game_data
        with open(os.path.join(output_dir, "game_data.json"), "w", encoding="utf-8") as f:
            json.dump(game_data, f, indent=2, default=json_serial, ensure_ascii=False)

        # Crear archivo all_collections.json con todas las colecciones
        all_collections = {
            "players": players,
            "player_characters": player_characters,
            "player_inventories": player_inventories,
            "combats": combats,
            "player_stats": player_stats,
            "game_data": game_data
        }

        with open(os.path.join(output_dir, "all_collections.json"), "w", encoding="utf-8") as f:
            json.dump(all_collections, f, indent=2, default=json_serial, ensure_ascii=False)



        # Imprimir estadísticas
        print("\nEstadísticas de generación:")
        print(f"Jugadores: {len(players)}")
        print(f"Personajes: {len(player_characters)}")
        print(f"Inventarios: {len(player_inventories)}")
        print(f"Combates: {len(combats)}")
        print(f"Estadísticas de jugadores: {len(player_stats)}")
        print(f"Datos de juego: {len(game_data)}")
        print(
            f"\nTotal de documentos generados: {len(players) + len(player_characters) + len(player_inventories) + len(combats) + len(player_stats) + len(game_data)}")
        print(f"\nArchivos JSON guardados en el directorio: {output_dir}")

    except Exception as e:
        print(f"Error durante la generación de datos: {e}")
        import traceback
        traceback.print_exc()


# Ejecutar el generador de datos
if __name__ == "__main__":
    generate_mongodb_data()