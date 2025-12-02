(: 5. Multi-documento: Calidad de artefactos por jugador :)
(: Esta consulta analiza la calidad de los artefactos en el inventario de cada jugador :)
<calidad_artefactos_por_jugador>
{
  for $jugador in doc("../XML/inventario_artefactos.xml")/inventario_artefactos/jugador
  let $total_artefactos := count($jugador/artefactos/artefacto)
  let $artefactos_5_estrellas := count($jugador/artefactos/artefacto[rareza = 5])
  let $artefactos_nivel_20 := count($jugador/artefactos/artefacto[nivel = 20])
  let $artefactos_crit := count($jugador/artefactos/artefacto[
                          stats_secundarios/stat[@tipo = "CRIT Rate%"] or 
                          stats_secundarios/stat[@tipo = "CRIT DMG%"]])
  let $sets_completos := 
    for $set in distinct-values($jugador/artefactos/artefacto/set)
    let $count := count($jugador/artefactos/artefacto[set = $set])
    where $count >= 4
    return $set
  order by $artefactos_5_estrellas descending
  return
    <jugador nombre="{$jugador/@nombre}">
      <total_artefactos>{$total_artefactos}</total_artefactos>
      <artefactos_5_estrellas>{$artefactos_5_estrellas}</artefactos_5_estrellas>
      <artefactos_nivel_20>{$artefactos_nivel_20}</artefactos_nivel_20>
      <porcentaje_nivel_maximo>{format-number(($artefactos_nivel_20 div $total_artefactos) * 100, "0.00")}%</porcentaje_nivel_maximo>
      <artefactos_con_crit>{$artefactos_crit}</artefactos_con_crit>
      <sets_completos>
      {
        for $set in $sets_completos
        return <set>{$set}</set>
      }
      </sets_completos>
    </jugador>
}
</calidad_artefactos_por_jugador>