import xml.dom.minidom as md
import random


def generar_armas_xml():
    # Datos de armas
    armas_data = [
        {"id": 1, "nombre": "A Thousand Blazing Suns", "tipo_arma": "Mandoble", "rareza": 5, "ataque_base_1": 49,
         "ataque_base_90": 741, "stat_secundario_tipo": "CRIT Rate%", "stat_secundario_1": 2.4, "stat_secundario_90": 11.0},
        {"id": 2, "nombre": "A Thousand Floating Dreams", "tipo_arma": "Catalizador", "rareza": 5, "ataque_base_1": 44,
         "ataque_base_90": 265, "stat_secundario_tipo": "EM", "stat_secundario_1": 58, "stat_secundario_90": 265},
        {"id": 3, "nombre": "Absolution", "tipo_arma": "Espada", "rareza": 5, "ataque_base_1": 48, "ataque_base_90": 674,
         "stat_secundario_tipo": "CRIT DMG%", "stat_secundario_1": 9.6, "stat_secundario_90": 44.1},
        {"id": 4, "nombre": "Amo's Bow", "tipo_arma": "Arco", "rareza": 5, "ataque_base_1": 46, "ataque_base_90": 608,
         "stat_secundario_tipo": "ATK%", "stat_secundario_1": 10.8, "stat_secundario_90": 49.6},
        {"id": 5, "nombre": "Aqua Simiulacra", "tipo_arma": "Arco", "rareza": 5, "ataque_base_1": 44, "ataque_base_90": 542,
         "stat_secundario_tipo": "CRIT DMG%", "stat_secundario_1": 19.2, "stat_secundario_90": 88.2},
        {"id": 6, "nombre": "Aquila Favonia", "tipo_arma": "Espada", "rareza": 5, "ataque_base_1": 48, "ataque_base_90": 674,
         "stat_secundario_tipo": "Daño Físico%", "stat_secundario_1": 9, "stat_secundario_90": 41.3},
        {"id": 7, "nombre": "Astral Vulture's Crimson Plumage", "tipo_arma": "Arco", "rareza": 5, "ataque_base_1": 46, "ataque_base_90": 608,
         "stat_secundario_tipo": "CRIT DMG%", "stat_secundario_1": 14.4, "stat_secundario_90": 66.2},
        {"id": 8, "nombre": "Beacon of the Reed Sea", "tipo_arma": "Mandoble", "rareza": 5, "ataque_base_1": 46, "ataque_base_90": 608,
         "stat_secundario_tipo": "CRIT Rate%", "stat_secundario_1": 7.2, "stat_secundario_90": 33.1},
        {"id": 9, "nombre": "Calamity Queller", "tipo_arma": "Lanza", "rareza": 5, "ataque_base_1": 49, "ataque_base_90": 741,
         "stat_secundario_tipo": "ATK%", "stat_secundario_1": 3.6, "stat_secundario_90": 16.5},
        {"id": 10, "nombre": "Cashflow Supervision", "tipo_arma": "Catalizador", "rareza": 5, "ataque_base_1": 48, "ataque_base_90": 674,
         "stat_secundario_tipo": "CRIT Rate%", "stat_secundario_1": 4.8, "stat_secundario_90": 22.1},
        {"id": 11, "nombre": "Crane's Echoing Call", "tipo_arma": "Catalizador", "rareza": 5, "ataque_base_1": 49, "ataque_base_90": 741,
         "stat_secundario_tipo": "ATK%", "stat_secundario_1": 3.6, "stat_secundario_90": 16.5},
        {"id": 12, "nombre": "Crimson Moon's Semblance", "tipo_arma": "Lanza", "rareza": 5, "ataque_base_1": 48, "ataque_base_90": 674,
         "stat_secundario_tipo": "CRIT Rate%", "stat_secundario_1": 4.8, "stat_secundario_90": 22.1},
        {"id": 13, "nombre": "Elegy for the End", "tipo_arma": "Arco", "rareza": 5, "ataque_base_1": 46, "ataque_base_90": 608,
         "stat_secundario_tipo": "ER%", "stat_secundario_1": 12, "stat_secundario_90": 55.1},
        {"id": 14, "nombre": "Engulfing Lightning", "tipo_arma": "Lanza", "rareza": 5, "ataque_base_1": 46, "ataque_base_90": 608,
         "stat_secundario_tipo": "ER%", "stat_secundario_1": 12, "stat_secundario_90": 55.1},
        {"id": 15, "nombre": "Everlasting Moonglow", "tipo_arma": "Catalizador", "rareza": 5, "ataque_base_1": 46, "ataque_base_90": 608,
         "stat_secundario_tipo": "HP%", "stat_secundario_1": 10.8, "stat_secundario_90": 49.6},
        {"id": 16, "nombre": "Fang of the Mountain King", "tipo_arma": "Mandoble", "rareza": 5, "ataque_base_1": 49, "ataque_base_90": 741,
         "stat_secundario_tipo": "CRIT Rate%", "stat_secundario_1": 2.4, "stat_secundario_90": 11.0},
        {"id": 17, "nombre": "Freedom-Sworn", "tipo_arma": "Espada", "rareza": 5, "ataque_base_1": 46, "ataque_base_90": 608,
         "stat_secundario_tipo": "EM", "stat_secundario_1": 43, "stat_secundario_90": 198},
        {"id": 18, "nombre": "Haran Geppaku Futsu", "tipo_arma": "Espada", "rareza": 5, "ataque_base_1": 46, "ataque_base_90": 608,
         "stat_secundario_tipo": "CRIT Rate%", "stat_secundario_1": 7.2, "stat_secundario_90": 33.1},
        {"id": 19, "nombre": "Hunter's Path", "tipo_arma": "Arco", "rareza": 5, "ataque_base_1": 44, "ataque_base_90": 542,
         "stat_secundario_tipo": "CRIT Rate%", "stat_secundario_1": 9.6, "stat_secundario_90": 44.1},
        {"id": 20, "nombre": "jadefall's Splendor", "tipo_arma": "Catalizador", "rareza": 5, "ataque_base_1": 46, "ataque_base_90": 608,
         "stat_secundario_tipo": "HP%", "stat_secundario_1": 10.8, "stat_secundario_90": 49.6},
        {"id": 21, "nombre": "Kagura's Verity", "tipo_arma": "Catalizador", "rareza": 5, "ataque_base_1": 46, "ataque_base_90": 608,
         "stat_secundario_tipo": "CRIT DMG%", "stat_secundario_1": 14.4, "stat_secundario_90": 66.2},
        {"id": 22, "nombre": "Key of Khaj-Nisut", "tipo_arma": "Espada", "rareza": 5, "ataque_base_1": 44, "ataque_base_90": 542,
         "stat_secundario_tipo": "HP%", "stat_secundario_1": 14.4, "stat_secundario_90": 66.2},
        {"id": 23, "nombre": "Light of Foliar Incision", "tipo_arma": "Espada", "rareza": 5, "ataque_base_1": 44, "ataque_base_90": 542,
         "stat_secundario_tipo": "CRIT DMG%", "stat_secundario_1": 19.2, "stat_secundario_90": 88.2},
        {"id": 24, "nombre": "Lost Prayer to the Sacred Winds", "tipo_arma": "Catalizador", "rareza": 5, "ataque_base_1": 46, "ataque_base_90": 608,
         "stat_secundario_tipo": "CRIT Rate%", "stat_secundario_1": 7.2, "stat_secundario_90": 33.1},
        {"id": 25, "nombre": "Lumidouce Elegy", "tipo_arma": "Lanza", "rareza": 5, "ataque_base_1": 46, "ataque_base_90": 608,
         "stat_secundario_tipo": "CRIT Rate%", "stat_secundario_1": 7.2, "stat_secundario_90": 33.1},
        {"id": 26, "nombre": "Memory of Dust", "tipo_arma": "Catalizador", "rareza": 5, "ataque_base_1": 46, "ataque_base_90": 608,
         "stat_secundario_tipo": "ATK%", "stat_secundario_1": 10.8, "stat_secundario_90": 49.6},
        {"id": 27, "nombre": "Mistsplitter Reforged", "tipo_arma": "Espada", "rareza": 5, "ataque_base_1": 48, "ataque_base_90": 674,
         "stat_secundario_tipo": "CRIT DMG%", "stat_secundario_1": 9.6, "stat_secundario_90": 44.1},
        {"id": 28, "nombre": "Peak Patrol Song", "tipo_arma": "Espada", "rareza": 5, "ataque_base_1": 44, "ataque_base_90": 542,
         "stat_secundario_tipo": "DEF%", "stat_secundario_1": 16, "stat_secundario_90": 82.7},
        {"id": 29, "nombre": "Polar Star", "tipo_arma": "Arco", "rareza": 5, "ataque_base_1": 46, "ataque_base_90": 608,
        "stat_secundario_tipo": "CRIT Rate%", "stat_secundario_1": 7.2, "stat_secundario_90": 33.1},
        {"id": 30, "nombre": "Primordial Jade Cutter", "tipo_arma": "Espada", "rareza": 5, "ataque_base_1":44, "ataque_base_90": 542,
         "stat_secundario_tipo": "CRIT Rate%", "stat_secundario_1": 9.6, "stat_secundario_90": 44.1},
        {"id": 31, "nombre": "Primordial Jade Winged-Spear", "tipo_arma": "Lanza", "rareza": 5, "ataque_base_1": 48, "ataque_base_90": 674,
         "stat_secundario_tipo": "CRIT Rate%", "stat_secundario_1": 4.8, "stat_secundario_90": 22.1},
        {"id": 32, "nombre": "Redhorn Stonethresher", "tipo_arma": "Mandoble", "rareza": 5, "ataque_base_1": 44, "ataque_base_90": 542,
         "stat_secundario_tipo": "CRIT DMG%", "stat_secundario_1": 19.2, "stat_secundario_90": 88.2},
        {"id": 33, "nombre": "Silvershower Heartstrings", "tipo_arma": "Arco", "rareza": 5, "ataque_base_1": 44, "ataque_base_90": 542,
         "stat_secundario_tipo": "HP%", "stat_secundario_1": 14.4, "stat_secundario_90": 66.2},
        {"id": 34, "nombre": "Skyward Atlas", "tipo_arma": "Catalizador", "rareza": 5, "ataque_base_1": 48, "ataque_base_90": 674,
         "stat_secundario_tipo": "ATK%", "stat_secundario_1": 7.2, "stat_secundario_90": 33.1},
        {"id": 35, "nombre": "Skyward Blade", "tipo_arma": "Espada", "rareza": 5, "ataque_base_1": 46, "ataque_base_90": 608,
         "stat_secundario_tipo": "ER%", "stat_secundario_1": 12, "stat_secundario_90": 55.1},
        {"id": 36, "nombre": "Skyward Harp", "tipo_arma": "Arco", "rareza": 5, "ataque_base_1": 48, "ataque_base_90": 674,
         "stat_secundario_tipo": "CRIT Rate%", "stat_secundario_1": 4.8, "stat_secundario_90": 22.1},
        {"id": 37, "nombre": "Skyward Pride", "tipo_arma": "Mandoble", "rareza": 5, "ataque_base_1": 48, "ataque_base_90": 674,
         "stat_secundario_tipo": "ER%", "stat_secundario_1": 8, "stat_secundario_90":36.8},
        {"id": 38, "nombre": "Skyward Spine", "tipo_arma": "Lanza", "rareza": 5, "ataque_base_1": 48, "ataque_base_90": 674,
         "stat_secundario_tipo": "ER%", "stat_secundario_1": 8, "stat_secundario_90": 36.8},
        {"id": 39, "nombre": "Song of Broken Pines", "tipo_arma": "Mandoble", "rareza": 5, "ataque_base_1": 49, "ataque_base_90": 741,
         "stat_secundario_tipo": "Daño Físico%", "stat_secundario_1": 4.5, "stat_secundario_90": 20.7},
        {"id": 40, "nombre": "Splendor of Tranquil Waters", "tipo_arma": "Espada", "rareza": 5, "ataque_base_1": 44, "ataque_base_90": 542,
         "stat_secundario_tipo": "CRIT DMG%", "stat_secundario_1": 19.2, "stat_secundario_90":88.2},
        {"id": 41, "nombre": "Staff of Homa", "tipo_arma": "Lanza", "rareza": 5, "ataque_base_1": 46, "ataque_base_90": 608,
         "stat_secundario_tipo": "CRIT DMG%", "stat_secundario_1": 14.4, "stat_secundario_90": 66.2},
        {"id": 42, "nombre": "Staff of the Scarlet Sands", "tipo_arma": "Lanza", "rareza": 5, "ataque_base_1": 44, "ataque_base_90": 542,
         "stat_secundario_tipo": "CRIT Rate%", "stat_secundario_1": 9.6, "stat_secundario_90": 44.1},
        {"id": 43, "nombre": "Starcaller's Watch", "tipo_arma": "Catalizador", "rareza": 5, "ataque_base_1": 44, "ataque_base_90": 542,
         "stat_secundario_tipo": "EM", "stat_secundario_1": 58, "stat_secundario_90": 265},
        {"id": 44, "nombre": "Summit Shaper", "tipo_arma": "Espada", "rareza": 5, "ataque_base_1": 46, "ataque_base_90": 608,
         "stat_secundario_tipo": "ATK%", "stat_secundario_1": 10.8, "stat_secundario_90": 49.6},
        {"id": 45, "nombre": "Sunny Morning Sleep-In", "tipo_arma": "Catalizador", "rareza": 5, "ataque_base_1": 44, "ataque_base_90": 542,
         "stat_secundario_tipo": "EM", "stat_secundario_1": 58, "stat_secundario_90": 265},
        {"id": 46, "nombre": "Surf's Up", "tipo_arma": "Catalizador", "rareza": 5, "ataque_base_1": 44, "ataque_base_90": 542,
         "stat_secundario_tipo": "CRIT DMG%", "stat_secundario_1": 19.2, "stat_secundario_90": 88.2},
        {"id": 47, "nombre": "The First Great Magic", "tipo_arma": "Arco", "rareza": 5, "ataque_base_1": 46, "ataque_base_90": 608,
         "stat_secundario_tipo": "CRIT DMG%", "stat_secundario_1": 14.4, "stat_secundario_90": 66.2},
        {"id": 48, "nombre": "The Unforged", "tipo_arma": "Mandoble", "rareza": 5, "ataque_base_1": 46, "ataque_base_90": 608,
         "stat_secundario_tipo": "ATK%", "stat_secundario_1": 10.8, "stat_secundario_90": 49.6},
        {"id": 49, "nombre": "Thrundering Pulse", "tipo_arma": "Arco", "rareza": 5, "ataque_base_1": 46, "ataque_base_90": 608,
         "stat_secundario_tipo": "CRIT DMG%", "stat_secundario_1": 14.4, "stat_secundario_90": 66.2},
        {"id": 50, "nombre": "Tome of Eternal Flow", "tipo_arma": "Catalizador", "rareza": 5, "ataque_base_1": 44, "ataque_base_90": 542,
         "stat_secundario_tipo": "CRIT DMG%", "stat_secundario_1": 19.2, "stat_secundario_90": 88.2},
        {"id": 51, "nombre": "Tulaytullah's Rememberance", "tipo_arma": "Catalizador", "rareza": 5, "ataque_base_1": 48, "ataque_base_90": 674,
         "stat_secundario_tipo": "CRIT DMG%", "stat_secundario_1": 9.6, "stat_secundario_90": 44.1},
        {"id": 52, "nombre": "Uruku Misugiri", "tipo_arma": "Espada", "rareza": 5, "ataque_base_1": 44, "ataque_base_90": 542,
         "stat_secundario_tipo": "CRIT DMG%", "stat_secundario_1": 19.2, "stat_secundario_90": 88.2},
        {"id": 53, "nombre": "Veredict", "tipo_arma": "Mandoble", "rareza": 5, "ataque_base_1": 48, "ataque_base_90": 674,
         "stat_secundario_tipo": "CRIT Rate%", "stat_secundario_1": 4.8, "stat_secundario_90": 22.1},
        {"id": 54, "nombre": "Vivid Notions", "tipo_arma": "Catalizador", "rareza": 5, "ataque_base_1": 48, "ataque_base_90": 674,
         "stat_secundario_tipo": "CRIT DMG%", "stat_secundario_1": 9.6, "stat_secundario_90": 44.1},
        {"id": 55, "nombre": "Vortex Vanquisher", "tipo_arma": "Lanza", "rareza": 5, "ataque_base_1": 46, "ataque_base_90": 608,
         "stat_secundario_tipo": "ATK%", "stat_secundario_1": 10.8, "stat_secundario_90": 49.6},
        {"id": 56, "nombre": "Wolf's Gravestone", "tipo_arma": "Mandoble", "rareza": 5, "ataque_base_1": 46, "ataque_base_90": 608,
         "stat_secundario_tipo": "ATK%", "stat_secundario_1": 10.8, "stat_secundario_90": 49.6}
    ]

    # Crear documento XML
    impl = md.getDOMImplementation()
    doc = impl.createDocument(None, "armas", None)
    root = doc.documentElement

    # Agregar armas al documento
    for arma_data in armas_data:
        arma_node = doc.createElement("arma")
        arma_node.setAttribute("id", str(arma_data["id"]))

        # Nombre
        nombre = doc.createElement("nombre")
        nombre.appendChild(doc.createTextNode(arma_data["nombre"]))
        arma_node.appendChild(nombre)

        # Tipo de arma
        tipo = doc.createElement("tipo_arma")
        tipo.appendChild(doc.createTextNode(arma_data["tipo_arma"]))
        arma_node.appendChild(tipo)

        # Rareza
        rareza = doc.createElement("rareza")
        rareza.appendChild(doc.createTextNode(str(arma_data["rareza"])))
        arma_node.appendChild(rareza)

        # Ataque base nivel 1
        ataque_base_1 = doc.createElement("ataque_base_1")
        ataque_base_1.appendChild(doc.createTextNode(str(arma_data["ataque_base_1"])))
        arma_node.appendChild(ataque_base_1)

        # Ataque base nivel 90
        ataque_base_90 = doc.createElement("ataque_base_90")
        ataque_base_90.appendChild(doc.createTextNode(str(arma_data["ataque_base_90"])))
        arma_node.appendChild(ataque_base_90)

        # Tipo de stat secundario
        stat_sec_tipo = doc.createElement("stat_secundario_tipo")
        stat_sec_tipo.appendChild(doc.createTextNode(arma_data["stat_secundario_tipo"]))
        arma_node.appendChild(stat_sec_tipo)

        # Valor de stat secundario nivel 1
        stat_sec_1 = doc.createElement("stat_secundario_1")
        stat_sec_1.appendChild(doc.createTextNode(str(arma_data["stat_secundario_1"])))
        arma_node.appendChild(stat_sec_1)

        # Valor de stat secundario nivel 90
        stat_sec_90 = doc.createElement("stat_secundario_90")
        stat_sec_90.appendChild(doc.createTextNode(str(arma_data["stat_secundario_90"])))
        arma_node.appendChild(stat_sec_90)

        root.appendChild(arma_node)

    # Guardar documento
    with open("armas.xml", "w", encoding="utf-8") as f:
        f.write(doc.toprettyxml(indent="  "))

    print("Archivo armas.xml generado con éxito")


# Ejecutar la función
generar_armas_xml()