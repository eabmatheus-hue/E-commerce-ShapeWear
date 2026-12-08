# Catálogo e coleções Shapermint na ShapeWear

Auditoria de 8 de dezembro de 2026. Loja de destino: `eqpici-ve.myshopify.com`; repositório: `eabmatheus-hue/E-commerce-ShapeWear`. A loja continua protegida por senha.

## Resultado

- **412 produtos** cadastrados como `ACTIVE` e publicados no canal **Loja virtual**: os 305 do inventário inicial e mais 107 encontrados nas coleções atuais da Shapermint. A carga adicional retornou 107 sucessos e nenhum erro; as duas publicações retornaram 412 sucessos e nenhum erro.
- **5.981 variantes** e **4.205 imagens** no catálogo. Todas as imagens estão `READY`. As 714 variantes dos 107 produtos adicionais foram conferidas quanto a SKU, posição, imagem vinculada e ordem da galeria; nenhum desvio. A auditoria dos 305 iniciais está em `12-carga-shopify-catalogo.md`.
- **48 coleções** manuais criadas e publicadas. A coleção padrão `frontpage` já existia e foi preservada. As 2.100 posições de produtos nas 48 coleções coincidem com a sequência das páginas de origem; nenhuma divergência ou categoria ausente.
- Preços seguem a taxa de referência informada pelo Senhor: USD × 1.029 CLP, arredondados ao milhar mais próximo terminado em `990`. Variantes desativadas na origem permaneceram indisponíveis.

## Fonte e método

As categorias e respectivas listas foram lidas do [menu e das páginas de coleções da Shapermint](https://shapermint.com/collections/shapewear) em 8 de dezembro de 2026, incluindo todas as páginas de paginação de cada coleção. O arquivo [`colecoes-fonte-shapermint.json`](colecoes-fonte-shapermint.json) registra as 48 listas e a ordem observada. A coluna `missing` desse arquivo indica apenas os 107 produtos que faltavam **no primeiro inventário de 305**; eles já foram cadastrados. O mapeamento para IDs da loja está em [`shopify-produtos-id-map.json`](shopify-produtos-id-map.json).

A criação usou coleções Shopify com `sortOrder: MANUAL`, inicialmente preenchidas com a lista de IDs na sequência observada. Uma consulta independente ao catálogo da Shopify confirmou a sequência completa de cada coleção. A publicação foi conferida pela API `publishedOnPublication` para a Loja virtual.

## Coleções

| # | Categoria na ShapeWear | Referência | Produtos |
|---:|---|---|---:|
| 1 | [Más vendidos](https://eqpici-ve.myshopify.com/collections/best-sellers) | [Shapermint](https://shapermint.com/collections/best-sellers) | 95 |
| 2 | [Fajas modeladoras](https://eqpici-ve.myshopify.com/collections/shapewear) | [Shapermint](https://shapermint.com/collections/shapewear) | 142 |
| 3 | [Sostenes](https://eqpici-ve.myshopify.com/collections/bras) | [Shapermint](https://shapermint.com/collections/bras) | 62 |
| 4 | [Camisetas y tops](https://eqpici-ve.myshopify.com/collections/tanks-camis) | [Shapermint](https://shapermint.com/collections/tanks-camis) | 20 |
| 5 | [Calzas modeladoras](https://eqpici-ve.myshopify.com/collections/leggings) | [Shapermint](https://shapermint.com/collections/leggings) | 21 |
| 6 | [Bodys modeladores](https://eqpici-ve.myshopify.com/collections/bodysuits) | [Shapermint](https://shapermint.com/collections/bodysuits) | 35 |
| 7 | [Packs y conjuntos](https://eqpici-ve.myshopify.com/collections/packs-and-bundles) | [Shapermint](https://shapermint.com/collections/packs-and-bundles) | 107 |
| 8 | [Black Friday](https://eqpici-ve.myshopify.com/collections/black-friday) | [Shapermint](https://shapermint.com/collections/black-friday) | 143 |
| 9 | [Shorts modeladores](https://eqpici-ve.myshopify.com/collections/shorts) | [Shapermint](https://shapermint.com/collections/shorts) | 36 |
| 10 | [Calzones modeladores](https://eqpici-ve.myshopify.com/collections/underwear) | [Shapermint](https://shapermint.com/collections/underwear) | 58 |
| 11 | [Fajas reductoras de cintura](https://eqpici-ve.myshopify.com/collections/waist-trainers) | [Shapermint](https://shapermint.com/collections/waist-trainers) | 2 |
| 12 | [Pantys y medias](https://eqpici-ve.myshopify.com/collections/hosiery) | [Shapermint](https://shapermint.com/collections/hosiery) | 2 |
| 13 | [Maternidad](https://eqpici-ve.myshopify.com/collections/maternity-collection) | [Shapermint](https://shapermint.com/collections/maternity-collection) | 4 |
| 14 | [Novedades](https://eqpici-ve.myshopify.com/collections/new-arrivals) | [Shapermint](https://shapermint.com/collections/new-arrivals) | 8 |
| 15 | [Liquidación](https://eqpici-ve.myshopify.com/collections/clearance) | [Shapermint](https://shapermint.com/collections/clearance) | 174 |
| 16 | [Fajas en tallas grandes](https://eqpici-ve.myshopify.com/collections/plus-size-shapewear) | [Shapermint](https://shapermint.com/collections/plus-size-shapewear) | 103 |
| 17 | [Control de abdomen](https://eqpici-ve.myshopify.com/collections/tummy-compression-shapewear) | [Shapermint](https://shapermint.com/collections/tummy-compression-shapewear) | 127 |
| 18 | [Control de muslos y caderas](https://eqpici-ve.myshopify.com/collections/shapewear-thighs-and-hips) | [Shapermint](https://shapermint.com/collections/shapewear-thighs-and-hips) | 54 |
| 19 | [Realce de glúteos](https://eqpici-ve.myshopify.com/collections/butt-enhancing-shapewear) | [Shapermint](https://shapermint.com/collections/butt-enhancing-shapewear) | 118 |
| 20 | [Control de espalda](https://eqpici-ve.myshopify.com/collections/back-smoothing-shapewear) | [Shapermint](https://shapermint.com/collections/back-smoothing-shapewear) | 100 |
| 21 | [Modeladores de pierna larga](https://eqpici-ve.myshopify.com/collections/long-leg-shapewear) | [Shapermint](https://shapermint.com/collections/long-leg-shapewear) | 16 |
| 22 | [Compresión alta](https://eqpici-ve.myshopify.com/collections/high-compression-level) | [Shapermint](https://shapermint.com/collections/high-compression-level) | 52 |
| 23 | [Compresión media](https://eqpici-ve.myshopify.com/collections/medium-compression-level) | [Shapermint](https://shapermint.com/collections/medium-compression-level) | 66 |
| 24 | [Compresión suave](https://eqpici-ve.myshopify.com/collections/light-compression-level) | [Shapermint](https://shapermint.com/collections/light-compression-level) | 16 |
| 25 | [Shapermint Essentials](https://eqpici-ve.myshopify.com/collections/shapermint-essentials) | [Shapermint](https://shapermint.com/collections/shapermint-essentials) | 61 |
| 26 | [Bali](https://eqpici-ve.myshopify.com/collections/bali) | [Shapermint](https://shapermint.com/collections/bali) | 14 |
| 27 | [Truekind](https://eqpici-ve.myshopify.com/collections/truekind) | [Shapermint](https://shapermint.com/collections/truekind) | 22 |
| 28 | [Maidenform](https://eqpici-ve.myshopify.com/collections/maidenform) | [Shapermint](https://shapermint.com/collections/maidenform) | 16 |
| 29 | [Curveez](https://eqpici-ve.myshopify.com/collections/curveez) | [Shapermint](https://shapermint.com/collections/curveez) | 26 |
| 30 | [Miraclesuit](https://eqpici-ve.myshopify.com/collections/miraclesuit) | [Shapermint](https://shapermint.com/collections/miraclesuit) | 23 |
| 31 | [TC](https://eqpici-ve.myshopify.com/collections/tc-fine-intimates) | [Shapermint](https://shapermint.com/collections/tc-fine-intimates) | 14 |
| 32 | [Sostenes sin aro](https://eqpici-ve.myshopify.com/collections/wireless-bras) | [Shapermint](https://shapermint.com/collections/wireless-bras) | 43 |
| 33 | [Sostenes para polera](https://eqpici-ve.myshopify.com/collections/t-shirt-bras) | [Shapermint](https://shapermint.com/collections/t-shirt-bras) | 18 |
| 34 | [Bralettes](https://eqpici-ve.myshopify.com/collections/bralette-bras) | [Shapermint](https://shapermint.com/collections/bralette-bras) | 10 |
| 35 | [Sostenes sin tirantes](https://eqpici-ve.myshopify.com/collections/strapless-bras) | [Shapermint](https://shapermint.com/collections/strapless-bras) | 3 |
| 36 | [Sostenes deportivos](https://eqpici-ve.myshopify.com/collections/sports-bras) | [Shapermint](https://shapermint.com/collections/sports-bras) | 3 |
| 37 | [Sostenes de cobertura completa](https://eqpici-ve.myshopify.com/collections/full-coverage-bras) | [Shapermint](https://shapermint.com/collections/full-coverage-bras) | 5 |
| 38 | [Sostenes minimizadores](https://eqpici-ve.myshopify.com/collections/minimizer-bras) | [Shapermint](https://shapermint.com/collections/minimizer-bras) | 3 |
| 39 | [Sostenes de maternidad](https://eqpici-ve.myshopify.com/collections/maternity-bras) | [Shapermint](https://shapermint.com/collections/maternity-bras) | 1 |
| 40 | [Sostenes Jelly](https://eqpici-ve.myshopify.com/collections/jelly-bras) | [Shapermint](https://shapermint.com/collections/jelly-bras) | 5 |
| 41 | [Sostenes copa A](https://eqpici-ve.myshopify.com/collections/small-busts-a-bras) | [Shapermint](https://shapermint.com/collections/small-busts-a-bras) | 37 |
| 42 | [Sostenes copa B](https://eqpici-ve.myshopify.com/collections/b-cup-bras) | [Shapermint](https://shapermint.com/collections/b-cup-bras) | 43 |
| 43 | [Sostenes copa C](https://eqpici-ve.myshopify.com/collections/c-cup-bras) | [Shapermint](https://shapermint.com/collections/c-cup-bras) | 56 |
| 44 | [Sostenes en tallas grandes](https://eqpici-ve.myshopify.com/collections/plus-size-bras) | [Shapermint](https://shapermint.com/collections/plus-size-bras) | 58 |
| 45 | [Wacoal](https://eqpici-ve.myshopify.com/collections/wacoal) | [Shapermint](https://shapermint.com/collections/wacoal) | 23 |
| 46 | [Accesorios](https://eqpici-ve.myshopify.com/collections/accessories) | [Shapermint](https://shapermint.com/collections/accessories) | 30 |
| 47 | [Calzas en tallas grandes](https://eqpici-ve.myshopify.com/collections/plus-size-leggings) | [Shapermint](https://shapermint.com/collections/plus-size-leggings) | 13 |
| 48 | [Fajas para novias](https://eqpici-ve.myshopify.com/collections/wedding-shapewear) | [Shapermint](https://shapermint.com/collections/wedding-shapewear) | 12 |

## Estado de publicação e próximos ajustes

As coleções e produtos estão publicados **no canal Loja virtual** da ShapeWear. A loja ainda está em modo privado por senha; liberar o acesso público exige uma ação separada no Shopify. Esta operação não alterou a senha, o tema, os menus nem a loja Sunset Club.

Os textos de produtos e as opções de variantes permanecem no idioma original da Shapermint, conforme a etapa de importação autorizada anteriormente. A tradução em lote para espanhol chileno continua pendente. O menu do tema não foi reorganizado nesta etapa; as 48 coleções estão acessíveis por seus endereços e podem ser ligadas à navegação em seguida.

Arquivos locais de auditoria operacional: `/private/tmp/shapewear-412-audit.jsonl`, `/private/tmp/shapewear-collections-audit.jsonl`, `/private/tmp/shapewear-extra-media-audit.jsonl`. São saídas temporárias da API, sem credenciais.
