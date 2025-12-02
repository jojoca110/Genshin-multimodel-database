(: 3. Funciones de agregación: Análisis de victorias y derrotas por jugador :)
(: Esta consulta muestra estadísticas de combate para cada jugador, útil para análisis de rendimiento :)
<estadisticas_combate>
{
  let $combates := doc("../XML/combates.xml")/combates/combate
  for $jugador_nombre in distinct-values($combates/jugador)
  let $combates_jugador := $combates[jugador = $jugador_nombre]
  let $total_combates := count($combates_jugador)
  let $victorias := count($combates_jugador[resultado = "Victoria"])
  let $derrotas := $total_combates - $victorias
  let $porcentaje_victoria := if ($total_combates > 0) then ($victorias div $total_combates) * 100 else 0
  let $tiempo_promedio := avg($combates_jugador/tiempo)
  let $mora_ganada := sum($combates_jugador/recompensas/mora)
  let $artefactos_ganados := count($combates_jugador/recompensas/artefacto)
  order by $porcentaje_victoria descending
  return
    <jugador>
      <nombre>{$jugador_nombre}</nombre>
      <total_combates>{$total_combates}</total_combates>
      <victorias>{$victorias}</victorias>
      <derrotas>{$derrotas}</derrotas>
      <porcentaje_victoria>{format-number($porcentaje_victoria, "0.00")}%</porcentaje_victoria>
      <tiempo_promedio>{format-number($tiempo_promedio, "0.00")} segundos</tiempo_promedio>
      <mora_ganada>{$mora_ganada}</mora_ganada>
      <artefactos_ganados>{$artefactos_ganados}</artefactos_ganados>
    </jugador>
}
</estadisticas_combate>
