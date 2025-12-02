import xml.dom.minidom as md

# Datos de sets de artefactos
sets_data = [
    {
        "id": 1,
        "nombre": "Ritual Antiguo de la Nobleza",
        "bonus_2piezas": "Daño de Habilidad Definitiva +20%",
        "bonus_4piezas": "Después de lanzar una Habilidad Definitiva, aumenta el ATQ de todos los miembros del equipo en un 20% durante 12s. Este efecto no puede acumularse.",
        "piezas": ["Flor Real", "Pluma Real", "Reloj de Bolsillo Real", "urna Plateada Real",
                   "Mascara Real"]
    },
    {
        "id": 2,
        "nombre": "Caballería Sanguinaria",
        "bonus_2piezas": "Daño Fisico +25%",
        "bonus_4piezas": "Derrotar a un enemigo hace que no consumas Aguante al lanzar un Ataque Cargado, y que el daño de Ataque Cargado aumente en un 50% durante 10 s.",
        "piezas": ["Corazon de Hierro Sanguinario", "Pluma Oscura Sanguinaria", "Reloj del Caballero", "Cáliz del Caballero Sanguinario",
                   "Mascara de Hierro Sanguinaria"]
    },
    {
        "id": 3,
        "nombre": "Doncella Amada",
        "bonus_2piezas": "Aumenta en un 15% la curación realizada",
        "bonus_4piezas": "El uso de una Habilidad Elemental o Definitiva aumenta en un 20% la curación recibida de todos los miembros del equipo durante 10 s.",
        "piezas": ["Corazón Distante de la Doncella", "Recuerdos de la Doncella", "Juventud Pasaje de la Docella", "Pasatiempo de la Docella",
                   "Belleza Desvanecida de la Doncella"]
    },
    {
        "id": 4,
        "nombre": "Sombra verde Esmeralda",
        "bonus_2piezas": "Bono de Daño Anemo +15%",
        "bonus_4piezas": "Aumenta el daño de Torbellino en un 60%. Dependiendo del tipo elemental que tenga, disminuye la RES Elemental correspondiente del enemigo en un 40% durante 10 s.",
        "piezas": ["Recuerdo de Flores Verde Esmeralda", "Pluma de la Cazadora Verde Esmeralda", "Serenidad de la Cazadora Verde Esmeralda", "Cantimplura de la Cazadora Verde Esmeralda",
                   "Sombrero de la Cazadora Verde Esmeralda"]
    },
    {
        "id": 5,
        "nombre": "Petra Arcaica",
        "bonus_2piezas": "Bono de Daño Geo +15%",
        "bonus_4piezas": "Al obtener un cristal creado a través de la reacción de Cristalización, todos los miembros del equipo obtienen durante 10 s un 35% de Bono de Daño Elemental del elemento que causó dicha reacción. Solo se puede obtener un tipo de Bono de Daño Elemental a la vez.",
        "piezas": ["Flor del Acantilado Agrietado", "Pluma de la Cordillera Escarpada", "Relog de Sol de jade Sempiterno", "Cáliz del Escutor de Montañas",
                   "Máscara de Basalto Inerte"]
    },
    {
        "id": 6,
        "nombre": "Retroceso del Meteorito",
        "bonus_2piezas": "Protección de Escudo +35%",
        "bonus_4piezas": "Los Ataque Normales y Cargados obtienen un 40% de daño adicional mientras estés bajo la protección de un escudo.",
        "piezas": ["Flor de la Noche de Verano", "Gran Final de la Noche de Verano", "Reloj de la Noche de Verano", "Globo de Agua de la Noche de Verano",
                   "Máscara de la Noche de Verano"]
    },
    {
        "id": 7,
        "nombre": "Domador de Truenos",
        "bonus_2piezas": "Aumenta la RES Electro un 40%",
        "bonus_4piezas": "Aumenta el daño contra enemigos afectados por Electro un 35%",
        "piezas": ["Corazón del Domador de Truenos", "Pluma del Domador de Truenos", "Tiempo del Domador de Truenos", "Cáliz del Domador de Truenos",
                   "Corona del Domador de Truenos"]
    },
    {
        "id": 8,
        "nombre": "Furia del Trueno",
        "bonus_2piezas": "Bono de Daño Electro +15%",
        "bonus_4piezas": "Aumenta en un 40% el daño infligido por Sobrecarga, Electrocargado, Superconductor y Sobreflorecimiento, y aumenta en un 20% el bono de daño generado por Intensificación. Al causar una de estas reacciones o una reacción de Aceleración, el TdE de la Habilidad Elemental se reduce en 1 s. Solo puede ocurrir una vez cada 0.8 s.",
        "piezas": ["Misericordia del Pájaro del Trueno", "Superviviente de la Catátrofe", "Reloj de Arena del Trueno", "Presagio de la Tormenta",
                   "Corona del Invocador de Truenos"]
    },
    {
        "id": 9,
        "nombre": "Virtuoso Corredor de Lava",
        "bonus_2piezas": "Res Pyro +40%",
        "bonus_4piezas": "Aumenta en un 35% el daño contra los enemigos afectados por Pyro.",
        "piezas": ["Determinación del Corredor de Lava", "Liberación del Corredor de Lava", "Tormento del Corredor de Lava", "Despertar del Corredor de Lava",
                   "Sabiduría del Corredor de Lava"]
    },
    {
        "id": 10,
        "nombre": "Bruja Carmesí en Llamas",
        "bonus_2piezas": "Bono de Daño Pyro +15%",
        "bonus_4piezas": "Aumenta el daño causado por Sobrecarga, Quemadura y Crepitar en un 40%, y el de Vaporización y Derretido en un 15%. El uso de una Habilidad Elemental aumenta los efectos del conjunto de 2 piezas en un 50% durante 10 s. Puede acumularse hasta un máximo de 3 veces.",
        "piezas": ["Flor en Llamas de la Bruja", "Pluma Ardiente de la Bruja", "Fin de los Tiempos de la Bruja", "Llama del Corazón de la Bruja",
                   "Sombrero Abrasador de la Bruja"]
    },
    {
        "id": 11,
        "nombre": "Nómada del Invierno",
        "bonus_2piezas": "Bono de Daño Cryo +15%",
        "bonus_4piezas": "Aumenta en un 20% la Prob. CRIT contra los enemigos afectados por Cryo. Si el enemigo está Congelado, la Prob. CRIT aumentará en un 20% adicional.",
        "piezas": ["Anhelo de la Ventisca", "Obstinación Perforahielos", "Retorno a las Tierras del Hielo", "Orgullo del Invierno",
                   "Eco de la Escarcha"]
    },
    {
        "id": 12,
        "nombre": "Corazón de las Profundidades",
        "bonus_2piezas": "Bono de Daño Hydro +15%",
        "bonus_4piezas": "Tras usar la Habilidad Elemental, aumenta el daño de Ataque Normal y Ataque Cargado en un 30% durante 15 s.",
        "piezas": ["Broche Dorado", "Vrisa de los Recuerdos", "Brújula de Colbre Resistente", "Cáliz de las Profundidades",
                   "Gorro del Capitán Manchado de Vino"]
    },
    {
        "id": 13,
        "nombre": "Tenacidad de la Geormada",
        "bonus_2piezas": "Vida +20%",
        "bonus_4piezas": "Cuando una Habilidad Elemental golpea a un enemigo, el ATQ de todos los personajes del equipo cercanos aumenta en un 20% y su Protección de Escudo aumenta en un 30% durante 3 . Este efecto puede tener lugar cada 0.5 s y se activa incluso cuando el personaje que lleva equipado este conjunto de artefactos está en tu equipo pero no en combate.",
        "piezas": ["Flor del Honor", "Pluma de Guerra Ceremonial", "Reloj de Sol de Oricalco", "Copa del Juramento",
                   "Yelmo Vetusto del General"]
    },
    {
        "id": 14,
        "nombre": "Llamas Albinas",
        "bonus_2piezas": "Daño Físico +25%",
        "bonus_4piezas": "Al atacar a un enemigo con una Habilidad Elemental, el ATQ aumenta en un 9% durante 7 s. Este efecto puede acumularse hasta 2 veces y activarse cada 0.3 s. Al alcanzar 2 acumulaciones, el efecto de dos piezas del conjunto aumenta en un 100% veces.",
        "piezas": ["Flor Inmaculada", "Pluma del Doctor Sabio", "Momento de Cese", "Cáliz de la Transcendencia", "Máscara de la Burla"]
    },
    {
        "id": 15,
        "nombre": "Reminiscencia de la Purificación",
        "bonus_2piezas": "ATQ +18%",
        "bonus_4piezas": "Si el personaje tiene 15 pts. de Energía Elemental o más, perderá 15 pts. al realizar una Habilidad Elemental y el daño infligido con los Ataques Normales, Cargados y Descendentes aumentará en un 50% durante 10 s. Este efecto no puede activarse más de una vez simultáneamente.",
        "piezas": ["Flor del Entrelazamiento", "Flecha de la Nostalgia", "Reloj de la Transitoriedad", "Corazón de la Esperanza",
                   "Máscara de la Mutabilidad"]
    },
    {
        "id": 16,
        "nombre": "Emblema de Destino",
        "bonus_2piezas": "Recarga de Energía +20%",
        "bonus_4piezas": "Aumenta el daño infligido con la Habilidad Definitiva en una cantidad equivalente al 25% de la Recarga de Energía. Se puede obtener un aumento del 75% como máximo.",
        "piezas": ["Guardamano del Honor", "Pluma de la Laceración", "Inrou de la Tempestad", "Cáliz Escarlata",
                   "Casco Ornamentado"]
    },
    {
        "id": 17,
        "nombre": "Cáscara de Sueños Opulentos",
        "bonus_2piezas": "DEF +30%",
        "bonus_4piezas": "El personaje que equipe este conjunto de artefactos obtendrá el efecto de 'curiosidad' en las siguientes circunstancias: al golpear a un enemigo con un ataque Geo, obtiene una carga, lo cual solo puede ocurrir una vez cada 0.3 s; mientras está en tu equipo pero no en combate, obtiene una carga cada 3 s. Este efecto puede acumularse hasta 4 veces, y cada carga aumenta en un 6% la DEF y otorga un 6% de Bono de Daño Geo. Si en 6 s no obtiene una carga de curiosidad, el personaje perderá una acumulación.",
        "piezas": ["era del Esplendor", "Pluma de la Opulencia", "Canto de la Vida", "Calabaza del Despertar",
                   "Sombrero del Trotamundos"]
    },
    {
        "id": 18,
        "nombre": "Perla Oceánica",
        "bonus_2piezas": "Bono de Curación +15%",
        "bonus_4piezas": "Cuando el personaje que equipa este conjunto de artefactos cura a otro, crea el efecto de 'burbuja marina' durante 3 s, el cual registra la cantidad de Vida regenerada (incluida la regenerada por encima del 100%). Tras ello, la burbuja marina estalla e inflige contra los enemigos cercanos un daño basado en el 90% de la cantidad regenerada. Este daño se calcula de manera similar al de las reacciones de Electrocargado, Superconductor, etc., pero no varía en función de la Maestría Elemental, el nivel del personaje o el bono de daño de las reacciones. Solo se puede crear una burbuja marina cada 3.5 s, la cual solo puede registrar un máximo de 30 000 pts. de Vida regenerada, incluyendo la regenerada por encima del 100%. Además, solo puede existir una burbuja marina en tu equipo al mismo tiempo. Cuando el personaje que equipa este conjunto de artefactos está en el equipo pero no en combate, también podrá activar este efecto.",
        "piezas": ["Flor marina", "Pluma del Palacio de las Profundidades", "Cauri de ña Despedida", "Jaula de Perlas",
                   "Corona de Watatsumi"]
    },
    {
        "id": 19,
        "nombre": "Deceso del Cinabrio",
        "bonus_2piezas": "ATQ +18%",
        "bonus_4piezas": "Al usar la Habilidad Definitiva, obtienes el efecto de 'destello emergente' durante 16 segundos, el cual aumenta el ATQ en un 8% y, además, hace que cada vez que el personaje pierda Vida, su ATQ aumente en un 10% adicional. Este efecto solo puede aumentar el ATQ un máximo de 4 veces de esta manera y activarse una vez cada 0.8 s. Los efectos de destello emergente se disiparán si el personaje es retirado de combate. Si el personaje vuelve a usar la Habilidad Definitiva mientras dicho efecto está activo, el destello emergente original también se disipará.",
        "piezas": ["Flor de la Vitalidad", "Pluma del Resplandor", "Reliquia Solar", "Grabación del Contrato",
                   "Máscara Atronadora"]
    },
    {
        "id": 20,
        "nombre": "Eco del Sacrificio",
        "bonus_2piezas": "ATQ +18%",
        "bonus_4piezas": "Al golpear a un enemigo con un Ataque Normal, hay una probabilidad del 36% de activar el efecto de 'ritual del valle', el cual aumenta el Daño de Ataque Normal en una cantidad equivalente al 70% del ATQ. Este efecto se anula 0.05 segundos después de infligir daño con un Ataque Normal. Si dicho ataque no activa ritual del valle, la probabilidad de activarlo con el siguiente golpe de Ataque Normal aumenta en un 20%. Esta activación solo puede ocurrir una vez cada 0.2 segundos.",
        "piezas": ["Flor Aromaespíritu", "Hoja de Jade", "Símbolo Ceremonial", "Taza de la Fuente",
                   "Aretes Torrenciales"]
    },
    {
        "id": 21,
        "nombre": "Recuerdos del Bosque",
        "bonus_2piezas": "Bono de Daño Dendro +15%",
        "bonus_4piezas": "Tras golpear a un enemigo con una Habilidad Elemental o Definitiva, la RES Dendro de dicho enemigo se reduce en un 30% durante 8 segundos. Este efecto se puede activar incluso cuando el personaje que lleva este conjunto equipado está en tu equipo pero no en combate.",
        "piezas": ["Visitante del Laberinto", "Sabio de la Espesura", "Fenecimiento de la Sabiduría", "Lámpara del Exilio",
                   "Corona Láurea"]
    },
    {
        "id": 22,
        "nombre": "Sueños Áureos",
        "bonus_2piezas": "Maestría Elemental +80 pts",
        "bonus_4piezas": "Tras causar una Reacción Elemental, el personaje que lleve equipado este conjunto obtiene durante 8 segundos los siguientes fortalecimientos en función de los tipos elementales de los miembros del equipo: por cada personaje del mismo tipo elemental que el portador de este conjunto, el ATQ aumenta en un 14%; por cada personaje de tipo elemental distinto al portador de este conjunto, la Maestría Elemental aumenta en 50 pts. Cada uno de estos efectos se calcula para un máximo de 3 personajes. Este efecto solo se puede activar una vez cada 8 segundos, y se activará incluso cuando el personaje que lleva este conjunto equipado esté en tu equipo pero no en combate.",
        "piezas": ["Flor de Metal Onírica", "Pluma del Jusgamiento", "Tiempos Dorados", "Festín Final",
                   "Reminiscencia del Rey del Desierto"]
    },
    {
        "id": 23,
        "nombre": "Épica del Pabellón del Desierto",
        "bonus_2piezas": "Bono de Daño Anemo +15%",
        "bonus_4piezas": "Tras golpear a un enemigo con un Ataque Cargado, la Vel. de Ataque Normal del personaje aumenta en un 10%, y el daño de Ataque Normal, Cargado y Descendente aumenta en un 40% durante 15 s.",
        "piezas": ["Inicios de la Capital de los Reyes", "Fin de los Reinos Dorados", "Reloj del Extravío", "Salvaguardia del Sueño Embriagador",
                   "Legado del Heredero del Desierto"]
    },
    {
        "id": 24,
        "nombre": "Flor Olvidada del Paraíso",
        "bonus_2piezas": "Maestría Elemental +80 pts",
        "bonus_4piezas": "Aumenta en un 40% el daño que inflige el portador de este conjunto con las reacciones de Florecimiento, Sobreflorecimiento y Crepitar. Además, cuando el portador de este conjunto causa alguna de estas reacciones, el bono anterior aumenta en un 25%. Este efecto dura 10 s, puede acumularse hasta 4 veces y ocurrir una vez por segundo. Puede activarse incluso cuando el portador del conjunto está en tu equipo pero no en combate.",
        "piezas": ["Esplendor de la Dama Luna", "Festín del Marchitamiento", "Tiempo Estancado", "Frasco Mágico del la Confidencia",
                   "Corona de Amastista"]
    },
    {
        "id": 25,
        "nombre": "Sueño de la Ninfa",
        "bonus_2piezas": "Bono de daño Hydro +15%",
        "bonus_4piezas": "Tras golpear a un enemigo con un Ataque Normal, Cargado o Descendente o una Habilidad Elemental o Definitiva, se genera 1 carga de “reflejo de la ninfa” durante 8 s. Con 1/2/3 o más cargas, el ATQ aumenta en un 7/16/25% y el Bono de Daño Hydro aumenta en un 4/9/15%. Las cargas de reflejo de la ninfa creadas con un Ataque Normal, Cargado o Descendente o con la Habilidad Elemental o Definitiva son independientes entre sí.",
        "piezas": ["Flor del Periplo", "Pluma del Brujo Maléfico", "Asiduidad de las Ninfas", "Fiesta del Té de la Valentía",
                   "Monóculo del Dragón Protervo"]
    },
    {
        "id": 26,
        "nombre": "Fulgor de Vurukasha",
        "bonus_2piezas": "Vida +20%",
        "bonus_4piezas": "El daño de la Habilidad Elemental y Definitiva aumenta en un 10%. Cuando el portador de este artefacto recibe daño, el incremento de daño anteriormente mencionado aumenta en un 80% durante 5 s. Este efecto puede acumularse hasta 5 veces, cada acumulación se calcula de manera independiente y se puede activar incluso cuando el portador está en tu equipo pero no en combate.",
        "piezas": ["Estambre Primordial de la Jvarena", "Pluma Cromática", "Marchitamiento de Antaño", "Festín del Júbilo Inconmensurable",
                   "Corazón Refulgente de la Jvarena"]
    },
    {
        "id": 27,
        "nombre": "Cazador Fantasmal",
        "bonus_2piezas": "Daño de Atque Normal y Cargado +15%",
        "bonus_4piezas": "Cuando la Vida del personaje aumenta o disminuye, la Prob. CRIT aumenta en un 12%. Este efecto dura 5 s y puede acumularse hasta 3 veces.",
        "piezas": ["Broche Floral del Cazador", "Obertura Mestra", "Reloj del Veredicto", "Licorera del Olvido",
                   "Semblante del Veterano"]
    },
    {
        "id": 28,
        "nombre": "Compañía Dorada",
        "bonus_2piezas": "Daño de Habilidad Elemental +20%",
        "bonus_4piezas": "Aumenta en un 20% el daño infligido con la Habilidad Elemental. Además, cuando el personaje está en tu equipo pero no en combate, el daño de dicha habilidad aumenta en un 20% adicional. Este efecto se anula 2 s después de entrar en el campo de batalla.",
        "piezas": ["Variación del Ave Dorada", "Pluma del Ave Dorada", "Preludio de la Era Dorada", "Clamor de la Noche Dorada",
                   "Condecoración de la Compañía Dorada"]
    },
    {
        "id": 29,
        "nombre": "Fragmento de la Armonía Fantasiosa",
        "bonus_2piezas": "ATQ +18%",
        "bonus_4piezas": "Cuando el valor de un pacto vital aumenta o disminuye, el daño que inflige el personaje aumenta en un 18%. Este efecto dura 6s y puede acumularse hasta 3 veces.",
        "piezas": ["Preludio de la Sinfonía Armónica", "Nocturno del Mar de Antaño", "Gran Burla del Giro del Destino", "Rapsodia del Icor Derramado",
                   "Vals Fantasioso de la Ruina"]
    },
    {
        "id": 30,
        "nombre": "Ensoñación Inacabada",
        "bonus_2piezas": "ATQ +18%",
        "bonus_4piezas": "3s después de salir de combate, el daño infligido aumenta en un 50%. Si estando en combate han pasado más de 6s sin que haya ningún enemigo cercano quemado, dicho aumento de daño irá disminuyendo en un 10% por segundo, hasta llegar al 0%. Si hay algún enemigo cercano quemado, el daño infligido aumenta en un 10% por segundo, hasta llegar al 50%. Estos efectos se pueden activar incluso cuando el personaje que lleva equipado este conjunto de artefactos está en tu equipo pero no en uso.",
        "piezas": ["Flor Secreta Rutilante", "Cola Esmeralda Descolorida", "Momento de Aprehensión", "Jarra del Gran Plan",
                   "Corona Descoronada"]
    },
    {
        "id": 31,
        "nombre": "Murmullo del Bosque Reverberante",
        "bonus_2piezas": "ATQ +18%",
        "bonus_4piezas": "Tras usar la Habilidad Elemental, el personaje obtiene un 20% de Bono de Daño Geo durante 10 s. Si está protegido por un escudo creado mediante la reacción de Cristalización, el Bono de Daño Geo aumenta adicionalmente en un 150%. Este aumento adicional se eliminará 1 s después de perder el escudo creado mediante Cristalización.",
        "piezas": ["Flor Ornamental de la Abnegación", "Pluma de la Sinceridad", "Reloj de Arena de la Fidelidad", "Tintero de la Vehemencia",
                   "Sombrero del Afecto"]
    },
    {
        "id": 32,
        "nombre": "Son de Antaño",
        "bonus_2piezas": "Bono de Curación +15%",
        "bonus_4piezas": "Cuando el portador de este conjunto realiza una curación, crea el efecto de “añoranza” durante 6 s, el cual registra la cantidad de Vida recuperada (incluyendo el exceso de curación).Al terminar la duración, el efecto de añoranza se convierte en el de 'marea de antaño', de manera que cuando tu personaje en uso golpea a un enemigo con un Ataque Normal, Cargado o Descendente o con su Habilidad Elemental o Definitiva, el daño que inflige dicho personaje aumenta en una cantidad equivalente al 8% de la cantidad de Vida recuperada y registrada por añoranza. El efecto de marea de antaño se elimina tras activarse 5 veces o después de 10 s. Por su parte, el efecto de añoranza solo puede registrar un máximo de 15 000 pts. de Vida recuperada y solo puede existir uno al mismo tiempo, pero puede registrar la Vida recuperada por varios portadores de este conjunto. Este efecto se puede activar incluso cuando el portador está en tu equipo pero no en uso.",
        "piezas": ["Juramento Olvidado de Antaño", "Remembranza Fugaz de Antaño", "Tañido de Antaño", "Sueño Prometido de Antaño",
                   "Poema Legado de Antaño"]
    },
    {
        "id": 33,
        "nombre": "Códice de Obsidiana",
        "bonus_2piezas": "Cuando el portador de este conjunto está en uso y en el estado de bendición noctámbula, el daño que inflige aumenta en un 15%.",
        "bonus_4piezas": "Cuando el portador de este conjunto consume 1 pt. de noctambulismo mientras está en uso, su Prob. CRIT aumenta en un 40% durante 6 s. Este efecto solo se puede activar una vez cada 1 s.",
        "piezas": ["Anhelo Xenogénico", "Raíz de la Médula Espiritual", "Mito del Reino de la Noche", "Tentempié de la Disputa",
                   "Corona de los Santos"]
    },
    {
        "id": 34,
        "nombre": "Pergamino del Héroe de la Ciudad de las Cenizas",
        "bonus_2piezas": "Cuando un personaje cercano del equipo causa una explosión noctámbula, el portador de este conjunto recupera 6 pts. de Energía Elemental.",
        "bonus_4piezas": "Cuando el portador de este conjunto causa una Reacción Elemental relacionada con su tipo elemental, los Bonos de Daño Elemental relacionados con esa Reacción Elemental de todos los personajes cercanos del equipo aumentan en un 12% durante 15 s. Si el portador de este conjunto está en el estado de bendición noctámbula cuando se activa este efecto, los Bonos de Daño Elemental relacionados con esa Reacción Elemental de dichos personajes aumentan en un 28% adicional durante 20 s. Estos efectos se pueden activar incluso cuando el portador está en tu equipo pero no en uso. Los bonos de daño otorgados por este conjunto de artefactos no se pueden acumular con los de otro conjunto del mismo tipo.",
        "piezas": ["Talismán del Domador de Bestias", "Distintivo de los Patrullamontañas", "Reloj de Sol Dorado de la Mistagoga", "Cáliz en Garra del Erudito Itinerante",
                   "Máscara Emplumada del Gerrero Maligno"]
    },
    {
        "id": 35,
        "nombre": "Réquiem del Corredor",
        "bonus_2piezas": "Bono de Daño Cryo +15%",
        "bonus_4piezas": "Cuando el portador de este conjunto tiene 0 pts. de Energía Elemental, tanto el daño de su Ataque Normal como el de su Habilidad Definitiva aumentan en un 60%. Cuando dicho portador inflige daño con su Ataque Normal, el aumento de daño de la Habilidad Definitiva se anulará durante 6 s. Después de que el portador inflija daño con su Habilidad Definitiva, el aumento de daño del Ataque Normal anteriormente mencionado se anulará durante 6 s. Este efecto puede activarse incluso cuando el personaje que lleva este conjunto está en tu equipo pero no en uso.",
        "piezas": ["Canción Reverberante del Corredor", "Promesa Perdurable del Corredor", "Momento Olvidado del Corredor", "Gran Banquete del Corredor",
                   "Corona Perdida del Corredor"]
    },
    {
        "id": 36,
        "nombre": "Juramento de la Noche",
        "bonus_2piezas": "Aumenta en un 25% el daño del Ataque Descendente.",
        "bonus_4piezas": "Cuando el portador de este conjunto golpea a un enemigo con un Ataque Descendente/Ataque Cargado/Habilidad Elemental, obtiene 1/2/2 cargas de 'resplandor eterno'. Los Ataques Descendentes, Ataques Cargados o Habilidades Elementales pueden activar este efecto una vez por segundo de forma independiente. Resplandor eterno: el daño de los Ataques Descendentes aumenta en un 15% durante 6 s. Este efecto puede acumularse hasta 5 veces y la duración de cada acumulación se calcula de manera independiente.",
        "piezas": ["Juramento del Lamparero", "Pluma del Ruiseñor", "Campana Fúnebre del Inmortal", "Cuerno Insonoro",
                   "Morrión Contaminado"]
    }

]

# Crear documento
impl = md.getDOMImplementation()
doc = impl.createDocument(None, "sets_artefactos", None)
root = doc.documentElement

# Generar nodos para cada set
for set_data in sets_data:
    set_node = doc.createElement("set")
    set_node.setAttribute("id", str(set_data["id"]))

    nombre = doc.createElement("nombre")
    nombre.appendChild(doc.createTextNode(set_data["nombre"]))
    set_node.appendChild(nombre)

    bonus2 = doc.createElement("bonus_2piezas")
    bonus2.appendChild(doc.createTextNode(set_data["bonus_2piezas"]))
    set_node.appendChild(bonus2)

    bonus4 = doc.createElement("bonus_4piezas")
    bonus4.appendChild(doc.createTextNode(set_data["bonus_4piezas"]))
    set_node.appendChild(bonus4)

    piezas = doc.createElement("piezas")
    for i, pieza_nombre in enumerate(set_data["piezas"]):
        pieza = doc.createElement("pieza")
        tipo = ["Flor de la Vida", "Pluma de la Muerte", "Reloj del Eon", "Caliz de Eonothem", "Tiara de Logos"][i]
        pieza.setAttribute("tipo", tipo)
        pieza.appendChild(doc.createTextNode(pieza_nombre))
        piezas.appendChild(pieza)
    set_node.appendChild(piezas)

    root.appendChild(set_node)

# Guardar el documento
with open("sets_artefactos.xml", "w", encoding="utf-8") as f:
    f.write(doc.toprettyxml(indent="  "))

print("Archivo sets_artefactos.xml generado")