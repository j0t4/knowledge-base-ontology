---
type: raw-transcript
title: "#! Bash 29 - Shell Functions"
youtube_id: _jNocUeBCtU
url: https://www.youtube.com/watch?v=_jNocUeBCtU
slug: bash-29-shell-functions
published: "2025-01-30"
duration: "3:38"
fetched_at: 2026-08-08
immutable: true
---

## Transcript

**[0:00:00]** señor secuon conoce usted las funciones de la cell o sell functions me quiere sonar Pero no se preocupe de que se lo apunto yo a su cuenta que le va a venir ni pintado conocerlas una sell function es una agrupación de comandos reunidos bajo un mismo nombre cuando se invocan

**[0:00:13]** se invocan por ese nombre y se Ejecutan en lista como un comando regular pero eso es lo mismo que hace un Script no buen ojo pero hay diferencia se las comento al final de La charla recuérdelo Cómo se crean un nombre arbitrario seguido de paréntesis abierto y cerrado

**[0:00:27]** puede llevar la palabra reservada function antes pero es opcional si la lleva los paréntesis son opcionales seguidamente la lista de comandos se vuelve normalmente entre llaves pero ahí pone que no es obligatorio las llaves puede ser cualquier Comando compuesto un Loop un condicional es correcto por ejemplo este cuenta 10 contamos hasta 10 está

**[0:00:48]** usted especialmente despierto hoy le ha sentado bien el descanso y el nombre de la función puede ser igual al de un comando precisamente no no puede solapar con los comandos integrados especiales Cuáles son esos break eval exec pero a ver mira que tiene palabras para escoger y va a escoger justo una palabra

**[0:01:06]** reservada a ver Escoge una palabra Bob Bob Bob está bien no hay comandos Bob ni palabras reservadas Bob solo planeta Bob si sabe a qué película de animación me estoy refiriendo entonces Bob va a ser nuestro anotador del sistema cada vez que le pase un texto lo acumulará en un

**[0:01:22]** fichero Bob txte incluyendo la fecha de inserción como ve los parámetros se manejan De igual forma que en un Script en bas se pasan de forma posicional y se pueden utilizar los valores especiales tipo dólar almohadilla dólar asterisco sí ejemplo variables dentro de una función como en programación sabe usted algo de

**[0:01:51]** programación bueno variables locales solo con ámbito dentro de la función y sucesivas llamadas a otras se crean con la palabra reservada local local local local una variable local solo se referencia en el contexto actual de la s y sucesivas llamadas a otras Por ejemplo si una función Llama a otra función solo

**[0:02:10]** es visible de ahí hacia dentro y qué pasa si una función llamada desde otra función Define una variable que se llama igual que una variable local de la primera función creo que lo dicho bien Está usted hoy que lo rompe pero no vs no se rompe faltaría más

**[0:02:29]** existe el concepto de shadowing es decir que la nueva definición ensombrece a la anterior y desde ese punto en adelante es la que predomina vemos un ejemplo función 1 definimos la variable local 1 invocamos dos la función dos escribimos bar luego definimos bar fuera juntamos uno y en función dos bar

**[0:02:50]** es igual a 1 vale Y cómo puedo ver todas las cell functions que hay definidas en una cel Comando integrado de clire con el parámetro menos F mayúscula para ver el listado de nombres de función o menos F minúscula para ver el listado con la Definición completa de las funciones

**[0:03:04]** verad que hay un montón de cosas ahí eh En qué situación debeo utilizar una self function o en lugar de ello un Script gracias por recordarlo Generalmente un Script puede ser ejecutado por uno o varios usuarios o procesos ya que puede lanzarse como un comando desde un fichero y no necesita estar cargado todo

**[0:03:19]** el rato en memoria porque su ejecución no es tan frecuente sin embargo una función reside en memoria se ejecuta exclusivamente en el contexto de una cel con lo que lo limita el uso de unos pocos y su frecuencia de uso Debería ser más alta y eso sería todo caballero otra

**[0:03:33]** vez que se pira sin pagar

