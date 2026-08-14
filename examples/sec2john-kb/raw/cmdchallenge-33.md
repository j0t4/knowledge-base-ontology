---
type: raw-transcript
title: "CmdChallenge 33"
youtube_id: EzhcZRfPPdY
url: https://www.youtube.com/watch?v=EzhcZRfPPdY
slug: cmdchallenge-33
published: "2024-11-26"
duration: "2:15"
fetched_at: 2026-08-08
immutable: true
---

## Transcript

**[0:00:00]** resolvemos command challenge 33 nivel oso ojo porque se viene ejercicio complejo el archivo Random numbers.txt contiene una lista de 100 números enteros aleatorios imprime el número de números únicos primos contenidos en el fichero primero en bas tenemos la función factor que haciéndola sobre un número nos va a indicar los factores que

**[0:00:22]** componen ese número es decir 2 3 4 es el equivalente a multiplicar 2 * 3 * 3 * 13 un número primo por ejemplo El Siete nos va a dar un factor de sí mismo vale aquí ya tenemos un discriminante primera forma vamos a hacer un cad de Random

**[0:00:38]** numbers para ver qué hay ahí vemos que hay números grandes de entre dos 3 cu y cinco cifras y tenemos que detectar aquí los primos a esto con una tubería vamos a hacerle la función factor vale vemos que nos está sacando los factores de acuerdo Bueno pues tenemos que detectar

**[0:00:55]** aquellos en los que no haya múltiples factores solamente en sí mismo no Para eso es un número primo este de aquí es un número primo porque está él y solo él no hay más factores podemos utilizar el espacio como discriminante todas aquellas líneas en las que solo haya un

**[0:01:09]** espacio son números primos con awk tenemos que hacer uso de una variable especial de awk que es NF number of fields por defecto NF utiliza el espacio para identificar Campos en una línea en este caso sería un campo y segundo campo En este otro sería primer campo segundo campo tercer campo cuarto

**[0:01:31]** campo Vale entonces podemos utilizar NF siendo igual a dos entonces lo que hacemos Es imprimir print dó 1 voy a darle un intro Perfecto aquí ya veis que estamos filtrando bastante tenemos nuestros números primos podemos hacerle directamente un short menos u que lo que me va a hacer es eliminar duplicados y

**[0:01:52]** finalmente como nos dicen que imprimamos el número de primos únicos es decir en este caso serán 12 simplemente contamos las líneas de esa salida c men L y ahí lo tenemos Ahora somos un oso panda así no y con el bambú Oye hay que ver cómo vamos mejorando eh sois unos cracks lo

**[0:02:10]** estáis haciendo Guay seguir aquí y nos vemos en el siguiente un abrazo

