#!/usr/bin/env python3
"""Consulta y mantenimiento de la tabla FODMAP (fodmap/alimentos.csv).

Uso:
  python scripts/fodmap.py buscar <texto>      # busca en nombre, alias, inglés e id (sin tildes ni mayúsculas)
  python scripts/fodmap.py ver <id>            # ficha completa de un alimento
  python scripts/fodmap.py alta <json>         # añade o actualiza filas (lista de objetos; clave = id)
  python scripts/fodmap.py validar             # comprueba columnas, valores y duplicados
  python scripts/fodmap.py lista [estado] [categoria]
"""
import csv
import json
import sys
import unicodedata
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
TABLA = RAIZ / "fodmap" / "alimentos.csv"
COLUMNAS = ["id", "alimento", "alias", "nombre_en", "categoria", "estado", "racion_baja",
            "limite_alto", "fodmaps", "estado_pdf", "fuente", "notas", "actualizado"]
ESTADOS = {"verde", "ambar", "rojo", "depende"}
CATEGORIAS = {"fruta-verdura", "lacteos", "cereales-legumbres-frutos-secos", "endulzantes-salsas",
              "proteinas-grasas-especias", "dulces-snacks", "bebidas", "platos-productos", "suplementos"}
FODMAPS = {"fructanos", "gos", "lactosa", "fructosa", "sorbitol", "manitol", "ninguno"}
OBLIGATORIAS = ["id", "alimento", "categoria", "estado", "fuente", "actualizado"]


def norm(s: str) -> str:
    s = unicodedata.normalize("NFKD", s or "").encode("ascii", "ignore").decode()
    return s.lower()


def leer():
    with TABLA.open(newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def escribir(filas):
    filas.sort(key=lambda r: (r["categoria"], r["id"]))
    with TABLA.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=COLUMNAS)
        w.writeheader()
        w.writerows(filas)


def errores_fila(r):
    errs = []
    for c in OBLIGATORIAS:
        if not (r.get(c) or "").strip():
            errs.append(f"falta {c}")
    if r.get("estado") and r["estado"] not in ESTADOS:
        errs.append(f"estado '{r['estado']}' no válido ({', '.join(sorted(ESTADOS))})")
    if r.get("estado_pdf") and r["estado_pdf"] not in ESTADOS:
        errs.append(f"estado_pdf '{r['estado_pdf']}' no válido")
    if r.get("categoria") and r["categoria"] not in CATEGORIAS:
        errs.append(f"categoria '{r['categoria']}' no válida ({', '.join(sorted(CATEGORIAS))})")
    for fm in filter(None, (x.strip() for x in (r.get("fodmaps") or "").split(";"))):
        if fm not in FODMAPS:
            errs.append(f"fodmap '{fm}' no válido ({', '.join(sorted(FODMAPS))})")
    extra = set(r) - set(COLUMNAS)
    if extra:
        errs.append(f"columnas desconocidas: {', '.join(sorted(extra))}")
    return errs


def ficha(r):
    icono = {"verde": "🟢", "ambar": "🟡", "rojo": "🔴", "depende": "⚪"}.get(r["estado"], "?")
    out = [f"{icono} {r['alimento']} [{r['id']}] — {r['estado'].upper()}"]
    for c, etiqueta in [("racion_baja", "Ración baja en FODMAP"), ("limite_alto", "Se vuelve alto a partir de"),
                        ("fodmaps", "FODMAP"), ("estado_pdf", "Estado en el PDF"), ("alias", "Alias"),
                        ("nombre_en", "Inglés"), ("fuente", "Fuente"), ("notas", "Notas"),
                        ("actualizado", "Actualizado")]:
        if r.get(c):
            out.append(f"   {etiqueta}: {r[c]}")
    return "\n".join(out)


def buscar(texto):
    q = norm(texto)
    filas = leer()
    hits = []
    for r in filas:
        campos = [r["id"], r["alimento"], r["alias"], r["nombre_en"]]
        nombres = [norm(x) for c in campos for x in c.replace("/", ";").split(";")]
        blob = " | ".join(norm(c) for c in campos)
        if any(n.strip() == q for n in nombres):
            hits.append((0, r))
        elif q in blob:
            hits.append((1, r))
        elif all(p in blob for p in q.split()):
            hits.append((2, r))
    if not hits:
        print(f"Sin resultados para '{texto}'. No está en la tabla: hay que investigarlo y darlo de alta.")
        return 1
    for _, r in sorted(hits, key=lambda h: h[0]):
        print(ficha(r))
    return 0


def alta(ruta):
    nuevas = json.loads(Path(ruta).read_text(encoding="utf-8"))
    if isinstance(nuevas, dict):
        nuevas = [nuevas]
    filas = leer()
    por_id = {r["id"]: r for r in filas}
    total_err = 0
    for n in nuevas:
        base = dict(por_id.get(n.get("id"), {c: "" for c in COLUMNAS}))
        base.update({k: ("" if v is None else str(v)) for k, v in n.items()})
        errs = errores_fila(base)
        if errs:
            total_err += 1
            print(f"✗ {n.get('id')}: {'; '.join(errs)}")
            continue
        accion = "actualizado" if base["id"] in por_id else "nuevo"
        por_id[base["id"]] = base
        print(f"✓ {base['id']} ({accion})")
    if total_err:
        print("No se ha guardado nada: corrige los errores.")
        return 1
    escribir(list(por_id.values()))
    return 0


def validar():
    filas = leer()
    errs = 0
    vistos = set()
    for r in filas:
        e = errores_fila(r)
        if r["id"] in vistos:
            e.append("id duplicado")
        vistos.add(r["id"])
        for x in e:
            errs += 1
            print(f"✗ {r['id']}: {x}")
    print(f"{len(filas)} alimentos, {errs} errores")
    return 1 if errs else 0


def lista(estado=None, categoria=None):
    for r in leer():
        if estado and r["estado"] != estado:
            continue
        if categoria and r["categoria"] != categoria:
            continue
        print(f"{r['estado']:7s} {r['categoria']:32s} {r['alimento']}  {('· ' + r['racion_baja']) if r['racion_baja'] else ''}")
    return 0


def main(argv):
    if len(argv) < 2:
        print(__doc__)
        return 1
    cmd, args = argv[1], argv[2:]
    if cmd == "buscar" and args:
        return buscar(" ".join(args))
    if cmd == "ver" and args:
        r = {x["id"]: x for x in leer()}.get(args[0])
        print(ficha(r) if r else f"No existe '{args[0]}'")
        return 0 if r else 1
    if cmd == "alta" and args:
        return alta(args[0])
    if cmd == "validar":
        return validar()
    if cmd == "lista":
        return lista(*(args + [None, None])[:2])
    print(__doc__)
    return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
