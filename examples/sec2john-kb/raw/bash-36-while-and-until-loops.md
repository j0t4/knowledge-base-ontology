---
type: raw-transcript
title: "#! Bash 36 - While and Until Loops"
youtube_id: WE-mVnh6tHY
url: https://www.youtube.com/watch?v=WE-mVnh6tHY
slug: bash-36-while-and-until-loops
published: "2025-02-16"
duration: "3:13"
fetched_at: 2026-08-08
immutable: true
---

## Transcript

**[0:00:00]** no entiendo los bucles en bas hasta que no los entiendas Seguimos aquí secuon atrapados en el tiempo cómo los bucles o loops en bas como en cualquier lenguaje de programación sirven para iterar sobre un conjunto definido de instrucciones hasta que o mientras se cumpla una condición por ejemplo el bucle While

**[0:00:16]** tiene la siguiente sintaxis mientras una condición se cumpla hago algo técnicamente mientras el estado de salida del texto condición sea cero Entonces se Ejecutan las instrucciones y volvemos a comprobar la condición en una nueva iteración en el momento en el que la condición deja de ser cero Entonces

**[0:00:32]** el bucle finaliza y salimos del mismo por ejemplo mientras la variable number sea menor que 1000 entonces sumamos uno a la variable cuando llega a 1000 sale del bucle y termina el programa otro ejemplo mientras number sea menor que 100 le pedimos al usuario un número y lo sumamos al valor actual

**[0:00:49]** en cuanto supere 100 sale del bucle y termina el programa y un último ejemplo leemos la entrada del usuario hasta que nos introduce la palab mágica Pero cuál es la palabra mágica no consigo Salir de aquí la tienes en el Script en este caso Fíjate que negamos la condición es decir mientras la

**[0:01:10]** variable no sea la palabra mágica iteramos en el bucle Pero qué Ya está profe nada que un reinicio no consiga Pero mira que eres burro con un control c hubiera bastado Ah profe también hay bucles antil verdad correcto es otra forma de iterar hasta que se cumpla Esa

**[0:01:28]** condición usa la misma sintaxis que While con la diferencia de que mientras el estado de salida de la condición sea distinta de cero Entonces se Ejecutan las instrucciones del bucle y volvemos a comprobar la condición en una nueva iteración en el momento en el que la condición pasa a ser cero el bucle

**[0:01:44]** finaliza y sale del mismo se podría decir entonces que un antil es un While a la inversa algo así Mira este código es el mismo bucle While anterior adaptado con antil hasta que la palabra mágica sea exit itera en el bucle prente a mientras la palabra mágica no sea exit

**[0:02:00]** y tela en el bucle hasta que sea algo o mientras que no sea algo ahora bien Tienes que tener mucho cuidado con establecer la condición en el bucle si nunca llega a cumplirse nunca saldrás de él son todo condiciones que hacen que el bucle itere forever and ever en ese caso

**[0:02:15]** reinicio y pista ya Claro sí o ya directamente formatea el ordenador y vete a la cama a dormir profe Y qué hay de break y continue son dos palabras reservadas que permiten controlar mejor el bucle allí donde se encuentre continue se pasa a la siguiente iteración del bucle volviendo a testar

**[0:02:31]** la condición break sin embargo rompe el bucle y sale sin más tengo un ejemplo con los dos Mira suma uno a una variable en cada iteración del bucle hasta llegar a 100 vale pero en cada vuelta deja al usuario poder escribir dos instrucciones la instrucción Fast sum hace la suma

**[0:02:46]** total sin parar el bucle y la instrucción exit directamente realiza un break que rompe el bucle más interior es decir el único que hay en el momento actual con el valor sumado hasta ahora entendido seguro no

