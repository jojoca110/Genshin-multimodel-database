(: 4. Multi-documento: Efectividad de elementos por dominio :)
(: Esta consulta cruzada es útil para identificar qué elementos son más efectivos en cada dominio :)
<efectividad_elementos_por_dominio>
{
  let $combates := doc("../XML/combates.xml")/combates/combate
  for $dominio_nombre in distinct-values($combates/dominio)
  let $combates_dominio := $combates[dominio = $dominio_nombre]
  return
    <dominio nombre="{$dominio_nombre}">
      {
        for $elemento in ("Pyro", "Hydro", "Electro", "Cryo", "Anemo", "Geo", "Dendro")
        let $combates_con_elemento := $combates_dominio[count(equipo/personaje[@elemento = $elemento]) > 0]
        let $total_combates_elemento := count($combates_con_elemento)
        let $victorias_elemento := count($combates_con_elemento[resultado = "Victoria"])
        let $tasa_victoria := if ($total_combates_elemento > 0) 
                             then ($victorias_elemento div $total_combates_elemento) * 100 
                             else 0
        order by $tasa_victoria descending
        return
          <elemento>
            <nombre>{$elemento}</nombre>
            <combates>{$total_combates_elemento}</combates>
            <victorias>{$victorias_elemento}</victorias>
            <tasa_victoria>{format-number($tasa_victoria, "0.00")}%</tasa_victoria>
          </elemento>
      }
    </dominio>
}
</efectividad_elementos_por_dominio>
