# -*- coding: utf-8 -*-
"""
Exporta el catalogo de tours definido en generate_pages.py a reservas/tours.json,
para que la herramienta interna de reservas (PHP) use siempre los mismos datos
que la web publica, sin mantener una segunda copia a mano.

Uso: python3 export_tours_json.py
Se debe correr cada vez que se agrega/edita un tour en generate_pages.py.

Nota: generate_pages.py no tiene un bloque "if __name__ == '__main__':", asi que
un `import generate_pages` normal regeneraria todas las paginas del sitio como
efecto secundario. Para evitar eso, este script lee el archivo fuente y extrae
solo las asignaciones literales `tours` y `sorted_tours` con el modulo ast, sin ejecutar el
resto del archivo.
"""
import ast
import json
import os
import shutil

with open("generate_pages.py", encoding="utf-8") as f:
    _tree = ast.parse(f.read(), filename="generate_pages.py")

_data = {
    _node.targets[0].id: ast.literal_eval(_node.value)
    for _node in _tree.body
    if isinstance(_node, ast.Assign) and getattr(_node.targets[0], "id", None) in ("tours", "sorted_tours")
}
tours, sorted_tours = _data["tours"], _data["sorted_tours"]

CAT_LABELS = {
    "mar": {"es": "Aventura Marina", "en": "Marine Adventure"},
    "desierto": {"es": "Desierto", "en": "Desert"},
    "aire": {"es": "Actividad Aerea", "en": "Aerial Activity"},
    "cultura": {"es": "Cultura e Historia", "en": "Culture & History"},
    "traslados": {"es": "Traslados Privados", "en": "Private Transfers"},
}
CAT_ORDER = {"mar": 0, "desierto": 1, "aire": 2, "cultura": 3, "traslados": 4}

# Foto de cada tour para el voucher: copia del JPG liviano de img/og (optimize_images.py).
PHOTOS_DIR = "reservas/img/tours"
os.makedirs(PHOTOS_DIR, exist_ok=True)

out = []
for slug in sorted_tours:
    t = tours[slug]
    clean_filename = t["filename"].removesuffix(".html")
    photo = os.path.splitext(os.path.basename(t["image"]))[0] + ".jpg"
    shutil.copy2(f"img/og/{photo}", PHOTOS_DIR)
    out.append({
        "slug": slug,
        "photo": photo,
        "category": t["category"],
        "category_order": CAT_ORDER.get(t["category"], 99),
        "category_label_es": CAT_LABELS.get(t["category"], {}).get("es", t["category"]),
        "category_label_en": CAT_LABELS.get(t["category"], {}).get("en", t["category"]),
        "title_es": t["es"]["h1"],
        "title_en": t["en"]["h1"],
        "price": t["price"],
        "price_val": t["price_val"],
        "price_cur": t["price_cur"],
        "price_options": t.get("price_options", []),
        "min_charge_pax": t.get("min_charge_pax"),
        "group_price": t.get("group_price"),
        "quote_only": bool(t.get("quote_only", False)),
        "schedule_es": t["es"].get("schedule_label", ""),
        "schedule_en": t["en"].get("schedule_label", ""),
        "url_es": f"https://solymarparacas.com/{clean_filename}",
        "url_en": f"https://solymarparacas.com/en/{clean_filename}",
    })

# Variantes que solo se venden desde la herramienta de reservas (no tienen pagina
# publica): copian los datos de un tour base y sobrescriben slug, titulo y precio.
RESERVAS_ONLY_VARIANTS = [
    {
        "base": "buggies-sandboard-huacachina",
        "slug": "buggies-sandboard-huacachina-desde-paracas",
        "title_es": "Buggies y Sandboard en Huacachina desde Paracas",
        "title_en": "Huacachina Dune Buggy & Sandboarding from Paracas",
        "price": "S/ 100",
        "price_val": "100",
        "schedule_es": "* Incluye traslado desde Paracas a Huacachina. Turnos recomendados a las 4:00 PM y 4:30 PM para disfrutar de la puesta del sol.",
        "schedule_en": "* Includes transfer from Paracas to Huacachina. Best times are 4:00 PM and 4:30 PM to enjoy the sunset.",
    },
]

for variant in RESERVAS_ONLY_VARIANTS:
    base = next(t for t in out if t["slug"] == variant["base"])
    out.append({**base, **{k: v for k, v in variant.items() if k != "base"}})

out.sort(key=lambda x: x["category_order"])  # estable: dentro de cada categoria queda el orden de sorted_tours

with open("reservas/tours.json", "w", encoding="utf-8") as f:
    json.dump(out, f, ensure_ascii=False, indent=2)

print(f"Exportados {len(out)} tours a reservas/tours.json")
