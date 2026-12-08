#!/usr/bin/env python3
"""Prepara coleções manuais na ordem observada nas páginas da Shapermint."""

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "colecoes-fonte-shapermint.json"
ID_MAP = ROOT / "shopify-produtos-id-map.json"
OUTPUT = ROOT / "shopify-colecoes-shapermint.jsonl"

TITLES = {
    "best-sellers": "Más vendidos", "shapewear": "Fajas modeladoras", "bras": "Sostenes",
    "tanks-camis": "Camisetas y tops", "leggings": "Calzas modeladoras", "bodysuits": "Bodys modeladores",
    "packs-and-bundles": "Packs y conjuntos", "black-friday": "Black Friday", "shorts": "Shorts modeladores",
    "underwear": "Calzones modeladores", "waist-trainers": "Fajas reductoras de cintura",
    "hosiery": "Pantys y medias", "maternity-collection": "Maternidad", "new-arrivals": "Novedades",
    "clearance": "Liquidación", "plus-size-shapewear": "Fajas en tallas grandes",
    "tummy-compression-shapewear": "Control de abdomen", "shapewear-thighs-and-hips": "Control de muslos y caderas",
    "butt-enhancing-shapewear": "Realce de glúteos", "back-smoothing-shapewear": "Control de espalda",
    "long-leg-shapewear": "Modeladores de pierna larga", "high-compression-level": "Compresión alta",
    "medium-compression-level": "Compresión media", "light-compression-level": "Compresión suave",
    "shapermint-essentials": "Shapermint Essentials", "bali": "Bali", "truekind": "Truekind",
    "maidenform": "Maidenform", "curveez": "Curveez", "miraclesuit": "Miraclesuit", "tc-fine-intimates": "TC",
    "wireless-bras": "Sostenes sin aro", "t-shirt-bras": "Sostenes para polera",
    "bralette-bras": "Bralettes", "strapless-bras": "Sostenes sin tirantes",
    "sports-bras": "Sostenes deportivos", "full-coverage-bras": "Sostenes de cobertura completa",
    "minimizer-bras": "Sostenes minimizadores", "maternity-bras": "Sostenes de maternidad",
    "jelly-bras": "Sostenes Jelly", "small-busts-a-bras": "Sostenes copa A",
    "b-cup-bras": "Sostenes copa B", "c-cup-bras": "Sostenes copa C",
    "plus-size-bras": "Sostenes en tallas grandes", "wacoal": "Wacoal",
    "accessories": "Accesorios", "plus-size-leggings": "Calzas en tallas grandes",
    "wedding-shapewear": "Fajas para novias",
}


def main():
    source = json.loads(SOURCE.read_text())
    if len(source) != 48 or set(TITLES) != {c["slug"] for c in source}:
        raise ValueError("Lista de coleções divergente")
    mapping = json.loads(ID_MAP.read_text())
    if len(mapping) != 412:
        raise ValueError(f"Esperados 412 produtos; encontrados {len(mapping)}")
    with OUTPUT.open("w") as f:
        for collection in source:
            if collection["errors"] or len(collection["products"]) != collection["expected"]:
                raise ValueError(f"Coleção incompleta: {collection['slug']}")
            if len(collection["products"]) != len(set(collection["products"])):
                raise ValueError(f"Produto repetido: {collection['slug']}")
            ids = [mapping[s] for s in collection["products"]]
            if collection["slug"] == "waist-trainers":
                continue  # Coleção piloto já criada e conferida.
            payload = {"input": {"title": TITLES[collection["slug"]], "handle": collection["slug"],
                                 "sortOrder": "MANUAL", "products": ids}}
            f.write(json.dumps(payload, ensure_ascii=False, separators=(",", ":")) + "\n")
    print(f"Preparadas 47 coleções adicionais: {OUTPUT}")


if __name__ == "__main__":
    main()
