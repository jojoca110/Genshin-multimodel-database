(: 6. Análisis avanzado: Personajes con mejor equipamiento :)
(: Esta consulta cruza 3 documentos para encontrar los personajes mejor equipados :)
<personajes_con_mejor_equipamiento>
{
  for $jugador in doc("../XML/inventario_personajes.xml")/inventario_personajes/jugador
  let $personajes := $jugador/personajes/personaje
  return
    <jugador nombre="{$jugador/@nombre}">
    {
      for $personaje in $personajes
      let $arma := $personaje/arma_equipada
      let $artefactos := $personaje/artefactos_equipados
      let $crit_value := sum(
                          for $artefacto in $artefactos/*
                          for $stat in $artefacto/stats_secundarios/stat
                          where $stat/@tipo = "CRIT Rate%" or $stat/@tipo = "CRIT DMG%"
                          return xs:double($stat)
                        )
      let $puntuacion := xs:integer($personaje/nivel) * 10 + 
                        xs:integer($personaje/rareza) * 50 +
                        xs:integer($personaje/constelaciones) * 30 +
                        (if ($arma) then xs:integer($arma/nivel) * 5 else 0) +
                        (if ($artefactos) then count($artefactos/*) * 20 else 0) +
                        $crit_value * 2
      order by $puntuacion descending
      return
        <personaje>
          <nombre>{data($personaje/nombre)}</nombre>
          <elemento>{data($personaje/elemento)}</elemento>
          <nivel>{data($personaje/nivel)}</nivel>
          <constelaciones>{data($personaje/constelaciones)}</constelaciones>
          <arma>{if ($arma) then data($arma/nombre) else "Ninguna"}</arma>
          <nivel_arma>{if ($arma) then data($arma/nivel) else 0}</nivel_arma>
          <artefactos_equipados>{count($artefactos/*)}</artefactos_equipados>
          <crit_value>{format-number($crit_value, "0.00")}</crit_value>
          <puntuacion>{$puntuacion}</puntuacion>
        </personaje>
    }
    </jugador>
}
</personajes_con_mejor_equipamiento>