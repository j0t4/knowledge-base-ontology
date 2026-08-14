---
type: raw-transcript
title: "#! Bash 23 - Comparison with double brackets [[ ... ]] and Operand \" =~ \""
youtube_id: 50BZaPhpaOg
url: https://www.youtube.com/watch?v=50BZaPhpaOg
slug: bash-23-comparison-with-double-brackets-and-operand
published: "2025-01-14"
duration: "4:14"
fetched_at: 2026-08-08
immutable: true
---

## Transcript

**[0:00:00]** se tuon presente doble corchete en la línea de comandos de Linux te lo explico O pasas del tema y no te vuelvo a hacer caso en dos semanas porque voy a estar muy ocupado con mis cosas Si me lo pinta así bien pues atento el doble corchete es una extensión moderna del corchete

**[0:00:14]** simple que como ya vimos en la anterior lección sirve para ejecutar comparaciones en scripts y en la línea de comandos lo primero todas las comparaciones que acepta el corchete simple son ejecutables por el corchete doble bien veo que es correcto y lo segundo lo siguiente que vamos a ver es

**[0:00:33]** un conjunto de diferencias entre el corchete doble y el corchete simple vete probando a medida que te voy diciendo comparaciones podemos usar el símbolo mayor o menor para comparar strings veo que es correcto con el simple me interpreta el símbolo menor como una redirección vale la d va antes que la

**[0:00:56]** z eh Cómo que mayor que 18 ojo que estamos comparando strings no números La respuesta es el resultado de un ordenamiento léxico gráfico dos Es mayor que uno no que 18 el doble corchete acepta match de patrones es decir puedes utilizar asterisco interrogación y corchete simple para indicar un patrón

**[0:01:17]** en la comparación por ejemplo los siguientes puedes utilizar un símbolo de igual o dos símbolos de iguales es equivalente podemos también utilizar los operadores lógicos and y or en dobles corchetes en los simples para utilizar and y or hay que utilizar menos a y menos o respectivamente cor rollete usa

**[0:01:54]** paréntesis para agrupar operaciones lógicas complejas Y por último no menos interesante con el doble corchete podemos utilizar el operador especial igual virgulilla no no sé realmente cómo llamarlo es el igual virgulilla el String a la derecha del operando es una expresión regular contra la que se machea el String de la

**[0:02:18]** izquierda vamos a decir por ejemplo si tiene elementos de puntuación vale Sí que tiene tiene alguna mayúscula también tiene para indicar principio y fin en la expresión regular utilizamos circunflejo y Dolar respectivamente pero tienen que ir por fuera de las dobles comillas curioso pero quiero que sea más complicado una

**[0:02:47]** expresión regular de 7 m validar si un String tiene una URL por ejemplo Sí bueno no está mal 7 M tampoco es Ah y una cosa importante que debo decirte en secreto el doble corchete está permitido en algunas cells pero no en todas Es un complemento que no está

**[0:03:05]** dentro de la estandarización fix Pos existen una familia de estándares que definen la compatibilidad entre sistemas operativos un sistema operativo que obedece a posix ofrece con ciertas garantías que un Script que escribamos aquí se puede llevar y ejecutar allá Ajá bien pues que sepas que el doble corchete no garantiza la portabilidad

**[0:03:26]** vale Y pues que intentes usar mejor el simple en los scripts que vayas a compartir por mucho que te pese no me pesa por qué lo dicen bajito como si estuviera no sé divulgando algo malo no bueno porque el doble corchete no es del todo puro Aunque Sí muy útil No sé si me

**[0:03:45]** entiendes Ah claro y al no ser puro a usted le cuesta hablar de ello por si acaso no se le reprenden las autoridades con un castigo disciplinar o le condenan a la Obrera más bien que para mí usar el doble corchete es un poco cargo de con claro es comprensible una persona de

**[0:04:03]** principios como usted utilizando un comando que no es posix debe de ser duro está siendo condescendiente

