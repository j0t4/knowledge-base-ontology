---
type: reference
title: "Cómo ejecutar la evaluación"
description: "Instrucciones de ejecución que un runner sigue para producir un recibo."
generated: { by: human:jota, at: 2026-08-03T07:50:00Z }
---

# Instrucciones

1. Resolver el `split` y el `model_id` a partir de los parámetros declarados.
2. Ligar la computación con esos valores, sin reescribirla.
3. Ejecutarla y devolver un recibo con `run_id`, el código realmente ejecutado
   (`executed_code`) y el `result`.

El recibo es un artefacto de tiempo de ejecución: se devuelve al consumidor y no
se almacena en el bundle.
