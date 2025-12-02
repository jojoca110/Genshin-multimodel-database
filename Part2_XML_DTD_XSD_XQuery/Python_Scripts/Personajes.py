import xml.dom.minidom as md

# Datos de personajes
personajes_data = [{"id": 1,"nombre":"Albedo", "elemento": "Geo","rareza": 5, "tipo_arma": "Mandoble", "region": "Mondstadt"},
                   {"id": 2,"nombre":"Alhacen", "elemento": "Dendro", "rareza": 5, "tipo_arma": "Espada", "region": "Sumeru"},
                   {"id": 3,"nombre":"Amber", "elemento": "Pyro","rareza": 4, "tipo_arma": "Arco", "region": "Mondstadt"},
                   {"id": 4,"nombre":"Arataki Itto", "elemento":"Geo","rareza": 5,"tipo_arma": "Mandoble", "region": "Inazuma"},
                   {"id": 5,"nombre":"Arlecchino", "elemento": "Pyro","rareza": 5, "tipo_arma": "Lanza", "region": "Snezhnaya"},
                   {"id": 6,"nombre":"Baizhu", "elemento": "Dendro","rareza": 5, "tipo_arma": "Catalizador", "region": "Liyue"},
                   {"id": 7,"nombre":"Beidou", "elemento": "Electro","rareza": 4,"tipo_arma": "Mandoble", "region": "Liyue"},
                   {"id": 8,"nombre":"Bennet", "elemento": "Pyro","rareza": 4, "tipo_arma": "Espada", "region": "Mondstadt"},
                   {"id": 9,"nombre":"Barbara", "elemento": "Hydro","rareza": 4, "tipo_arma": "Catalizador", "region": "Mondstadt"},
                   {"id": 10,"nombre":"Candace", "elemento": "Hydro","rareza": 4, "tipo_arma": "Lanza", "region": "Sumeru"},
                   {"id": 11,"nombre":"Charlotte", "elemento":"Cryo","rareza": 4, "tipo_arma": "Catalizador", "region": "Fontaine"},
                   {"id": 12,"nombre":"Chasca", "elemento": "Anemo","rareza": 5, "tipo_arma": "Arco", "region": "Natlan"},
                   {"id": 13,"nombre":"Chevreuse", "elemento": "Pyro","rareza": 4, "tipo_arma": "Lanza", "region": "Fontaine"},
                   {"id": 14,"nombre":"Chiori", "elemento": "Geo","rareza": 5, "tipo_arma": "Espada", "region": "Inazuma"},
                   {"id": 15,"nombre":"Chongyun", "elemento": "Cryo","rareza": 4,"tipo_arma": "Mandoble", "region": "Liyue"},
                   {"id": 16,"nombre":"Citlali", "elemento": "Cryo","rareza": 5, "tipo_arma": "Catalizador", "region": "Natlan"},
                   {"id": 17,"nombre":"Clorinde", "elemento": "Electro","rareza": 5, "tipo_arma": "Espada", "region": "Fontaine"},
                   {"id": 18,"nombre":"Collei", "elemento": "Dendro","rareza": 4, "tipo_arma": "Arco", "region": "Sumeru"},
                   {"id": 19,"nombre":"Cyno", "elemento": "Electro","rareza": 5, "tipo_arma": "Lanza", "region": "Sumeru"},
                   {"id": 20,"nombre":"Dehya", "elemento":"Pyro" ,"rareza": 5,"tipo_arma": "Mandoble", "region": "Sumeru"},
                   {"id": 21,"nombre":"Diluc", "elemento": "Pyro","rareza": 5,"tipo_arma": "Mandoble", "region": "Mondstadt"},
                   {"id": 22,"nombre":"Diona", "elemento": "Cryo","rareza": 4, "tipo_arma": "Arco", "region": "Mondstadt"},
                   {"id": 23,"nombre":"Dori", "elemento": "Electro","rareza": 4,"tipo_arma": "Mandoble", "region": "Sumeru"},
                   {"id": 24,"nombre":"Emilie", "elemento": "Dendro","rareza": 5, "tipo_arma": "Lanza", "region": "Fontaine"},
                   {"id": 25,"nombre":"Eula", "elemento": "Cryo","rareza": 5,"tipo_arma": "Mandoble", "region": "Mondstadt"},
                   {"id": 26,"nombre":"Faruzan", "elemento": "Anemo","rareza": 4, "tipo_arma": "Arco", "region": "Sumeru"},
                   {"id": 27,"nombre":"Fishl", "elemento":"Electro" ,"rareza": 4, "tipo_arma": "Arco", "region": "Mondstadt"},
                   {"id": 28,"nombre":"Freminet", "elemento": "Cryo","rareza": 4,"tipo_arma": "Mandoble", "region": "Fontaine"},
                   {"id": 29,"nombre":"Furina", "elemento": "Hydro","rareza": 5, "tipo_arma": "Espada", "region": "Fontaine"},
                   {"id": 30,"nombre":"Gaming", "elemento": "Pyro","rareza": 4,"tipo_arma": "Mandoble", "region": "Liyue"},
                   {"id": 31,"nombre":"Ganyu", "elemento": "Cryo","rareza": 5, "tipo_arma": "Arco", "region": "Liyue"},
                   {"id": 32,"nombre":"Gorou", "elemento": "Geo","rareza": 4, "tipo_arma": "Arco", "region": "Inazuma"},
                   {"id": 33,"nombre":"Hu Tao", "elemento": "Pyro","rareza": 5, "tipo_arma": "Lanza", "region": "Liyue"},
                   {"id": 34,"nombre":"Iansan", "elemento": "Electro","rareza": 4, "tipo_arma": "Lanza", "region": "Natlan"},
                   {"id": 35,"nombre":"Jean", "elemento": "Anemo","rareza": 5, "tipo_arma": "Espada", "region": "Mondstadt"},
                   {"id": 36,"nombre":"Kachina", "elemento":"Geo" ,"rareza": 4, "tipo_arma": "Lanza", "region": "Natlan"},
                   {"id": 37,"nombre":"Kaedehara Kazuha", "elemento": "Anemo","rareza": 5, "tipo_arma": "Espada", "region": "Inazuma"},
                   {"id": 38,"nombre":"Kaeya", "elemento": "Cryo","rareza": 4, "tipo_arma": "Espada", "region": "Mondstadt"},
                   {"id": 39,"nombre":"Kamisato Ayaka", "elemento": "Hydro","rareza": 5, "tipo_arma": "Espada", "region": "Inazuma"},
                   {"id": 40,"nombre":"Kamisato Ayato", "elemento": "Hydro","rareza": 5, "tipo_arma": "Espada", "region": "Inazuma"},
                   {"id": 41,"nombre":"Kaveh", "elemento": "Dendro","rareza": 4,"tipo_arma": "Mandoble", "region": "Sumeru"},
                   {"id": 42,"nombre":"Keching", "elemento": "Electro","rareza": 5, "tipo_arma": "Espada", "region": "Liyue"},
                   {"id": 43,"nombre":"Kinich", "elemento":"Dendro" ,"rareza": 5,"tipo_arma": "Mandoble", "region": "Natlan"},
                   {"id": 44,"nombre":"Kirara", "elemento":"Dendro" ,"rareza": 4, "tipo_arma": "Espada", "region": "Inazuma"},
                   {"id": 45,"nombre":"Klee", "elemento": "Pyro","rareza": 5, "tipo_arma": "Catalizador", "region": "Mondstadt"},
                   {"id": 46,"nombre":"Kujou Sara", "elemento": "Electro","rareza": 4, "tipo_arma": "Arco", "region": "Inazuma"},
                   {"id": 47,"nombre":"Kuki Shinobi", "elemento": "Electro","rareza": 4, "tipo_arma": "Espada", "region": "Inazuma"},
                   {"id": 48,"nombre":"Laila", "elemento": "Cryo","rareza": 4, "tipo_arma": "Espada", "region": "Sumeru"},
                   {"id": 49,"nombre":"Lan Yan", "elemento": "Anemo","rareza": 4, "tipo_arma": "Catalizador", "region": "Liyue"},
                   {"id": 50,"nombre":"Lisa", "elemento": "Electro","rareza": 4, "tipo_arma": "Catalizador", "region": "Mondstadt"},
                   {"id": 51,"nombre":"Lynette", "elemento": "Anemo","rareza": 4, "tipo_arma": "Espada", "region": "Fontaine"},
                   {"id": 52,"nombre":"Lyney", "elemento": "Pyro","rareza": 5, "tipo_arma": "Arco", "region": "Fontaine"},
                   {"id": 53,"nombre":"Mavuika", "elemento": "Pyro","rareza": 5,"tipo_arma": "Mandoble", "region": "Natlan"},
                   {"id": 54,"nombre":"Mika", "elemento": "Cryo","rareza": 4, "tipo_arma": "Lanza", "region": "Mondstadt"},
                   {"id": 55,"nombre":"Mona", "elemento": "Hydro","rareza": 5, "tipo_arma": "Catalizador", "region": "Mondstadt"},
                   {"id": 56,"nombre":"Mualani", "elemento": "Hydro","rareza": 5, "tipo_arma": "Catalizador", "region": "Natlan"},
                   {"id": 57,"nombre":"Nahida", "elemento": "Dendro","rareza": 5, "tipo_arma": "Catalizador", "region": "Sumeru"},
                   {"id": 58,"nombre":"Navia", "elemento": "Geo","rareza": 5,"tipo_arma": "Mandoble", "region": "Fontaine"},
                   {"id": 59,"nombre":"Neuvillette", "elemento": "Hydro","rareza": 5, "tipo_arma": "Catalizador", "region": "Fontaine"},
                   {"id": 60,"nombre":"Nilou", "elemento": "Hydro","rareza": 5, "tipo_arma": "Espada", "region": "Sumeru"},
                   {"id": 61,"nombre":"Ninguang", "elemento": "Geo","rareza": 4, "tipo_arma": "Catalizador", "region": "Liyue"},
                   {"id": 62,"nombre":"Noelle", "elemento": "Geo","rareza": 4,"tipo_arma": "Mandoble", "region": "Mondstadt"},
                   {"id": 63,"nombre":"Ororon", "elemento": "Electro","rareza": 4, "tipo_arma": "Arco", "region": "Natlan"},
                   {"id": 64,"nombre":"Qiqi", "elemento": "Cryo","rareza": 5, "tipo_arma": "Espada", "region": "Liyue"},
                   {"id": 65,"nombre":"Razor", "elemento": "Electro","rareza": 4,"tipo_arma": "Mandoble", "region": "Mondstadt"},
                   {"id": 66,"nombre":"Rosaria", "elemento": "Cryo","rareza": 4, "tipo_arma": "Lanza", "region": "Mondstadt"},
                   {"id": 67,"nombre":"Sacarosa", "elemento": "Anemo","rareza": 4, "tipo_arma": "Catalizador", "region": "Mondstadt"},
                   {"id": 68,"nombre":"Sangonomiya Kokomi", "elemento": "Hydro","rareza": 5, "tipo_arma": "Catalizador", "region": "Inazuma"},
                   {"id": 69,"nombre":"Sayu", "elemento": "Anemo","rareza": 4,"tipo_arma": "Mandoble", "region": "Inazuma"},
                   {"id": 70,"nombre":"Sethos", "elemento": "Electro","rareza": 4, "tipo_arma": "Arco", "region": "Sumeru"},
                   {"id": 71,"nombre":"Shenhe", "elemento": "Cryo","rareza": 5, "tipo_arma": "Lanza", "region": "Liyue"},
                   {"id": 72,"nombre":"Shikanoin Heizou", "elemento": "Anemo","rareza": 4, "tipo_arma": "Catalizador", "region": "Inazuma"},
                   {"id": 73,"nombre":"Shogun Raiden", "elemento": "Electro","rareza": 5, "tipo_arma": "Lanza", "region": "Inazuma"},
                   {"id": 74,"nombre":"Sigewinne", "elemento": "Hydro","rareza": 5, "tipo_arma": "Arco", "region": "Fontaine"},
                   {"id": 75,"nombre":"Tartaglia", "elemento": "Hydro","rareza": 5, "tipo_arma": "Arco", "region": "Snezhnaya"},
                   {"id": 76,"nombre":"Thoma", "elemento": "Pyro","rareza": 4, "tipo_arma": "Lanza", "region": "Mondstadt"},
                   {"id": 77,"nombre":"Tignari", "elemento": "Dendro","rareza": 5, "tipo_arma": "Arco", "region": "Sumeru"},
                   {"id": 78,"nombre":"Trotamundos", "elemento": "Anemo","rareza": 5, "tipo_arma": "Catalizador", "region": "Inazuma"},
                   {"id": 79,"nombre":"Varesa", "elemento": "Electro","rareza": 5, "tipo_arma": "Catalizador", "region": "Natlan"},
                   {"id": 80,"nombre":"Venti", "elemento": "Anemo","rareza": 5, "tipo_arma": "Arco", "region": "Mondstadt"},
                   {"id": 81,"nombre":"Wriothesley", "elemento": "Cryo","rareza": 5, "tipo_arma": "Catalizador", "region": "Fontaine"},
                   {"id": 82,"nombre":"Xiangling", "elemento": "Pyro","rareza": 4, "tipo_arma": "Lanza", "region": "Liyue"},
                   {"id": 83,"nombre":"Xianyun", "elemento": "Anemo","rareza": 5, "tipo_arma": "Catalizador", "region": "Liyue"},
                   {"id": 84,"nombre":"Xiao", "elemento": "Anemo","rareza": 5, "tipo_arma": "Lanza", "region": "Liyue"},
                   {"id": 85,"nombre":"Xilonen", "elemento": "Geo","rareza": 5, "tipo_arma": "Espada", "region": "Natlan"},
                   {"id": 86,"nombre":"Xinqiu", "elemento": "Hydro","rareza": 4, "tipo_arma": "Espada", "region": "Liyue"},
                   {"id": 87,"nombre":"Xinyian", "elemento": "Pyro","rareza": 4,"tipo_arma": "Mandoble", "region": "Liyue"},
                   {"id": 88,"nombre":"Yae Miko", "elemento": "Electro","rareza": 5, "tipo_arma": "Catalizador", "region": "Inazuma"},
                   {"id": 89,"nombre":"Yanfei", "elemento": "Pyro","rareza": 4, "tipo_arma": "Catalizador", "region": "Liyue"},
                   {"id": 90,"nombre":"Yaoyao", "elemento": "Dendro","rareza": 4, "tipo_arma": "Lanza", "region": "Liyue"},
                   {"id": 91,"nombre":"Yelan", "elemento": "Hydro","rareza": 5, "tipo_arma": "Arco", "region": "Liyue"},
                   {"id": 92,"nombre":"Yoimiya", "elemento": "Pyro","rareza": 5, "tipo_arma": "Arco", "region": "Inazuma"},
                   {"id": 93,"nombre":"Yumemizuki Mizuki", "elemento": "Anemo","rareza": 5, "tipo_arma": "Catalizador", "region": "Inazuma"},
                   {"id": 94,"nombre":"Yun Jin", "elemento": "Geo","rareza": 4, "tipo_arma": "Lanza", "region": "Liyue"},
                   {"id": 95,"nombre":"Zhongli", "elemento": "Geo","rareza": 5, "tipo_arma": "Lanza", "region": "Liyue"}]


# Datos de habilidades
habilidades = {
    "Albedo": {"normal": "Tecnica de espada de Favonius- Abor", "elemental": "Abiogénesis: Isotoma solar", "definitiva": "Creacion: Marea tectonica"},
    "Alhacen": {"normal": "Metodo abductivo", "elemental": "Universalidad: Emulacion teoretica", "definitiva": "Enajenacion: Contriccion fenomenologica"},
    "Amber": {"normal": "As de la arqueria", "elemental": "Marioneta explosiva", "definitiva": "Lluvia ardiente"},
    "Arataki Itto": {"normal": "Heroe del combate", "elemental": "Exterminio del mal: ¡Embestida taurina!", "definitiva": "Rey oni maligno: ¡Itto contra todos!"},
    "Arlecchino": {"normal": "Invitacion a una decapitacion", "elemental": "Que todo sea cenizas", "definitiva": "Ascenso lunaciago"},
    "Baizhu": {"normal":"Acupuntura clasica", "elemental": "Diagnostico universal","definitiva": "Sanacion holisitca" },
    "Beidou": {"normal":"Conquista del oceano", "elemental": "Invocadora de mareas","definitiva": "Quebrantatormentas" },
    "Benett": {"normal":"Espada de la suerte", "elemental": "Sobrecarga de pasion","definitiva": "Aventura maravillosa" },
    "Barbara": {"normal":"Murmullo del agua", "elemental": "Que empiece el concierto","definitiva": "Milagro brillante" },
    "Candace": {"normal":"Lanza radiante- En guardia", "elemental": "Rito sagrado: Garza guardiana","definitiva": "Rito sagrado: marea de aguzanieves" },
    "Charlotte": {"normal":"Criografia", "elemental": "Enfoque: Composicion gelida","definitiva": "Encuadre: Corroboracion integral" },
    "Chasca": {"normal":"Corriente plumifera", "elemental": "Riendas persiguesombras","definitiva": "Asalto espectral" },
    "Chevreuse": {"normal":"Bayoneta de vanguardia (modificada)", "elemental": "Fuego rapido de proximidad e intercepcion","definitiva": "Bombardeo radial" },
    "Chiori": {"normal":"Tecnica tejecorazones", "elemental": "Caricia de mangas","definitiva": "Filos gemelos: Desenvaine aligero" },
    "Chongyun": {"normal":"Desgracia de los demonios", "elemental": "Filo espiritual: Estratos de escarcha Chonghua","definitiva": "Filo espiritual: Estrella cortanubes" },
    "Citlali": {"normal":"Espiritismo atrapasombras", "elemental": "Estrella negra albaescarcha","definitiva": "Edicto multiastral" },
    "Clorinde": {"normal":"Credo fantasmal", "elemental": "Caza noctambula","definitiva": "Destello final" },
    "Collei": {"normal":"Elogio de la arqueria", "elemental": "Caricia de las flores","definitiva": "Secreto miauravilloso" },
    "Cyno": {"normal":"Lanza de la invocacion", "elemental": "Rito secreto: Guia de las almas abismales","definitiva": "Rito sagrado: Celeridad lupina" },
    "Dehya": {"normal":"Sacudida aurea", "elemental": "Fundicion infernal","definitiva": "Dentellada ignivoma de la Leona" },
    "Diluc": {"normal":"Espada templada", "elemental": "Filo ardiente","definitiva": "Amanecer" },
    "Diona": {"normal":"Punteria de cazador", "elemental": "zarpazo helado","definitiva": "Coctel asesino" },
    "Dori": {"normal":"Danza de espadas fantasticas (modificada)", "elemental": "Lampara magica: Cañonazo apaciguador","definitiva": "Meticulosidad de Alcazarzaray" },
    "Emilie": {"normal":"Lanza fantasmal (modificada)", "elemental": "Coleccion de fragancias","definitiva": "Representacion perfumada" },
    "Eula": {"normal":"Tecnica de espada de Favonius- Nobleza", "elemental": "Vortice helado","definitiva": "Fulgor glacial" },
    "Faruzan": {"normal":"Disparo parto", "elemental": "Cielo ventosao del Nasamjñin","definitiva": "Camino del ascenso" },
    "Fishl": {"normal":"Flechas del juicio", "elemental": "Vigia de la noche","definitiva": "Ilusion nocturna" },
    "Freminet": {"normal":"Espada vortiginosa", "elemental": "Criopresurizacion","definitiva": "Emboscada cazasombras" },
    "Furina": {"normal":"Convite de la solista", "elemental": "Salon Solitaire","definitiva": "¡Que el mundo entero festeje!" },
    "Gaming": {"normal":"Zarpazo estelar", "elemental": "Ascension bestial","definitiva": "Pirodanza del suanni" },
    "Ganyu": {"normal":"Tecnica del tiro Liutian", "elemental": "Senda de Chilin","definitiva": "Diluvio celestial" },
    "Gorou": {"normal":"Flecha resquebrajadora", "elemental": "Defensa integral canina","definitiva": "Colmillo de la victoria" },
    "Hu Tao": {"normal":"Tecnica de lanza de El Camino", "elemental": "Guia hacia el mas alla","definitiva": "Calma de los espiritus" },
    "Iansan": {"normal":"Punzada pesada", "elemental": "Aceleron relampago","definitiva": "Los tres principios de la fuerza" },
    "Jean": {"normal":"Tecnica de espada de Favonius", "elemental": "Filo de ventisca","definitiva": "Brisa de Dandelion" },
    "Kachina": {"normal":"Riscomordisco", "elemental": "¡Adelante, turbogirador!","definitiva": "¡Ahora voy en serio!" },
    "Kaedehara Kazuha": {"normal":"Tecnica de espado Garyu", "elemental": "Vehemencia estremecedora","definitiva": "Filo de las diez mil hojas" },
    "Kaeya": {"normal":"Tecnica de espada ceremonial", "elemental": "Golpe de escarcha","definitiva": "Vals gelido" },
    "Kamisato Ayaka": {"normal":"Estilo Kamisato- Elegancia", "elemental": "Estilo Kamisato: Flor de hielo","definitiva": "Estilo Kamisato: Senda de escarcha" },
    "Kamisato Ayato": {"normal":"Estilo Kamisato- Marobashi", "elemental": "Estilo Kamisato: Belleza reflejada","definitiva": "Estilo Kamisato: Jardin acueo" },
    "Kaveh": {"normal":"Boceto esquematico", "elemental": "Genio de la arquitectura","definitiva": "Boveda policromada" },
    "Keching": {"normal":"Estilo Yunlai", "elemental": "Retorno estelar","definitiva": "Paseo celestial" },
    "Kinich": {"normal":"Tecnica del sol nocturno", "elemental": "Caza en suspension: Persecucion aerea","definitiva": "Alabado sea el todopoderoso Señor de los Dragones" },
    "Kirara": {"normal":"Kirigami", "elemental": "Nekopatada voladora","definitiva": "Tecnica secreta: Entrega sorpresa" },
    "Klee": {"normal":"¡Buuum!", "elemental": "Bomba saltarina","definitiva": "Chispas explosivas" },
    "Kujou Sara": {"normal":"Tecnica de arco Tengu", "elemental": "Electroinvocacion Tengu","definitiva": "Aplacamiento: Camino de la luz" },
    "Kuki Shinobu": {"normal":"Corte alado Shinobu", "elemental": "Anillo purificador herboatronador","definitiva": "Eleusinia de Narukami" },
    "Laila": {"normal":"Senda radiante", "elemental": "Noche solemne","definitiva": "Sueño acunaestrellas" },
    "Lan Yan": {"normal":"Faisan de agua", "elemental": "Danza briznafenix","definitiva": "Aurora lunar" },
    "Lisa": {"normal":"Toque de relampago", "elemental": "Arco violeta","definitiva": "Rayo de la rosa" },
    "Lynette": {"normal":"Estocada veloz", "elemental": "Ahora me ves...","definitiva": "Truco: Desvio de atencion" },
    "Lyney": {"normal":"Adivina la carta", "elemental": "Luces del desconcierto","definitiva": "Numero final: Desfile prodigioso" },
    "Mavuika": {"normal":"Fuego tejedestinos", "elemental": "Denominacion","definitiva": "Infierno celestial" },
    "Mika": {"normal":"Lanza de Favonius- Punta afilada", "elemental": "Vortice hieloastral","definitiva": "Himno plumiceleste" },
    "Mona": {"normal":"Destino revelado", "elemental": "Espejismo del agua","definitiva": "Orbita divina" },
    "Mualani": {"normal":"Refrescamiento", "elemental": "Escualosurf rompeolas","definitiva": "Misil acuaexplosivo" },
    "Nahida": {"normal":"Akara", "elemental": "Omnisciencia","definitiva": "Corazon ilusorio" },
    "Navia": {"normal":"Declinacion directa", "elemental": "Etiqueta vidriopirica","definitiva": "Aluvion artillero" },
    "Neuvillette": {"normal":"Remanso acuatico", "elemental": "Plañido del resarcimiento","definitiva": "Retorno mareal" },
    "Nilou": {"normal":"Danza de la media luna", "elemental": "Danza de los siete reinos","definitiva": "Danza del loto: Manantial onirico" },
    "Ninguang": {"normal":"Lanzamiento centelleante", "elemental": "Pantalla de jade","definitiva": "Devastaestrellas" },
    "Noelle": {"normal":"Tecnica de espada de Favonius- Criada", "elemental": "Guardianes del corazon","definitiva": "Hora de limpiar" },
    "Ororon": {"normal":"Flecha albergaespiritus", "elemental": "Amaparo de la noche","definitiva": "Eco de la oscuridad" },
    "Qiqi": {"normal":"Tecnica de espada antigua", "elemental": "magia Adeptus: Heraldo de la escarcha","definitiva": "Magia Adeptus: Preservadora de la fortuna" },
    "Razor": {"normal":"Colmillo de acero", "elemental": "Garra y trueno","definitiva": "Colmillo relampago" },
    "Rosaria": {"normal":"lanza eclesiastica", "elemental": "Confesion improninciable","definitiva": "Extremauncion" },
    "Sacarosa": {"normal":"Creacion del Espiritu del Viento", "elemental": "Creacion del espiritu del viento: Experimento 6308","definitiva": "Creacion del espiritu del viento prohibida: Isomorfo 75 tipo II" },
    "Sangonomiya Kokomi": {"normal":"La forma del agua", "elemental": "Juramento de la medusa","definitiva": "Encarnacion de las nereidas" },
    "Sayu": {"normal":"Sable ninja de Los Ocelos", "elemental": "Tecnica '¡Yujuuu!': Colision de viento","definitiva": "Tecnica '¡Yujuuu!': Frenesi tejon" },
    "Sethos": {"normal":"Arqueria de carrizo regia", "elemental": "Rito ancestral: Rugido atronarena","definitiva": "Rito secreto: Luz perforasombras" },
    "Shenhe": {"normal":"Perforaestrellas", "elemental": "Espiritu exorcizador","definitiva": "Encantamiento de la damisela divina" },
    "Shikanoin Heizou": {"normal":"Artes marciales Fudou", "elemental": "Pueñetazo cardiaco","definitiva": "Parada huracanada" },
    "Shogun Raiden": {"normal":"Estilo Genryuu", "elemental": "trascendencia: Presagio maligno","definitiva": "tecnica secreta: Verdad onirica" },
    "Sigewinne": {"normal":"Terapia dirigida", "elemental": "Hidroterapia de rebote","definitiva": "Inyeccion de bondad sobresaturada" },
    "Tartaglia": {"normal":"Torrente cortante", "elemental": "Legado del mal: Olas furiosas","definitiva": "Caos: Obliteracion" },
    "Thoma": {"normal":"Lanza devastadora", "elemental": "Bendicion incandescente","definitiva": "Armadura calcinante" },
    "Tignari": {"normal":"Khanda rompebarreras", "elemental": "Frutos del vijñana","definitiva": "Flecha enredadora artificial" },
    "Trotamundos": {"normal":"Ondeo de estandartes", "elemental": "Ilustracion emplumada: Balada del viento","definitiva": "Kyougen: Cinco actos" },
    "Varesa": {"normal":"¡Usa la cabeza!", "elemental": "Salto del arcoiris nocturno","definitiva": "¡Descenso fulgurante!" },
    "Venti": {"normal":"Punteria divina", "elemental": "Sonata celestial","definitiva": "Gran Oda del Viento" },
    "Wriothesley": {"normal":"Combo glaciodemoledor", "elemental": "Envite ateridor","definitiva": "Devoracion aureosombria" },
    "Xingling": {"normal":"Kung-Fu pasta", "elemental": "Ataque de Guoba","definitiva": "Pyronado" },
    "Xianyun": {"normal":"Palabra vientofloral", "elemental": "Grulla del celaje","definitiva": "Estrellas del crepusculo" },
    "Xiao": {"normal":"Impulso de torbellino", "elemental": "Ciclon de viento lemniscatico","definitiva": "Azote de todos los males" },
    "Xilonen": {"normal":"Caceria de Ehecatl", "elemental": "Mezcla de la yohual","definitiva": "¡Al ritmo del ocelote!" },
    "Xingchiu": {"normal":"Tecnica de espada Guhua", "elemental": "Espada Guhua: lluvia torrencial mortal","definitiva": "Espada Guhua: Sable de lluvia" },
    "Xinyan": {"normal":"Baile ardiente", "elemental": "Desenfreno","definitiva": "Melodia de la rebelion" },
    "Yae Miko": {"normal":"kitsune devorapecados", "elemental": "Maleficio yako: Cerezo kitsune aniquilador","definitiva": "Tecnica secreta suprema: Encarnacion de Kitsune Celestial" },
    "Yanfei": {"normal":"Sello igneo", "elemental": "Trato cerrado","definitiva": "Contrato vinculante" },
    "Yaoyao": {"normal":"Giralanza", "elemental": "Rabanal de las nubes","definitiva": "Jadestello fugaz" },
    "Yelan": {"normal":"Flecha subrepticia", "elemental": "Atadura salvavidas","definitiva": "Dado clarividente" },
    "Yoimiya": {"normal":"Pirotecnia", "elemental": "Danza de la polvora","definitiva": "Saxifraaga de oro" },
    "Yumemizuki Mizuki": {"normal":"Corazon puro, sueños puros", "elemental": "Peregrinaje de Aisa Utamakura","definitiva": "Terapia del manantial de Anraku" },
    "Yun Jin": {"normal":"Caricia de las nubes", "elemental": "Disipadora de nimbos","definitiva": "Estandarte romperrocas" },
    "Zhongli": {"normal":"Lluvia petrea", "elemental": "Dominus lapidis","definitiva": "Lluvia estelar" },
}

# Crear documento
impl = md.getDOMImplementation()
doc = impl.createDocument(None, "personajes", None)
root = doc.documentElement

# Generar nodos para cada personaje
for personaje in personajes_data:
    personaje_node = doc.createElement("personaje")
    personaje_node.setAttribute("id", str(personaje["id"]))

    nombre = doc.createElement("nombre")
    nombre.appendChild(doc.createTextNode(personaje["nombre"]))
    personaje_node.appendChild(nombre)

    elemento = doc.createElement("elemento")
    elemento.appendChild(doc.createTextNode(personaje["elemento"]))
    personaje_node.appendChild(elemento)

    rareza = doc.createElement("rareza")
    rareza.appendChild(doc.createTextNode(str(personaje["rareza"])))
    personaje_node.appendChild(rareza)

    tipo_arma = doc.createElement("tipo_arma")
    tipo_arma.appendChild(doc.createTextNode(personaje["tipo_arma"]))
    personaje_node.appendChild(tipo_arma)

    region = doc.createElement("region")
    region.appendChild(doc.createTextNode(personaje["region"]))
    personaje_node.appendChild(region)

    habs = doc.createElement("habilidades")
    if personaje["nombre"] in habilidades:
        for tipo_hab, nombre_hab in habilidades[personaje["nombre"]].items():
            hab = doc.createElement(tipo_hab)
            hab.appendChild(doc.createTextNode(nombre_hab))
            habs.appendChild(hab)
    personaje_node.appendChild(habs)

    root.appendChild(personaje_node)

# Guardar el documento
with open("personajes.xml", "w", encoding="utf-8") as f:
    f.write(doc.toprettyxml(indent="  "))

print("Archivo personajes.xml generado")