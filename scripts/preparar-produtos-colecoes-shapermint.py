#!/usr/bin/env python3
"""Prepara os produtos adicionais encontrados nas coleções públicas da Shapermint."""

import json
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "catalogo-fonte-shapermint-colecoes.json"
OUTPUT = ROOT / "shopify-productset-colecoes-adicionais.jsonl"
RATE = Decimal("1029.00")


def price_clp(usd):
    raw = Decimal(str(usd)) * RATE
    thousands = ((raw - Decimal(990)) / Decimal(1000)).quantize(Decimal(1), rounding=ROUND_HALF_UP)
    return max(990, int(thousands * 1000 + 990))


def build(slug, product):
    if product["slug"] != slug:
        raise ValueError(f"Slug divergente: {slug}")
    images = product["images"]
    source_variants = product["variations_definition"]["product_variations"]
    if not images or not source_variants:
        raise ValueError(f"Produto sem imagens ou variantes: {slug}")
    image_by_id = {str(image["id"]): image["zoomSrc"] for image in images}
    if len(image_by_id) != len(images):
        raise ValueError(f"IDs de imagem duplicados: {slug}")
    files = [{"originalSource": image["zoomSrc"], "alt": image.get("alt") or "", "contentType": "IMAGE"}
             for image in images]
    file_by_url = {f["originalSource"]: f for f in files}
    names = [o["name"] for o in source_variants[0]["variation_attributes"]]
    options = [{"name": name, "position": n, "values": [{"name": value} for value in dict.fromkeys(
        v["variation_attributes"][n - 1]["value"] for v in source_variants)]}
        for n, name in enumerate(names, 1)]
    variants = []
    for position, variant in enumerate(source_variants, 1):
        attributes = variant["variation_attributes"]
        if [a["name"] for a in attributes] != names:
            raise ValueError(f"Opções divergentes: {slug}")
        image_ids = variant.get("images_id") or []
        if len(image_ids) != 1 or str(image_ids[0]) not in image_by_id:
            raise ValueError(f"Imagem de variante ausente: {slug} / {variant['id']}")
        amount = price_clp(variant["price"])
        compare = price_clp(variant["compare_at_price"]) if variant.get("compare_at_price") is not None else None
        row = {"position": position, "sku": variant.get("sku") or "", "price": str(amount),
               "published": not variant.get("disabled", False),
               "optionValues": [{"optionName": a["name"], "name": a["value"]} for a in attributes],
               "file": file_by_url[image_by_id[str(image_ids[0])]]}
        if compare is not None and compare > amount:
            row["compareAtPrice"] = str(compare)
        variants.append(row)
    return {"input": {"title": product["title"], "handle": slug,
                      "descriptionHtml": product.get("description_html") or "",
                      "vendor": product.get("vendor") or "", "productType": product.get("type") or "",
                      "status": "ACTIVE", "productOptions": options, "files": files, "variants": variants},
            "synchronous": True}


def main():
    source = json.loads(SOURCE.read_text())
    rows = []
    for slug, record in source.items():
        if record.get("error") or not record.get("product"):
            raise ValueError(f"Fonte incompleta: {slug}")
        rows.append(build(slug, record["product"]))
    if len(rows) != 107:
        raise ValueError(f"Esperados 107 produtos adicionais; encontrados {len(rows)}")
    with OUTPUT.open("w") as f:
        for row in rows:
            f.write(json.dumps(row, ensure_ascii=False, separators=(",", ":")) + "\n")
    print(f"Preparados {len(rows)} produtos, {sum(len(r['input']['variants']) for r in rows)} variantes e "
          f"{sum(len(r['input']['files']) for r in rows)} imagens: {OUTPUT}")


if __name__ == "__main__":
    main()
