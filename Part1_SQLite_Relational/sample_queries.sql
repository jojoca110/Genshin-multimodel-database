-- ===============================================================
-- I. CONSULTAS SIMPLES (UNA SOLA TABLA CON DISTINTOS FILTROS)
-- ===============================================================
-- Consulta simple 1: Muestra todos los personajes de 5 estrellas disponibles
SELECT nombre, elemento, tipo_arma 
FROM PERSONAJE 
WHERE rareza = 5 
ORDER BY nombre;

-- Consulta simple 2: Muestra las armas disponibles para equipar
SELECT nombre, tipo_arma, rareza, nivel
FROM JUGADOR_ARMA ja
JOIN ARMA a ON ja.id_arma = a.id_arma
WHERE equipada = 0
ORDER BY rareza DESC;

-- ===============================================================
-- II. CONSULTAS COMPUESTAS (JOIN, LEFT JOIN, ETC.)
-- ===============================================================
-- Consulta Compuesta 1: Muestra personajes y que armas tienen equipada
SELECT 
    j.nombre_usuario AS jugador,
    p.nombre AS personaje,
    p.elemento,
    a.nombre AS arma_equipada
FROM JUGADOR j
JOIN JUGADOR_PERSONAJE jp ON j.id_jugador = jp.id_jugador
JOIN PERSONAJE p ON jp.id_personaje = p.id_personaje
LEFT JOIN JUGADOR_ARMA ja ON jp.id_arma_equipada = ja.id_jugador_arma
LEFT JOIN ARMA a ON ja.id_arma = a.id_arma
ORDER BY j.nombre_usuario;

-- Consulta Compuesta 2: Muestra artefactos equipados con sus sets
SELECT 
    j.nombre_usuario AS jugador,
    p.nombre AS personaje,
    a.nombre AS artefacto,
    sa.nombre AS conjunto
FROM JUGADOR j
JOIN JUGADOR_PERSONAJE jp ON j.id_jugador = jp.id_jugador
JOIN PERSONAJE p ON jp.id_personaje = p.id_personaje
JOIN JUGADOR_ARTEFACTO jar ON jar.id_jugador_artefacto IN (
    jp.id_flor_equipada, jp.id_pluma_equipada, jp.id_reloj_equipado, 
    jp.id_caliz_equipado, jp.id_corona_equipada
)
JOIN ARTEFACTO a ON jar.id_artefacto = a.id_artefacto
JOIN SET_ARTEFACTO sa ON a.id_set = sa.id_set
WHERE jar.id_jugador_artefacto IS NOT NULL;

-- ===============================================================
-- III. CONSULTAS AGRUPADAS (GROUP BY)
-- ===============================================================
-- Consulta Agrupada 1: Analiza la diversidad elemental de cada jugador
SELECT 
    j.nombre_usuario AS jugador,
    p.elemento,
    COUNT(*) AS cantidad_personajes,
    ROUND(AVG(jp.nivel), 1) AS nivel_promedio,
    MAX(jp.nivel) AS nivel_maximo,
    SUM(CASE WHEN jp.constelacion > 0 THEN 1 ELSE 0 END) AS con_constelaciones
FROM JUGADOR j
JOIN JUGADOR_PERSONAJE jp ON j.id_jugador = jp.id_jugador
JOIN PERSONAJE p ON jp.id_personaje = p.id_personaje
GROUP BY j.id_jugador, p.elemento
ORDER BY jugador, cantidad_personajes DESC;

-- Consulta Agrupada 2: Analiza la calidad del inventario de armas
SELECT 
    j.nombre_usuario AS jugador,
    a.rareza,
    COUNT(*) AS cantidad_total,
    ROUND(AVG(ja.nivel), 1) AS nivel_promedio,
    ROUND(AVG(ja.refinamiento), 1) AS refinamiento_promedio,
    SUM(CASE WHEN ja.equipada = 1 THEN 1 ELSE 0 END) AS equipadas,
    SUM(CASE WHEN ja.nivel >= 80 THEN 1 ELSE 0 END) AS nivel_alto
FROM JUGADOR j
JOIN JUGADOR_ARMA ja ON j.id_jugador = ja.id_jugador
JOIN ARMA a ON ja.id_arma = a.id_arma
GROUP BY j.id_jugador, a.rareza
ORDER BY jugador, a.rareza DESC;

-- ===============================================================
-- IV. CONSULTAS DE VENTANA (WINDOW-FUNC OVER)
-- ===============================================================
-- Consulta Vaentana 1: Clasifica armas por nivel dentro de cada jugador
SELECT 
    j.nombre_usuario AS jugador,
    a.nombre AS arma,
    ja.nivel,
    ja.refinamiento,
    RANK() OVER (PARTITION BY j.id_jugador ORDER BY ja.nivel DESC) AS ranking
FROM JUGADOR j
JOIN JUGADOR_ARMA ja ON j.id_jugador = ja.id_jugador
JOIN ARMA a ON ja.id_arma = a.id_arma
ORDER BY jugador, ranking;

-- ===============================================================
-- V. CONSULTAS CON COMMON TABLE EXPRESSIONS (WITH)
-- ===============================================================
-- Consulta CTE 1: Identifica personajes con equipamiento completo
WITH PersonajesCompletos AS (
    SELECT 
        jp.id_jugador_personaje,
        j.nombre_usuario AS jugador,
        p.nombre AS personaje,
        CASE 
            WHEN jp.id_arma_equipada IS NOT NULL AND
                 jp.id_flor_equipada IS NOT NULL AND
                 jp.id_pluma_equipada IS NOT NULL AND
                 jp.id_reloj_equipado IS NOT NULL AND
                 jp.id_caliz_equipado IS NOT NULL AND
                 jp.id_corona_equipada IS NOT NULL 
            THEN 'Completo'
            ELSE 'Incompleto'
        END AS estado
    FROM JUGADOR_PERSONAJE jp
    JOIN JUGADOR j ON jp.id_jugador = j.id_jugador
    JOIN PERSONAJE p ON jp.id_personaje = p.id_personaje
)
SELECT 
    jugador,
    COUNT(*) AS total_personajes,
    SUM(CASE WHEN estado = 'Completo' THEN 1 ELSE 0 END) AS completos
FROM PersonajesCompletos
GROUP BY jugador
ORDER BY completos DESC;
