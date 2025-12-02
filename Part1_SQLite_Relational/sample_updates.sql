-- TravelerMain
UPDATE JUGADOR_PERSONAJE SET id_arma_equipada = 1 WHERE id_jugador_personaje = 1;  -- Diluc + Lobo del Norte (Mandoble)
UPDATE JUGADOR_PERSONAJE SET id_arma_equipada = 2 WHERE id_jugador_personaje = 2;  -- Ganyu + Arco de Amos (Arco) 
UPDATE JUGADOR_PERSONAJE SET id_arma_equipada = 3 WHERE id_jugador_personaje = 3;  -- Bennett + Espada del Tiempo (Espada)
UPDATE JUGADOR_PERSONAJE SET id_arma_equipada = 7 WHERE id_jugador_personaje = 4;  -- Xingqiu + Espada del Alba (Espada)

-- PaimonLover 
UPDATE JUGADOR_PERSONAJE SET id_arma_equipada = 8 WHERE id_jugador_personaje = 9;  -- Kazuha + Hoja de la Hierba (Espada)
UPDATE JUGADOR_PERSONAJE SET id_arma_equipada = 10 WHERE id_jugador_personaje = 11; -- Sucrose + Vino y Canciones (Catalizador)

-- RexLapis
UPDATE JUGADOR_PERSONAJE SET id_arma_equipada = 14 WHERE id_jugador_personaje = 16; -- Zhongli + Vortex Vanquisher (Lanza)
UPDATE JUGADOR_PERSONAJE SET id_arma_equipada = 15 WHERE id_jugador_personaje = 17; -- Nahida + Kagura no Veritatis (Catalizador)
UPDATE JUGADOR_PERSONAJE SET id_arma_equipada = 16 WHERE id_jugador_personaje = 18; -- Childe + Arco de Amos (Arco)
UPDATE JUGADOR_PERSONAJE SET id_arma_equipada = 17 WHERE id_jugador_personaje = 19; -- Albedo + Hoja de la Hierba (Espada)
UPDATE JUGADOR_PERSONAJE SET id_arma_equipada = 20 WHERE id_jugador_personaje = 20; -- Hu Tao + Lanza de Favonius (Lanza)
UPDATE JUGADOR_PERSONAJE SET id_arma_equipada = 19 WHERE id_jugador_personaje = 21; -- Ayaka + Espada del Tiempo (Espada)

-- WindGlider
UPDATE JUGADOR_PERSONAJE SET id_arma_equipada = 22 WHERE id_jugador_personaje = 25; -- Venti + Arco Compuesto (Arco)
UPDATE JUGADOR_PERSONAJE SET id_arma_equipada = 23 WHERE id_jugador_personaje = 26; -- Sucrose + Vino y Canciones (Catalizador)


-- TravelerMain: Diluc con set Bruja Carmesí completo
UPDATE JUGADOR_PERSONAJE SET 
    id_flor_equipada = 1, id_pluma_equipada = 2, id_reloj_equipado = 3, 
    id_caliz_equipado = 4, id_corona_equipada = 5 
WHERE id_jugador_personaje = 1;

-- TravelerMain: Ganyu con set Ventisca Perpetua completo  
UPDATE JUGADOR_PERSONAJE SET 
    id_flor_equipada = 6, id_pluma_equipada = 7, id_reloj_equipado = 8, 
    id_caliz_equipado = 9, id_corona_equipada = 10 
WHERE id_jugador_personaje = 2;

-- PaimonLover: Kazuha con set Viridiscente completo
UPDATE JUGADOR_PERSONAJE SET 
    id_flor_equipada = 11, id_pluma_equipada = 12, id_reloj_equipado = 13, 
    id_caliz_equipado = 14, id_corona_equipada = 15 
WHERE id_jugador_personaje = 9;

-- RexLapis: Zhongli con set Tenacidad completo
UPDATE JUGADOR_PERSONAJE SET 
    id_flor_equipada = 16, id_pluma_equipada = 17, id_reloj_equipado = 18, 
    id_caliz_equipado = 19, id_corona_equipada = 20 
WHERE id_jugador_personaje = 16;

-- RexLapis: Nahida con set Ecos completo
UPDATE JUGADOR_PERSONAJE SET 
    id_flor_equipada = 21, id_pluma_equipada = 22, id_reloj_equipado = 23, 
    id_caliz_equipado = 24, id_corona_equipada = 25 
WHERE id_jugador_personaje = 17;

-- CryoMage: Ganyu con set Ventisca Perpetua
UPDATE JUGADOR_PERSONAJE SET 
    id_flor_equipada = 26, id_pluma_equipada = 27, id_reloj_equipado = 28, 
    id_caliz_equipado = 29, id_corona_equipada = 30 
WHERE id_jugador_personaje = 30;

-- WindGlider: Vento con set parcial Viridiscente (4 piezas)
UPDATE JUGADOR_PERSONAJE SET 
    id_flor_equipada = 31, id_pluma_equipada = 32, id_reloj_equipado = 33, 
    id_caliz_equipado = 34 
WHERE id_jugador_personaje = 25;


-- Equipos de TravelerMain
INSERT INTO EQUIPO (id_jugador, nombre_equipo, personaje_1, personaje_2, personaje_3, personaje_4) VALUES
(1, 'Team Vaporize', 1, 3, 4, 6),        -- Diluc, Bennett, Xingqiu, Barbara
(1, 'Team Freeze', 2, 8, 5, 6),          -- Ganyu, Kaeya, Fischl, Barbara
(1, 'Team Overload', 5, 7, 3, 8);        -- Fischl, Xiangling, Bennett, Kaeya

-- Equipos de PaimonLover  
INSERT INTO EQUIPO (id_jugador, nombre_equipo, personaje_1, personaje_2, personaje_3, personaje_4) VALUES
(2, 'Team Anemo', 9, 10, 11, 12),        -- Kazuha, Venti, Sucrose, Diona
(2, 'Team Support', 13, 14, 15, 16);     -- Bennett, Noelle, Diona, Razor

-- Equipos de RexLapis
INSERT INTO EQUIPO (id_jugador, nombre_equipo, personaje_1, personaje_2, personaje_3, personaje_4) VALUES
(3, 'Team Geo', 16, 19, 22, 23),         -- Zhongli, Albedo, Xingqiu, Xiangling  
(3, 'Team Dendro', 17, 24, 18, 22),      -- Nahida, Bennett, Childe, Xingqiu
(3, 'Team Melt', 20, 21, 24, 23),        -- Hu Tao, Ayaka, Bennett, Xiangling
(3, 'Team Freeze Pro', 21, 22, 16, 17);  -- Ayaka, Xingqiu, Zhongli, Nahida

-- Equipos de WindGlider
INSERT INTO EQUIPO (id_jugador, nombre_equipo, personaje_1, personaje_2, personaje_3, personaje_4) VALUES
(4, 'Team Exploration', 25, 26, 27, 29), -- Venti, Sucrose, Barbara, Noelle
(4, 'Team Beginner', 28, 25, 27, 29);    -- Kaeya, Venti, Barbara, Noelle

-- Equipos de CryoMage
INSERT INTO EQUIPO (id_jugador, nombre_equipo, personaje_1, personaje_2, personaje_3, personaje_4) VALUES
(5, 'Team Cryo Main', 30, 31, 32, 34),   -- Ganyu, Ayaka, Diona, Bennett
(5, 'Team Freeze Comp', 30, 35, 33, 32), -- Ganyu, Xingqiu, Kaeya, Diona
(5, 'Team Melt Comp', 31, 34, 35, 33);   -- Ayaka, Bennett, Xingqiu, Kaeya
