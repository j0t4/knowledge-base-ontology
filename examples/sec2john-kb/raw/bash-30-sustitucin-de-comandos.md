---
type: raw-transcript
title: "#! Bash 30 - Sustitución de comandos"
youtube_id: mKplZVU5YUU
url: https://www.youtube.com/watch?v=mKplZVU5YUU
slug: bash-30-sustitucin-de-comandos
published: "2025-02-01"
duration: "3:08"
fetched_at: 2026-08-08
immutable: true
---

## Transcript

**[0:00:00]** secuon sabes que no importa lo largo que sea el comando ya que el intérprete de comandos lo reduce solamente a dos cosas no Cómo que dos si la sell de Linux es infinita me refiero a que él lo simplifica tan solo a dos casos una asignación de la forma algo es igual a

**[0:00:14]** algo o bien un comando una palabra seguido de varios argumentos las redirecciones son complementarias y no obligatorias variando entrada y salida al gusto pero y las tuberías loops condicionales listas de comandos y todo eso esos son comandos compuestos cuyas unidades bás son comandos simples en el fondo a ver si lo entiendo los comandos

**[0:00:33]** compuestos se reducen a grupos de comandos simples y los comandos simples se reducen a una de dos una asignación o un comando simple al uso y ese Comando al uso es una secuencia de palabras separadas por espacios en blanco cuya primera palabra es el nombre del Comando y el resto sus argumentos Y entonces se

**[0:00:50]** ejecuta antes de eso el intérprete realiza todas las expansiones posibles todo lo que no es la parte izquierda de una asignación o una redirección es susceptible de expandirse Cómo en las asignaciones lo que viene a la derecha del igual permite expansión de tilde expansión de parámetros sustitución de

**[0:01:06]** comandos y expansión aritmética antes de ser asignada esa variable se añade la cel actual y puedes verlas declaradas con el comando de clare - p en Comando se aplican todas las expansiones como la de llaves globbing sustitución de procesos mírate los otros vídeos que las hemos tratado ya tras expandirse la

**[0:01:22]** primera palabra se toma como el supuesto nombre del Comando deseado y el resto como sus argumentos y si no es ninguno de esos Pues error haber estudiado vale Y si ese nombre de comando es igual entre varios elementos porque caballero existen alias funciones comandos del sistema comandos de usuario Cómo decide

**[0:01:39]** cuál debe ejecutar lo que mencionas es el orden de precedencia El intérprete comienza buscando en este orden primero si el nombre no contiene barras o slashes lo cual indica que no es la ruta un fichero uno Busca la lista de alias y si lo hay lo ejecuta segundo si no Busca

**[0:01:54]** en la lista de funciones de la sel actual si hay match lo ejecuta tercero si no Busca en la lista de comandos integrados de la cell o buil INS si hay match lo ejecuta cuarto si no está en ninguno de los anteriores el intérprete Busca en cada ruta definida en la

**[0:02:08]** variable de entorno pth por un ejecutable con ese nombre aquí un detalle para evitar búsquedas recursivas en todos los directorios que definen la variable pth bas utiliza una tabla Hash para recordar las rutas a ficheros ejecutables si no se encuentra un Hash de ese pth entonces sí se realiza una

**[0:02:23]** búsqueda completa y ya por último si no se encuentra ese Comando en ninguno de los sitios anteriores entonces lo que hace la c es ejecutar una fun llamada command not Found handle en un entorno aparte con todos los parámetros originales si no existe esta función la c imprime un mensaje de error y devuelve

**[0:02:37]** un estado 127 y si le indico la ruta completa al comando pues se ejecuta ese fichero siempre y cuando sea un fichero ejecutable y lo hace en un entorno separado con los argumentos originales y si no es ejecutable en ese caso el intérprete entiende que se trata de un

**[0:02:52]** Script de la cell y lo ejecuta Pues de la manera convencional puede dar fallo evidentemente si lo que le estás pasando Es la lista de la compra ah y como sabes la cel espera la salida de la ejecución salvo que se ejecutará de forma asíncrona toma pedazo de comando

**[0:03:07]** que me ha salido

