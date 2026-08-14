---
type: raw-transcript
title: "#! Bash 32 - Señales (Signals)"
youtube_id: 6qq5nk-MXc8
url: https://www.youtube.com/watch?v=6qq5nk-MXc8
slug: bash-32-seales-signals
published: "2025-02-05"
duration: "3:07"
fetched_at: 2026-08-08
immutable: true
---

## Transcript

**[0:00:00]** te envío la señal ahora tú Respóndeme nada Y si te envío esta otra señal nada profesor Qué susto me ha dado por un momento pensé que estaba consiguiendo algo Junior Qué haces aquí a oscuras estoy aprendiendo sobre las señales de linus y para aprender Necesito un ambiente más

**[0:00:22]** reservado señales con el más allá te refieres y necesitas portátil para conectarte Cómo por WiFi l señales línea de comandos anda sal de ahí y vuelve a clase que yo te lo explico si tu tío se entera de que has pasado un rato en el armario de las escobas la va a volver a

**[0:00:38]** tomar conmigo antes de que se ponga en plan sermón le diré que sé lo que son las señales de Linux y cuáles existen una señal es una interrupción enviada a los programas para indicar que algo importante fuera del flujo normal acaba de ocurrir hay un listado limitado se

**[0:00:53]** puede ver con Kill men l o trap men l dos comandos esenciales para el tratamiento de Señales una señal famosa es si in cuando el usuario pulsa control C para interrumpir la ejecución de un programa no está mal el resumen a ver si te va a sentar bien el armario Romero

**[0:01:08]** hay muchas señales pero las más interesantes para el usuario son sig app o señal un se envía cuando los procesos están colgados sig in o señal dos señal de interrupción controlada por el usuario combinación de teclado control c C quit O señal 3 combinación control d de teclado enviada por el usuario sig

**[0:01:26]** fpe o señal 8 la envía al sistema cuando hay una oper ación aritmética no permitida por ejemplo una división por cero señal nueve osig Kill la típica señal de matar un proceso ningún proceso puede escapar a esta señal sig alarm o señal 14 utilizadas por los timers chck

**[0:01:42]** term o señal 15 Es la versión suave del Kill se puede capturar por el proceso y se pueden realizar ciertas acciones antes de terminar aquí me pierdo todos los programas reaccionan igual a todas las señales no depende del programador pero cada señal tiene un comportamiento por defecto si no se especifica uno

**[0:01:57]** propio tú puedes hacer que tu programa ejecute una rutina antes de cerrarse por interrupción del usuario por ejemplo para limpiar ficheros temporales y no dejar basurilla por ahí profe Y cómo puedo enviar señales Comando Kill menos señal y el pid del proceso mandas cualquier señal con el número o el

**[0:02:14]** nombre al proceso deseado y para capturarlas Comando trap acción entre comillas y la señal o señales que lo [Música] desencadenen qué guay y otra cosa Junior bas como cualquier programa Define su comportamiento ante señales a su manera Por ejemplo una cell ignora la señal sig term también ignora sig quit sig int de

**[0:02:43]** interrupción sin embargo se captura y se maneja por ejemplo saldría de cualquier Loop en curso la cell por defecto sale al recibir sig app antes de salir una cel interactiva reenvía sigap a todos los Jobs corriendo o parados los parados reciben sigc para Gar que reciben up y

**[0:03:01]** ya está todo controlado es un poco pesado Mejor me voy al armario de las escobas

