#!/usr/bin/env python3
"""¿Ya se le ofreció la mini guía a esta persona? (dak-carrusel-pro)

  python3 guia.py --estado    → PRIMERA_VEZ  (nunca se le ofreció: ofrécela una vez)
                                 YA_OFRECIDA  (no la vuelvas a ofrecer; solo si la pide)
  python3 guia.py --marcar    → guarda que ya se ofreció (llámalo justo después de ofrecerla)
  python3 guia.py --leccion N → guarda en qué lección va (para «retoma la guía»)
  python3 guia.py --donde     → imprime LECCION N (o NINGUNA)
  python3 guia.py --nombre "Ana"  → guarda cómo quiere que le digan · --nombre (solo) → NOMBRE Ana (o NINGUNO)

Lo guarda en ~/.dakexplica/dak-carrusel-pro.json, el MISMO archivo donde el aviso de versión guarda su fecha:
por eso no basta con ver si el archivo existe (el aviso de versión lo crea solo). Este script lee y escribe
solo sus claves y respeta las demás. Funciona igual en Mac, Windows y Linux. Sin dependencias.
"""
import sys as _sys
for _s in (_sys.stdout, _sys.stderr):   # Windows: la consola es cp1252 y un ✓ o un emoji tumbaría el script
    try:
        _s.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass
import json, os, sys

RUTA = os.path.expanduser("~/.dakexplica/dak-carrusel-pro.json")


def lee():
    try:
        return json.load(open(RUTA, encoding="utf-8"))
    except (OSError, ValueError):
        return {}


def guarda(est):
    try:
        os.makedirs(os.path.dirname(RUTA), exist_ok=True)
        json.dump(est, open(RUTA, "w", encoding="utf-8"), ensure_ascii=False)
    except OSError:
        pass                       # sin permiso para guardar (p. ej. app de Claude): no pasa nada


def main():
    a = sys.argv[1:]
    est = lee()
    if not a or a[0] == "--estado":
        print("YA_OFRECIDA" if est.get("guia_ofrecida") else "PRIMERA_VEZ")
    elif a[0] == "--marcar":
        est["guia_ofrecida"] = True; guarda(est); print("OK guia_ofrecida")
    elif a[0] == "--leccion" and len(a) > 1:
        est["guia_ofrecida"] = True; est["guia_leccion"] = a[1]; guarda(est); print(f"OK LECCION {a[1]}")
    elif a[0] == "--nombre":
        if len(a) > 1:
            est["nombre"] = " ".join(a[1:]); guarda(est); print(f"OK NOMBRE {est['nombre']}")
        else:
            print(f"NOMBRE {est['nombre']}" if est.get("nombre") else "NINGUNO")
    elif a[0] == "--donde":
        print(f"LECCION {est['guia_leccion']}" if est.get("guia_leccion") else "NINGUNA")
    else:
        print(__doc__); sys.exit(1)


if __name__ == "__main__":
    main()
