(: 2. Ordenación: Listar personajes por nivel, de mayor a menor :)
(: Esta consulta permite ver qué personajes están más desarrollados por cada jugador :)
<personajes_por_nivel>
{
  for $jugador in doc("../XML/inventario_personajes.xml")/inventario_personajes/jugador
  return
    <jugador nombre="{$jugador/@nombre}">
    {
      for $personaje in $jugador/personajes/personaje
      order by xs:integer($personaje/nivel) descending
      return
        <personaje>
          <nombre>{data($personaje/nombre)}</nombre>
          <nivel>{data($personaje/nivel)}</nivel>
          <elemento>{data($personaje/elemento)}</elemento>
          <constelaciones>{data($personaje/constelaciones)}</constelaciones>
        </personaje>
    }
    </jugador>
}
</personajes_por_nivel>