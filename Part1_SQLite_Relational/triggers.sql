--Trigger para equipar armas
CREATE TRIGGER trg_equipar_arma 
AFTER UPDATE OF id_arma_equipada ON JUGADOR_PERSONAJE 
FOR EACH ROW 
WHEN NEW.id_arma_equipada IS NOT NULL AND 
(OLD.id_arma_equipada IS NULL OR OLD.id_arma_equipada != NEW.id_arma_equipada) 
BEGIN 
--Marcar arma nueva como equipada 
UPDATE JUGADOR_ARMA 
SET equipada = 1 
WHERE id_jugador_arma = NEW.id_arma_equipada;
 -- Marcar arma anterior como no equipada (si existía) 
UPDATE JUGADOR_ARMA SET equipada = 0 
WHERE id_jugador_arma = OLD.id_arma_equipada; 
-- Registrar en historial 
INSERT INTO HISTORIAL_MODIFICACIONES (tabla, id_registro, accion, detalles)
 VALUES ( 
'JUGADOR_PERSONAJE', 
NEW.id_jugador_personaje, 
'EQUIP_ARMA', 
'Personaje equipó arma' 
); 
END;

--Trigger para verificaer tipo de arma
CREATE TRIGGER trg_verificar_tipo_arma
BEFORE UPDATE OF id_arma_equipada ON JUGADOR_PERSONAJE
FOR EACH ROW
WHEN NEW.id_arma_equipada IS NOT NULL
BEGIN
    SELECT RAISE(ABORT, 'Error: El tipo de arma no es compatible con el personaje')
    FROM JUGADOR_ARMA ja
    JOIN ARMA a ON ja.id_arma = a.id_arma
    JOIN PERSONAJE p ON NEW.id_personaje = p.id_personaje
    WHERE ja.id_jugador_arma = NEW.id_arma_equipada
      AND a.tipo_arma != p.tipo_arma;
END;


-- Trigger para desequipar armas
CREATE TRIGGER trg_desequipar_arma
AFTER UPDATE OF id_arma_equipada ON JUGADOR_PERSONAJE
FOR EACH ROW
WHEN NEW.id_arma_equipada IS NULL AND OLD.id_arma_equipada IS NOT NULL
BEGIN
    -- Marcar arma como no equipada
    UPDATE JUGADOR_ARMA 
    SET equipada = 0 
    WHERE id_jugador_arma = OLD.id_arma_equipada;
    
    -- Registrar en historial
    INSERT INTO HISTORIAL_MODIFICACIONES (tabla, id_registro, accion, detalles)
    VALUES (
        'JUGADOR_PERSONAJE',
        NEW.id_jugador_personaje,
        'UNEQUIP_ARMA',
        'Personaje: ' || (SELECT nombre FROM PERSONAJE WHERE id_personaje = NEW.id_personaje) ||
        ' desequipó arma'
    );
END;
