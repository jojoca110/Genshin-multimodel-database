(: 1. Filtrado: Obtener todos los personajes de elemento Pyro con rareza 5 :)
(: Esta consulta es útil para encontrar personajes DPS de fuego de alta rareza :)
<resultados>
{
  for $personaje in doc("../XML/personajes.xml")/personajes/personaje
  where $personaje/elemento = "Pyro" and $personaje/rareza = 5
  return
    <personaje_pyro_5_estrellas>
      <nombre>{data($personaje/nombre)}</nombre>
      <region>{data($personaje/region)}</region>
      <arma>{data($personaje/tipo_arma)}</arma>
    </personaje_pyro_5_estrellas>
}
</resultados>
