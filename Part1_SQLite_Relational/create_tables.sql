CREATE TABLE JUGADOR (
    id_jugador      INTEGER      PRIMARY KEY,
    nombre_usuario  VARCHAR (50) NOT NULL
                                 UNIQUE,
    nivel           INTEGER      NOT NULL,
    mundo_nivel     INTEGER      NOT NULL,
    fecha_registro  DATE         NOT NULL,
    ultima_conexion DATETIME
);

CREATE TABLE PERSONAJE (
    id_personaje INTEGER      PRIMARY KEY,
    nombre       VARCHAR (50) NOT NULL,
    elemento     VARCHAR (20) NOT NULL,-- Pyro, Hydro, Electro, etc.
    rareza       INTEGER      NOT NULL,
    tipo_arma    VARCHAR (20) NOT NULL-- Espada, Arco, Lanza, etc.
);

CREATE TABLE ARMA (
    id_arma          INTEGER      PRIMARY KEY,
    nombre           VARCHAR (50) NOT NULL,
    tipo_arma        VARCHAR (20) NOT NULL,
    rareza           INTEGER      NOT NULL,
    ataque_base      INTEGER      NOT NULL,
    stat_secundario  VARCHAR (30),
    habilidad_pasiva TEXT
);

CREATE TABLE ARTEFACTO (
    id_artefacto   INTEGER      PRIMARY KEY,
    nombre         VARCHAR (50) NOT NULL,
    tipo_artefacto VARCHAR (20) NOT NULL,-- Flor, Pluma, Reloj, etc.
    id_set         INTEGER      NOT NULL,
    rareza         INTEGER      NOT NULL,
    FOREIGN KEY (
        id_set
    )
    REFERENCES SET_ARTEFACTO (id_set) 
);

CREATE TABLE SET_ARTEFACTO (
    id_set        INTEGER      PRIMARY KEY,
    nombre        VARCHAR (50) NOT NULL
                               UNIQUE,
    bonus_2piezas TEXT,
    bonus_4piezas TEXT
);

CREATE TABLE EQUIPO (
    id_equipo     INTEGER      PRIMARY KEY,
    id_jugador    INTEGER      NOT NULL,
    nombre_equipo VARCHAR (50) NOT NULL,
    personaje_1   INTEGER,
    personaje_2   INTEGER,
    personaje_3   INTEGER,
    personaje_4   INTEGER,
    FOREIGN KEY (
        id_jugador
    )
    REFERENCES JUGADOR (id_jugador),
    FOREIGN KEY (
        personaje_1
    )
    REFERENCES JUGADOR_PERSONAJE (id_jugador_personaje),
    FOREIGN KEY (
        personaje_2
    )
    REFERENCES JUGADOR_PERSONAJE (id_jugador_personaje),
    FOREIGN KEY (
        personaje_3
    )
    REFERENCES JUGADOR_PERSONAJE (id_jugador_personaje),
    FOREIGN KEY (
        personaje_4
    )
    REFERENCES JUGADOR_PERSONAJE (id_jugador_personaje) 
);

CREATE TABLE JUGADOR_PERSONAJE (
    id_jugador_personaje     INTEGER PRIMARY KEY,
    id_jugador               INTEGER NOT NULL,
    id_personaje             INTEGER NOT NULL,
    nivel                    INTEGER NOT NULL
                                     DEFAULT 1,
    constelacion             INTEGER NOT NULL
                                     DEFAULT 0,
    nivel_talento_normal     INTEGER DEFAULT 1,
    nivel_talento_elemental  INTEGER DEFAULT 1,
    nivel_talento_definitiva INTEGER DEFAULT 1,
    fecha_obtencion          DATE,-- Referencias al equipamiento
    id_arma_equipada         INTEGER,
    id_flor_equipada         INTEGER,
    id_pluma_equipada        INTEGER,
    id_reloj_equipado        INTEGER,
    id_caliz_equipado        INTEGER,
    id_corona_equipada       INTEGER,
    FOREIGN KEY (
        id_jugador
    )
    REFERENCES JUGADOR (id_jugador),
    FOREIGN KEY (
        id_personaje
    )
    REFERENCES PERSONAJE (id_personaje),
    FOREIGN KEY (
        id_arma_equipada
    )
    REFERENCES JUGADOR_ARMA (id_jugador_arma),
    UNIQUE (
        id_jugador,
        id_personaje
    )
);

CREATE TABLE JUGADOR_ARMA (
    id_jugador_arma INTEGER PRIMARY KEY,
    id_jugador      INTEGER NOT NULL,
    id_arma         INTEGER NOT NULL,
    nivel           INTEGER NOT NULL
                            DEFAULT 1,
    refinamiento    INTEGER NOT NULL
                            DEFAULT 1,
    fecha_obtencion DATE,
    equipada        INTEGER DEFAULT 0,
    FOREIGN KEY (
        id_jugador
    )
    REFERENCES JUGADOR (id_jugador),
    FOREIGN KEY (
        id_arma
    )
    REFERENCES ARMA (id_arma) 
);

CREATE TABLE JUGADOR_ARTEFACTO (
    id_jugador_artefacto INTEGER      PRIMARY KEY,
    id_jugador           INTEGER      NOT NULL,
    id_artefacto         INTEGER      NOT NULL,
    nivel                INTEGER      NOT NULL
                                      DEFAULT 0,
    stat_principal       VARCHAR (30) NOT NULL,
    stat_secundario1     VARCHAR (30),
    valor_secundario1    REAL,
    stat_secundario2     VARCHAR (30),
    valor_secundario2    REAL,
    stat_secundario3     VARCHAR (30),
    valor_secundario3    REAL,
    stat_secundario4     VARCHAR (30),
    valor_secundario4    REAL,
    fecha_obtencion      DATE,
    equipado             INTEGER      DEFAULT 0,
    FOREIGN KEY (
        id_jugador
    )
    REFERENCES JUGADOR (id_jugador),
    FOREIGN KEY (
        id_artefacto
    )
    REFERENCES ARTEFACTO (id_artefacto) 
);

CREATE VIEW VISTA_PERSONAJES_EQUIPADOS AS
    SELECT jp.id_jugador_personaje,
           j.nombre_usuario AS jugador,
           p.nombre AS personaje,
           p.elemento,
           jp.nivel,
           jp.constelacion,
           a.nombre AS arma_equipada,
           ja.nivel AS nivel_arma,
           ja.refinamiento,
           (CASE WHEN jp.id_flor_equipada IS NOT NULL THEN 1 ELSE 0 END + CASE WHEN jp.id_pluma_equipada IS NOT NULL THEN 1 ELSE 0 END + CASE WHEN jp.id_reloj_equipado IS NOT NULL THEN 1 ELSE 0 END + CASE WHEN jp.id_caliz_equipado IS NOT NULL THEN 1 ELSE 0 END + CASE WHEN jp.id_corona_equipada IS NOT NULL THEN 1 ELSE 0 END) AS artefactos_equipados
      FROM JUGADOR_PERSONAJE jp
           JOIN
           PERSONAJE p ON jp.id_personaje = p.id_personaje
           JOIN
           JUGADOR j ON jp.id_jugador = j.id_jugador
           LEFT JOIN
           JUGADOR_ARMA ja ON jp.id_arma_equipada = ja.id_jugador_arma
           LEFT JOIN
           ARMA a ON ja.id_arma = a.id_arma;

CREATE TABLE HISTORIAL_MODIFICACIONES (
    id_historial       INTEGER      PRIMARY KEY,
    tabla              VARCHAR (30) NOT NULL,
    id_registro        INTEGER      NOT NULL,
    accion             VARCHAR (10) NOT NULL,
    fecha_modificacion DATETIME     DEFAULT CURRENT_TIMESTAMP,
    detalles           TEXT
);
