---
type: raw-transcript
title: "Hacker Rank Linux Shell #20"
youtube_id: eHxYQUIyVlM
url: https://www.youtube.com/watch?v=eHxYQUIyVlM
slug: hacker-rank-linux-shell-20
published: "2025-06-27"
duration: "3:16"
fetched_at: 2026-08-08
immutable: true
---

## Transcript

**[0:00:00]** El entero solitario. En la línea de comandos de Linux vamos a tener que recibir por entrada estándar un fichero con dos líneas. Primera línea indica el número de elementos que contendrá la segunda. En este caso tenemos cinco elementos en los cuales hay cinco enteros separados por un espacio.

**[0:00:15]** Nuestro objetivo es encontrar el entero que no tiene una pareja, el entero solitario. En este caso sería el dos. Resolvemos hacker rank Linux ejercicio 20. Vale, vamos a leer la entrada. Para eso hacemos un read - r. de la línea uno, aunque no lo vamos a utilizar para nada, es esta de aquí. Y

**[0:00:33]** luego read - R también de la línea dos, que es así, la vamos a trabajar. Y ahora tenemos que definir una estructura de array. Hay que obtener una ordenación de este array antes de trabajar con él. ¿Por qué? Porque todas las parejas van a venir consecutivas y después podremos

**[0:00:47]** iterar el array buscando parejas de dos en dos hasta que encontremos una que no cuadra y esa será nuestro entero solitario. ¿Vale? Entonces, voy a definir un array. Vamos a hacer una sustitución de comandos. Aquí utilizamos el poder de la sel y le vamos a indicar eco de la variable, siempre

**[0:01:05]** entre comillas dobles para que no haya ningún problema. Dólar L2, ¿vale?, que es nuestra línea dos. Esta de aquí, simplemente una impresión. Tubería con TR. Cualquier espacio lo sustituyo por un salto de línea contra barra n. Le voy a aplicar un short - n, un ordenamiento numérico. Y ahora ya podemos iterar. Yo

**[0:01:26]** voy a indicarle mediante un for de i = 0 punto y coma con un índice que vaya desde 0 hasta el final de nuestro array dólar abrir cierra llave el símbolo de almohadilla que indica longitud y luego el nombre del array que es array la vale un poco tedioso, pero así es la sintaxis

**[0:01:47]** y hay que cumplirla. Punto y coma. Y le hicimos que los incrementos sean más igual a dos porque vamos a procesar de dos en dos. Vamos a ir por parejas. buscando la que no cuadre. Le hacemos un do. Finalizamos aquí con un dan. Sí, la posición de la ray dólar i es distinta

**[0:02:05]** de la posición siguiente, es decir, dólar i + 1, expansión aritmética dólar 1 + 1. Entonces tenemos nuestro número y lo imprimimos por pantalla, que es lo que nos pide el ejercicio. Es decir, nuestro array ordenado ahora mismo sería el siguiente. Sería 0 0 1 2 2 4. Y no sé

**[0:02:28]** si no habrá que añadir otra condición, porque aquí justo nos sale al final. Vamos a intentar hacer un acceso aquí y no sé yo si nos va a dar un problema. Bueno, vamos a probarlo. Efectivamente da un problema. Podemos añadirle un break. Si hemos llegado hasta aquí es

**[0:02:43]** que estamos en esa situación y le devolvemos un eco a Ray. ¿Qué posición? Le tenemos que indicar la última. ¿Cómo le indicamos la última? Detalle. Eh, no sé por qué en el script había dólar un no funcionaba. Es dólar i. Evidentemente referenciamos el índice. Ahí tendríamos ese 4 3 y para

**[0:03:05]** este nos tendría que dar un dos. Ahí está. Este era el penúltimo, un poquito más complejo. Hemos hecho un script así sin quererlo. Y vamos a por el último de todos. Un saludo.

