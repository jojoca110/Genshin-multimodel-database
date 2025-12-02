INSERT INTO JUGADOR (nombre_usuario, nivel, mundo_nivel, fecha_registro, ultima_conexion) VALUES
('TravelerMain', 55, 8, '2020-09-28', '2025-06-24 20:30:00'),
('PaimonLover', 45, 6, '2020-10-15', '2025-06-24 19:45:00'),
('RexLapis', 60, 8, '2020-11-20', '2025-06-24 21:15:00'),
('WindGlider', 35, 5, '2021-03-12', '2025-06-23 18:20:00'),
('CryoMage', 42, 6, '2021-01-05', '2025-06-24 16:30:00');

INSERT INTO SET_ARTEFACTO (nombre, bonus_2piezas, bonus_4piezas) VALUES
('Bruja Carmesí', 'Daño Pyro +15%', 'Reacciones Pyro +40% de daño, +15% daño Pyro por 10s'),
('Ventisca Perpetua', 'Daño Cryo +15%', 'Prob. Crítica vs enemigos congelados +20%, +20% Prob. Crítica vs enemigos afectados por Cryo'),
('Viridiscente Venerer', 'Daño Anemo +15%', 'Aumenta daño de Torbellino +60%, -40% RES elemental del enemigo'),
('Tenacidad de la Millelith', 'Vida +20%', 'Habilidad elemental +20% ATQ y +30% Potencia de escudo para el equipo'),
('Ecos de una Ofrenda', 'ATQ +18%', 'ATQ Normal +70% durante 10s tras usar Habilidad Elemental'),
('Recuerdos de Shimenawa', 'ATQ +18%', 'ATQ Normal/Cargado/Descendente +50% por 10s al usar Definitiva'),
('Nobleza Exiliada', 'Daño de Definitiva +20%', 'ATQ de todo el equipo +20% por 12s tras usar Definitiva'),
('Gladiador Final', 'ATQ +18%', 'ATQ Normal +35% si usa Espada, Mandoble o Lanza'),
('Corazón de la Profundidad', 'Daño Hydro +15%', 'ATQ Normal y Cargado +30% por 15s tras usar Habilidad Elemental'),
('Retracción de Bolide', 'Potencia de escudo +35%', 'ATQ Normal y Cargado +40% mientras esté protegido por escudo');

INSERT INTO PERSONAJE (nombre, elemento, rareza, tipo_arma) VALUES
-- Personajes 5 estrellas
('Diluc', 'Pyro', 5, 'Mandoble'),
('Ganyu', 'Cryo', 5, 'Arco'),
('Kazuha', 'Anemo', 5, 'Espada'),
('Zhongli', 'Geo', 5, 'Lanza'),
('Nahida', 'Dendro', 5, 'Catalizador'),
('Childe', 'Hydro', 5, 'Arco'),
('Venti', 'Anemo', 5, 'Arco'),
('Albedo', 'Geo', 5, 'Espada'),
('Hu Tao', 'Pyro', 5, 'Lanza'),
('Ayaka', 'Cryo', 5, 'Espada'),
-- Personajes 4 estrellas
('Bennett', 'Pyro', 4, 'Espada'),
('Xingqiu', 'Hydro', 4, 'Espada'),
('Fischl', 'Electro', 4, 'Arco'),
('Sucrose', 'Anemo', 4, 'Catalizador'),
('Diona', 'Cryo', 4, 'Arco'),
('Xiangling', 'Pyro', 4, 'Lanza'),
('Barbara', 'Hydro', 4, 'Catalizador'),
('Noelle', 'Geo', 4, 'Mandoble'),
('Razor', 'Electro', 4, 'Mandoble'),
('Kaeya', 'Cryo', 4, 'Espada');

INSERT INTO ARMA (nombre, tipo_arma, rareza, ataque_base, stat_secundario, habilidad_pasiva) VALUES
-- Armas 5 estrellas
('Lobo del Norte', 'Mandoble', 5, 608, 'ATQ 49.6%', 'ATQ +20%, ATQ +40% vs enemigos con <30% Vida'),
('Arco de Amos', 'Arco', 5, 608, 'ATQ 49.6%', 'ATQ Normal y Cargado +12%, +8% cada 0.1s en vuelo'),
('Hoja de la Hierba', 'Espada', 5, 542, 'Maestría Elemental 165', 'Maestría Elemental +60, Reacciones +10% daño'),
('Vortex Vanquisher', 'Lanza', 5, 608, 'ATQ 49.6%', 'ATQ +20%, +4% adicional por escudo'),
('Kagura no Veritatis', 'Catalizador', 5, 608, 'Daño Crítico 66.2%', 'Daño Habilidad Elemental +12%'),
-- Armas 4 estrellas
('Orgullo Celestial', 'Mandoble', 4, 510, 'Recarga de Energía 55.1%', 'Daño Definitiva +12%'),
('Arco Compuesto', 'Arco', 4, 454, 'ATQ Físico 69.0%', 'ATQ Normal y Cargado +16%'),
('Espada del Tiempo', 'Espada', 4, 510, 'Recarga de Energía 45.9%', 'ATQ +24% por 12s tras Definitiva'),
('Lanza de Favonius', 'Lanza', 4, 565, 'Recarga de Energía 30.6%', 'Prob. de generar partículas elementales'),
('Vino y Canciones', 'Catalizador', 4, 565, 'Recarga de Energía 30.6%', 'ATQ +20% por cada Anemo/Geo en equipo'),
-- Armas 3 estrellas
('Debate Club', 'Mandoble', 3, 401, 'ATQ 35.2%', 'ATQ +60% por 15s tras usar Habilidad Elemental'),
('Arco del Mensajero', 'Arco', 3, 448, 'Daño Crítico 46.9%', 'Daño Cargado +0.1% por cada 10 puntos ATQ'),
('Espada del Alba', 'Espada', 3, 401, 'Daño Crítico 46.9%', 'Vida +28%'),
('Lanza del Dragón Negro', 'Lanza', 3, 354, 'Vida 42.9%', 'ATQ y DEF +6% por 15s'),
('Gema Esmeralda', 'Catalizador', 3, 448, 'Maestría Elemental 94', 'ATQ +20% por 12s tras cambiar');

INSERT INTO ARTEFACTO (nombre, tipo_artefacto, id_set, rareza) VALUES
-- Flores (stat principal siempre Vida)
('Flor de la Nostalgia', 'Flor', 1, 5),     -- Bruja Carmesí
('Flor de Nieve Eterna', 'Flor', 2, 5),    -- Ventisca Perpetua
('Flor del Viento Eterno', 'Flor', 3, 5),  -- Viridiscente Venerer
('Flor de Jade', 'Flor', 4, 5),            -- Tenacidad Millelith
('Flor del Eco Distante', 'Flor', 5, 5),   -- Ecos de una Ofrenda
-- Plumas (stat principal siempre ATQ)
('Pluma Ardiente', 'Pluma', 1, 5),         -- Bruja Carmesí
('Pluma de Hielo Cortante', 'Pluma', 2, 5), -- Ventisca Perpetua
('Pluma de Águila Celestial', 'Pluma', 3, 5), -- Viridiscente Venerer
('Pluma de Lanza Dorada', 'Pluma', 4, 5),  -- Tenacidad Millelith
('Pluma del Susurro', 'Pluma', 5, 5),      -- Ecos de una Ofrenda
-- Relojes de Arena (stat principal variable)
('Reloj de Fuego Eterno', 'Reloj', 1, 5),   -- Bruja Carmesí
('Reloj de Glaciar', 'Reloj', 2, 5),        -- Ventisca Perpetua
('Reloj del Viento', 'Reloj', 3, 5),        -- Viridiscente Venerer
('Reloj de Bronce', 'Reloj', 4, 5),         -- Tenacidad Millelith
('Reloj de Memorias', 'Reloj', 5, 5),       -- Ecos de una Ofrenda
-- Cálices (stat principal variable)
('Cáliz de Llamas', 'Caliz', 1, 5),         -- Bruja Carmesí
('Cáliz de Hielo Puro', 'Caliz', 2, 5),     -- Ventisca Perpetua
('Cáliz de Vendaval', 'Caliz', 3, 5),       -- Viridiscente Venerer
('Cáliz Dorado', 'Caliz', 4, 5),            -- Tenacidad Millelith
('Cáliz Resonante', 'Caliz', 5, 5),         -- Ecos de una Ofrenda
-- Coronas (stat principal variable)
('Corona de Brasas', 'Corona', 1, 5),       -- Bruja Carmesí
('Corona de Escarcha', 'Corona', 2, 5),     -- Ventisca Perpetua
('Corona del Cielo', 'Corona', 3, 5),       -- Viridiscente Venerer
('Corona Imperial', 'Corona', 4, 5),        -- Tenacidad Millelith
('Corona del Eco', 'Corona', 5, 5);         -- Ecos de una Ofrenda

INSERT INTO JUGADOR_PERSONAJE (id_jugador, id_personaje, nivel, constelacion, nivel_talento_normal, nivel_talento_elemental, nivel_talento_definitiva, fecha_obtencion) VALUES
(1, 1, 90, 1, 10, 13, 13, '2020-10-15'),  -- Diluc C1
(1, 2, 90, 1, 10, 12, 12, '2021-01-20'),  -- Ganyu C1
(1, 11, 80, 5, 9, 12, 12, '2020-09-28'),  -- Bennett C5
(1, 12, 80, 6, 8, 11, 11, '2020-09-28'),  -- Xingqiu C6
(1, 13, 70, 2, 8, 9, 9, '2020-11-10'),    -- Fischl C2
(1, 17, 70, 3, 6, 8, 8, '2020-09-28'),    -- Barbara C3
(1, 16, 60, 4, 6, 8, 8, '2021-02-14'),    -- Xiangling C4
(1, 20, 50, 1, 6, 6, 6, '2021-03-17');    -- Kaeya C1

-- PaimonLover (Jugador intermedio)
INSERT INTO JUGADOR_PERSONAJE (id_jugador, id_personaje, nivel, constelacion, nivel_talento_normal, nivel_talento_elemental, nivel_talento_definitiva, fecha_obtencion) VALUES
(2, 3, 80, 0, 8, 10, 10, '2021-08-31'),   -- Kazuha C0
(2, 7, 70, 0, 6, 8, 8, '2021-07-21'),     -- Venti C0
(2, 14, 70, 2, 6, 8, 8, '2020-10-15'),    -- Sucrose C2
(2, 15, 60, 1, 6, 6, 6, '2020-11-19'),    -- Diona C1
(2, 11, 60, 2, 6, 8, 8, '2020-12-23'),    -- Bennett C2
(2, 18, 50, 1, 4, 6, 6, '2020-10-15'),    -- Noelle C1
(2, 19, 40, 0, 4, 4, 4, '2021-01-13');    -- Razor C0

-- RexLapis (Jugador experto con muchos 5*)
INSERT INTO JUGADOR_PERSONAJE (id_jugador, id_personaje, nivel, constelacion, nivel_talento_normal, nivel_talento_elemental, nivel_talento_definitiva, fecha_obtencion) VALUES
(3, 4, 90, 1, 9, 13, 13, '2020-12-01'),   -- Zhongli C1
(3, 5, 85, 0, 8, 12, 12, '2021-08-28'),   -- Nahida C0
(3, 6, 85, 1, 8, 11, 11, '2020-11-11'),   -- Childe C1
(3, 8, 80, 0, 6, 10, 10, '2021-03-17'),   -- Albedo C0
(3, 9, 90, 0, 10, 13, 13, '2021-03-02'),  -- Hu Tao C0
(3, 10, 80, 2, 8, 10, 10, '2021-09-01'),  -- Ayaka C2
(3, 12, 70, 4, 6, 9, 9, '2020-11-20'),    -- Xingqiu C4
(3, 16, 70, 6, 6, 9, 9, '2020-11-20'),    -- Xiangling C6
(3, 11, 60, 3, 6, 8, 8, '2021-01-12');    -- Bennett C3

-- WindGlider (Jugador casual)
INSERT INTO JUGADOR_PERSONAJE (id_jugador, id_personaje, nivel, constelacion, nivel_talento_normal, nivel_talento_elemental, nivel_talento_definitiva, fecha_obtencion) VALUES
(4, 7, 60, 0, 6, 6, 6, '2021-07-21'),     -- Venti C0
(4, 14, 50, 1, 4, 6, 6, '2021-03-12'),    -- Sucrose C1
(4, 17, 50, 2, 4, 6, 6, '2021-03-12'),    -- Barbara C2
(4, 20, 40, 0, 4, 4, 4, '2021-04-08'),    -- Kaeya C0
(4, 18, 40, 0, 4, 4, 4, '2021-03-12');    -- Noelle C0

-- CryoMage (Especialista en Cryo)
INSERT INTO JUGADOR_PERSONAJE (id_jugador, id_personaje, nivel, constelacion, nivel_talento_normal, nivel_talento_elemental, nivel_talento_definitiva, fecha_obtencion) VALUES
(5, 2, 85, 0, 8, 11, 11, '2021-01-05'),   -- Ganyu C0
(5, 10, 80, 1, 8, 10, 10, '2021-09-01'),  -- Ayaka C1
(5, 15, 70, 3, 6, 8, 8, '2021-01-05'),    -- Diona C3
(5, 20, 60, 2, 6, 6, 6, '2021-01-05'),    -- Kaeya C2
(5, 11, 60, 1, 6, 6, 6, '2021-02-14'),    -- Bennett C1
(5, 12, 50, 2, 4, 6, 6, '2021-03-17');    -- Xingqiu C2

-- TravelerMain (Arsenal variado)
INSERT INTO JUGADOR_ARMA (id_jugador, id_arma, nivel, refinamiento, fecha_obtencion, equipada) VALUES
(1, 1, 90, 1, '2020-11-15', 1),   -- Lobo del Norte (equipada)
(1, 2, 90, 2, '2021-01-20', 1),   -- Arco de Amos (equipada)
(1, 8, 90, 1, '2020-12-03', 1),   -- Espada del Tiempo (equipada)
(1, 6, 80, 3, '2020-10-01', 1),   -- Orgullo Celestial (equipada)
(1, 7, 80, 2, '2020-11-03', 0),   -- Arco Compuesto
(1, 11, 70, 5, '2020-09-28', 0),  -- Debate Club
(1, 13, 60, 3, '2020-09-28', 0);  -- Espada del Alba

-- PaimonLover (Arsenal 4*)
INSERT INTO JUGADOR_ARMA (id_jugador, id_arma, nivel, refinamiento, fecha_obtencion, equipada) VALUES
(2, 3, 90, 1, '2021-08-31', 1),   -- Hoja de la Hierba (equipada)
(2, 6, 80, 4, '2020-10-15', 1),   -- Orgullo Celestial (equipada)
(2, 10, 70, 2, '2021-07-21', 1),  -- Vino y Canciones (equipada)
(2, 7, 70, 1, '2020-12-01', 0),   -- Arco Compuesto
(2, 12, 60, 4, '2020-10-15', 0),  -- Arco del Mensajero
(2, 14, 50, 3, '2020-10-15', 0);  -- Lanza del Dragón Negro

-- RexLapis (Arsenal premium)
INSERT INTO JUGADOR_ARMA (id_jugador, id_arma, nivel, refinamiento, fecha_obtencion, equipada) VALUES
(3, 4, 90, 1, '2020-12-01', 1),   -- Vortex Vanquisher (equipada)
(3, 5, 90, 1, '2021-08-28', 1),   -- Kagura no Veritatis (equipada)
(3, 2, 85, 1, '2020-11-11', 1),   -- Arco de Amos (equipada)
(3, 3, 85, 1, '2021-03-17', 1),   -- Hoja de la Hierba (equipada)
(3, 1, 90, 2, '2021-03-02', 1),   -- Lobo del Norte (equipada)
(3, 8, 80, 3, '2020-11-20', 1),   -- Espada del Tiempo (equipada)
(3, 9, 70, 2, '2020-11-20', 0),   -- Lanza de Favonius
(3, 6, 80, 5, '2021-01-12', 0);   -- Orgullo Celestial

-- WindGlider (Arsenal básico)
INSERT INTO JUGADOR_ARMA (id_jugador, id_arma, nivel, refinamiento, fecha_obtencion, equipada) VALUES
(4, 7, 60, 1, '2021-07-21', 1),   -- Arco Compuesto (equipada)
(4, 10, 50, 2, '2021-03-12', 1),  -- Vino y Canciones (equipada)
(4, 11, 40, 3, '2021-03-12', 0),  -- Debate Club
(4, 15, 40, 2, '2021-03-12', 0);  -- Gema Esmeralda

-- CryoMage (Arsenal especializado)
INSERT INTO JUGADOR_ARMA (id_jugador, id_arma, nivel, refinamiento, fecha_obtencion, equipada) VALUES
(5, 2, 85, 1, '2021-01-05', 1),   -- Arco de Amos (equipada)
(5, 8, 80, 2, '2021-09-01', 1),   -- Espada del Tiempo (equipada)
(5, 7, 70, 3, '2021-01-05', 1),   -- Arco Compuesto (equipada)
(5, 13, 60, 4, '2021-01-05', 0),  -- Espada del Alba
(5, 12, 50, 2, '2021-02-14', 0);  -- Arco del Mensajero

-- TravelerMain (Sets completos optimizados)
INSERT INTO JUGADOR_ARTEFACTO (id_jugador, id_artefacto, nivel, stat_principal, stat_secundario1, valor_secundario1, stat_secundario2, valor_secundario2, stat_secundario3, valor_secundario3, stat_secundario4, valor_secundario4, fecha_obtencion, equipado) VALUES
-- Set Bruja Carmesí para Diluc
(1, 1, 20, 'Vida', 'ATQ%', 14.0, 'Daño Crítico', 21.0, 'Prob. Crítica', 9.3, 'Recarga Energía', 11.0, '2020-11-15', 1),
(1, 2, 20, 'ATQ', 'ATQ%', 16.3, 'Daño Crítico', 25.6, 'Vida%', 11.7, 'DEF', 19.0, '2020-11-16', 1),
(1, 3, 20, 'ATQ%', 'Prob. Crítica', 10.9, 'Daño Crítico', 19.4, 'Recarga Energía', 16.2, 'Maestría Elemental', 21.0, '2020-11-17', 1),
(1, 4, 20, 'Daño Pyro', 'ATQ%', 15.7, 'Prob. Crítica', 7.8, 'Daño Crítico', 20.2, 'Vida', 299.0, '2020-11-18', 1),
(1, 5, 20, 'Daño Crítico', 'ATQ%', 17.5, 'Prob. Crítica', 6.6, 'Recarga Energía', 13.0, 'ATQ', 18.0, '2020-11-19', 1),

-- Set Ventisca Perpetua para Ganyu
(1, 6, 20, 'Vida', 'ATQ%', 15.2, 'Prob. Crítica', 9.7, 'Daño Crítico', 26.4, 'Maestría Elemental', 19.0, '2021-01-21', 1),
(1, 7, 20, 'ATQ', 'Daño Crítico', 28.0, 'ATQ%', 14.0, 'Prob. Crítica', 6.2, 'Recarga Energía', 6.5, '2021-01-22', 1),
(1, 8, 20, 'ATQ%', 'Daño Crítico', 21.8, 'Prob. Crítica', 9.3, 'Recarga Energía', 11.0, 'DEF%', 7.3, '2021-01-23', 1),
(1, 9, 20, 'Daño Cryo', 'ATQ%', 16.3, 'Daño Crítico', 15.5, 'Prob. Crítica', 10.5, 'Vida%', 5.8, '2021-01-24', 1),
(1, 10, 20, 'Daño Crítico', 'ATQ%', 18.7, 'Prob. Crítica', 3.5, 'Recarga Energía', 19.4, 'ATQ', 35.0, '2021-01-25', 1);

-- PaimonLover (Sets mixtos)
INSERT INTO JUGADOR_ARTEFACTO (id_jugador, id_artefacto, nivel, stat_principal, stat_secundario1, valor_secundario1, stat_secundario2, valor_secundario2, stat_secundario3, valor_secundario3, equipado) VALUES
-- Set Viridiscente para Kazuha
(2, 11, 16, 'Vida', 'Maestría Elemental', 58.0, 'ATQ%', 10.5, 'Recarga Energía', 11.0, 1),
(2, 12, 16, 'ATQ', 'Maestría Elemental', 54.0, 'ATQ%', 9.3, 'Recarga Energía', 16.8, 1),
(2, 13, 16, 'Maestría Elemental', 'ATQ%', 11.1, 'Recarga Energía', 19.4, 'Vida%', 8.7, 1),
(2, 14, 16, 'Daño Anemo', 'Maestría Elemental', 42.0, 'ATQ%', 14.0, 'Prob. Crítica', 6.6, 1),
(2, 15, 16, 'Maestría Elemental', 'ATQ%', 15.2, 'Recarga Energía', 13.0, 'Vida', 209.0, 1),

-- Artefactos sueltos
(2, 16, 12, 'Vida', 'ATQ%', 12.8, 'DEF%', 13.1, 'Prob. Crítica', 5.4, 0),
(2, 17, 12, 'ATQ', 'Vida%', 11.7, 'DEF', 23.0, 'Recarga Energía', 10.4, 0);

-- RexLapis (Múltiples sets completos)
INSERT INTO JUGADOR_ARTEFACTO (id_jugador, id_artefacto, nivel, stat_principal, stat_secundario1, valor_secundario1, stat_secundario2, valor_secundario2, stat_secundario3, valor_secundario3, stat_secundario4, valor_secundario4, equipado) VALUES
-- Set Tenacidad para Zhongli
(3, 16, 20, 'Vida', 'Vida%', 14.0, 'ATQ%', 9.9, 'Recarga Energía', 16.2, 'DEF', 21.0, 1),
(3, 17, 20, 'ATQ', 'Vida%', 17.5, 'ATQ%', 11.1, 'Prob. Crítica', 6.2, 'DEF%', 10.9, 1),
(3, 18, 20, 'Vida%', 'ATQ%', 15.7, 'Prob. Crítica', 7.8, 'Recarga Energía', 11.0, 'DEF', 39.0, 1),
(3, 19, 20, 'Daño Geo', 'Vida%', 16.3, 'ATQ%', 10.5, 'Prob. Crítica', 9.3, 'Recarga Energía', 6.5, 1),
(3, 20, 20, 'Prob. Crítica', 'Vida%', 18.7, 'ATQ%', 14.0, 'Recarga Energía', 13.0, 'DEF', 16.0, 1),

-- Set Ecos de una Ofrenda para Nahida
(3, 21, 20, 'Vida', 'Maestría Elemental', 58.0, 'ATQ%', 11.7, 'Recarga Energía', 19.4, 'Prob. Crítica', 7.8, 1),
(3, 22, 20, 'ATQ', 'Maestría Elemental', 65.0, 'ATQ%', 15.2, 'Daño Crítico', 14.8, 'Vida%', 8.7, 1),
(3, 23, 20, 'Maestría Elemental', 'ATQ%', 16.3, 'Daño Crítico', 20.2, 'Recarga Energía', 11.0, 'Vida', 239.0, 1),
(3, 24, 20, 'Daño Dendro', 'Maestría Elemental', 47.0, 'ATQ%', 17.5, 'Prob. Crítica', 6.6, 'Recarga Energía', 16.2, 1),
(3, 25, 20, 'Maestría Elemental', 'ATQ%', 18.7, 'Daño Crítico', 25.6, 'Prob. Crítica', 3.5, 'Vida%', 5.8, 1),

-- Artefactos adicionales sin equipar
(3, 1, 18, 'Vida', 'ATQ%', 13.4, 'Prob. Crítica', 8.6, 'Recarga Energía', 12.4, 'DEF', 25.0, 0),
(3, 2, 18, 'ATQ', 'Daño Crítico', 22.5, 'ATQ%', 12.8, 'Vida%', 9.9, 'Maestría Elemental', 33.0, 0),
(3, 6, 16, 'Vida', 'ATQ%', 14.6, 'Daño Crítico', 18.7, 'Prob. Crítica', 7.4, 'DEF%', 11.7, 0);

-- WindGlider (Sets básicos)
INSERT INTO JUGADOR_ARTEFACTO (id_jugador, id_artefacto, nivel, stat_principal, stat_secundario1, valor_secundario1, stat_secundario2, valor_secundario2, equipado) VALUES
-- Set parcial Viridiscente para Venti
(4, 11, 12, 'Vida', 'ATQ%', 9.3, 'Maestría Elemental', 42.0, 1),
(4, 12, 12, 'ATQ', 'Maestría Elemental', 35.0, 'Recarga Energía', 13.0, 1),
(4, 13, 8, 'Recarga Energía', 'ATQ%', 8.7, 'Maestría Elemental', 21.0, 1),
(4, 14, 8, 'Daño Anemo', 'Maestría Elemental', 23.0, 'ATQ%', 10.5, 1),

-- Artefactos sueltos
(4, 17, 8, 'ATQ', 'Vida%', 8.7, 'DEF', 19.0, 0),
(4, 1, 4, 'Vida', 'ATQ%', 7.0, 'DEF%', 6.6, 0);

-- CryoMage (Especializado en Cryo)
INSERT INTO JUGADOR_ARTEFACTO (id_jugador, id_artefacto, nivel, stat_principal, stat_secundario1, valor_secundario1, stat_secundario2, valor_secundario2, stat_secundario3, valor_secundario3, stat_secundario4, valor_secundario4, equipado) VALUES
-- Set Ventisca Perpetua para Ganyu
(5, 6, 18, 'Vida', 'ATQ%', 14.6, 'Prob. Crítica', 8.9, 'Daño Crítico', 23.3, 'Recarga Energía', 10.4, 1),
(5, 7, 18, 'ATQ', 'Daño Crítico', 25.6, 'ATQ%', 13.4, 'Prob. Crítica', 7.4, 'Vida%', 8.7, 1),
(5, 8, 18, 'ATQ%', 'Daño Crítico', 19.4, 'Prob. Crítica', 10.1, 'Recarga Energía', 13.0, 'Maestría Elemental', 16.0, 1),
(5, 9, 18, 'Daño Cryo', 'ATQ%', 15.7, 'Daño Crítico', 18.7, 'Prob. Crítica', 9.7, 'Vida', 269.0, 1),
(5, 10, 18, 'Daño Crítico', 'ATQ%', 17.5, 'Prob. Crítica', 6.2, 'Recarga Energía', 16.2, 'ATQ', 33.0, 1),

-- Set parcial Ventisca para Ayaka  
(5, 11, 16, 'Vida', 'ATQ%', 12.8, 'Prob. Crítica', 7.8, 'Daño Crítico', 21.0, 'EM', 0, 1),
(5, 12, 16, 'ATQ', 'ATQ%', 14.0, 'Daño Crítico', 20.2, 'Prob. Crítica', 6.6, 'DEF', 0, 1),

-- Artefactos sueltos
(5, 16, 12, 'Vida', 'ATQ%', 11.1, 'Vida%', 10.5, 'DEF', 21.0, 'ER', 0, 0),
(5, 17, 12, 'ATQ', 'Prob. Crítica', 8.9, 'Recarga Energía', 11.0, 'DEF%', 7.3, 'HP', 0, 0);
