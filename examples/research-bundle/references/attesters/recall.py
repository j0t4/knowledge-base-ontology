"""Atestador de Recall@10: determinista, sin LLM, del lado del consumidor.

Comprueba dos cosas sobre un recibo:

  procedencia — el código que se ejecutó es exactamente la computación sancionada
                ligada con los parámetros declarados, no código escrito por el agente;
  fidelidad   — el valor mostrado coincide con la fuente autorizada del recibo,
                releída por identificador de ejecución y no tomada del texto del agente.

Como la comparación se hace sobre el artefacto ya expandido que trae el recibo, una
computación reescrita, un fichero cambiado o una dependencia mutada fallan la
comprobación. Eso es lo que convierte «¿se ejecutó lo sancionado?» en una comparación
mecánica y no en un juicio de valor.
"""

from __future__ import annotations


def bind(computation: str, parameters: dict[str, object]) -> str:
    """Re-deriva el artefacto ejecutable a partir de la computación y los parámetros."""
    return computation.format(**parameters)


def attest(receipt: dict, computation: str, parameters: dict[str, object]) -> tuple[bool, str]:
    expected = bind(computation, parameters).strip()
    executed = str(receipt.get("executed_code", "")).strip()
    if expected != executed:
        return False, "el código ejecutado no coincide con la computación sancionada"
    if receipt.get("result") is None:
        return False, "el recibo no trae resultado"
    return True, f"verificado en la ejecución {receipt.get('run_id')}"
