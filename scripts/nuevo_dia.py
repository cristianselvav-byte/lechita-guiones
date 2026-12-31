#!/usr/bin/env python3
"""Agrega un día nuevo de 16 guiones a la página.

Uso (Codex o a mano):
  python3 scripts/nuevo_dia.py --fecha 2027-01-01 --entrada borrador.json
  python3 scripts/nuevo_dia.py --revisar            (solo revisa todo lo que ya hay)

borrador.json = lista de 16 objetos {"n","t","d","v"} (v = guion CON marcas de emoción).
El script crea "x" (sin marcas) y "m" (duración), revisa las reglas, escribe
guiones/<fecha>.json y agrega la fecha a guiones/indice.json.
"""
import argparse, json, re, sys, datetime, pathlib

RAIZ = pathlib.Path(__file__).resolve().parent.parent
CARPETA = RAIZ / "guiones"
INDICE = CARPETA / "indice.json"
PALABRAS_MIN, PALABRAS_MAX = 380, 560   # unos 2:00 a 3:00
PPM = 188                               # palabras por minuto de la voz


def sin_marcas(v: str) -> str:
    s = re.sub(r"\[[^\]]*\]\s*", "", v)
    s = re.sub(r"(^|\n)\s*\.\.\.\s*", r"\1", s)
    s = re.sub(r"\.\.\.\s*(?=[\"\u201c]?[a-z])", ", ", s)
    s = re.sub(r"(\w)\.\.\.\s+(?=[A-Z]{2})", r"\1 ", s)
    s = s.replace("...", ".")
    s = re.sub(r"\b[A-Z][A-Z']*[A-Z]\b", lambda m: m.group(0) if m.group(0) in ("OK",) else m.group(0).lower(), s)
    s = re.sub(r"(^|[.!?][\"\u201d]?\s+|\n\s*[\"\u201c]?)([a-z])", lambda m: m.group(1) + m.group(2).upper(), s)
    s = re.sub(r"\bi\b", "I", s)
    s = re.sub(r"[ \t]+", " ", s)
    s = re.sub(r" +([.,!?])", r"\1", s)
    s = re.sub(r",\s*([.!?,])", r"\1", s)
    s = re.sub(r"\.\.+", ".", s)
    s = re.sub(r"([!?])\.", r"\1", s)
    return "\n".join(l.strip() for l in s.split("\n") if l.strip())


def duracion(x: str) -> str:
    seg = round(len(x.split()) / PPM * 60)
    return f"{seg // 60}:{seg % 60:02d}"


def revisar_dia(guiones, fecha, avisos, estricto=True):
    ok = True
    if not isinstance(guiones, list) or len(guiones) != 16:
        avisos.append(f"{fecha}: tiene que haber 16 guiones, hay {len(guiones) if isinstance(guiones, list) else 0}")
        return False
    vistos = set()
    for i, g in enumerate(guiones):
        for campo in ("n", "t", "d", "v", "x", "m"):
            if campo not in g:
                avisos.append(f"{fecha} #{i}: falta el campo '{campo}'"); ok = False
        if g.get("n") != i:
            avisos.append(f"{fecha} #{i}: 'n' debería ser {i}"); ok = False
        v = g.get("v", "")
        if not v.lower().lstrip("[").startswith(("mysterious", "whisper", "quiet", "curious")) and "In this world" not in v[:120]:
            avisos.append(f"{fecha} #{i}: no arranca con 'In this world...'")
        if "[" not in v:
            avisos.append(f"{fecha} #{i}: no tiene marcas de emoción [..]"); ok = False
        for frase in ("only one rule", "weird part", "That's when I understood"):
            if frase not in v:
                avisos.append(f"{fecha} #{i}: le falta la frase '{frase}'")
        pal = len(g.get("x", "").split())
        if not PALABRAS_MIN <= pal <= PALABRAS_MAX:
            avisos.append(f"{fecha} #{i}: tiene {pal} palabras (debe ser {PALABRAS_MIN}-{PALABRAS_MAX})"); ok = ok and not estricto
        if g.get("t") in vistos:
            avisos.append(f"{fecha} #{i}: título repetido"); ok = False
        vistos.add(g.get("t"))
    return ok


def leer_indice():
    if INDICE.exists():
        return json.loads(INDICE.read_text(encoding="utf-8"))
    return {"dias": []}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--fecha", help="AAAA-MM-DD (por defecto, hoy)")
    ap.add_argument("--entrada", help="borrador.json con los 16 guiones")
    ap.add_argument("--revisar", action="store_true")
    ap.add_argument("--forzar", action="store_true", help="sobrescribir un día que ya existe")
    a = ap.parse_args()
    avisos = []

    if a.revisar:
        todo_ok = True
        for f in leer_indice()["dias"]:
            datos = json.loads((CARPETA / f"{f}.json").read_text(encoding="utf-8"))
            todo_ok &= revisar_dia(datos["guiones"], f, avisos, estricto=False)
        print("\n".join(avisos) or "Todo bien.")
        sys.exit(0 if todo_ok else 1)

    fecha = a.fecha or datetime.date.today().isoformat()
    datetime.date.fromisoformat(fecha)
    destino = CARPETA / f"{fecha}.json"
    if destino.exists() and not a.forzar:
        sys.exit(f"Ya existe {destino.name}. Usá otra fecha o --forzar.")
    borrador = json.loads(pathlib.Path(a.entrada).read_text(encoding="utf-8"))
    if isinstance(borrador, dict):
        borrador = borrador.get("guiones", [])
    guiones = []
    for i, g in enumerate(borrador):
        v = str(g["v"]).strip()
        x = sin_marcas(v)
        guiones.append({"n": i, "t": str(g["t"]).strip(), "d": str(g["d"]).strip(), "m": duracion(x), "v": v, "x": x})

    # que no repita títulos de los últimos 14 días
    viejos = set()
    for f in leer_indice()["dias"][-14:]:
        p = CARPETA / f"{f}.json"
        if p.exists():
            viejos |= {g["t"] for g in json.loads(p.read_text(encoding="utf-8"))["guiones"]}
    for g in guiones:
        if g["t"] in viejos:
            avisos.append(f"#{g['n']}: el título '{g['t']}' ya salió en los últimos 14 días")

    ok = revisar_dia(guiones, fecha, avisos)
    print("\n".join(avisos) or "Todo bien.")
    if not ok or any("ya salió" in x for x in avisos):
        sys.exit("No guardé nada: arreglá lo de arriba y corré otra vez.")

    destino.write_text(json.dumps({"fecha": fecha, "guiones": guiones}, ensure_ascii=False, indent=1), encoding="utf-8")
    ind = leer_indice()
    ind["dias"] = sorted(set(ind["dias"]) | {fecha})
    INDICE.write_text(json.dumps(ind, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"Listo: guiones/{fecha}.json y guiones/indice.json")


if __name__ == "__main__":
    main()
