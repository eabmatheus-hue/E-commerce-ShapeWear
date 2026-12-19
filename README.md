# Projeto — E-commerce de cintas modeladoras no Chile

Projeto independente para validar uma operação de dropshipping no Chile, com lançamento inicial adaptado à temporada de Natal de 2026.

## Escopo inicial

- Mercado: Chile.
- Categoria: cintas modeladoras e shapewear.
- Modelo: dropshipping, sujeito à validação de fornecedor, prazo, impostos e política de devolução.
- Moeda de comunicação: CLP.
- Idioma: espanhol chileno neutro.
- Plataforma candidata: Shopify, preservando checkout, variantes, carrinho e pagamentos nativos.
- Objetivo do MVP: validar demanda, taxa de conversão, margem líquida e capacidade de entrega antes de ampliar catálogo.

## Documentos

- `01-inteligencia-transferida.md`: aprendizados reutilizáveis dos históricos, separados de fatos da nova marca.
- `02-inteligencia-mercado-chile.md`: dados atuais, hipóteses e restrições do mercado chileno.
- `03-oferta-natal.md`: direção de oferta, calendário e comunicação sazonal.
- `04-arquitetura-loja.md`: estrutura sugerida da loja, PDP e checkout.
- `05-checklist-validacao.md`: tarefas e critérios para sair da hipótese.
- `06-fontes-e-proveniencia.md`: fontes locais, conversas, GitHub e web, com limites de uso.
- `07-briefing-pdp-moldea.md`: nova direção leve e minimalista e estrutura funcional da página de produto, com dependências e regras para implementação.

## Regra de proveniência

VANT, ZAYA, SDZ, Red Beach/Sunset Club, Creators by MTH e Corpo Bonito são referências separadas. Nenhum nome, preço, claim, review, imagem, política, dado de cliente ou identidade dessas operações está aprovado para esta marca.

## Estado e conexão Shopify

A loja padrão é **Moldea ShapeWear** em [moldeashapewear.com](https://moldeashapewear.com). [Administrador](https://admin.shopify.com/store/shapewear-cl/themes) · `shapewear-cl.myshopify.com`.

- Em 19/12/2026, o tema ativo da origem `eqpici-ve.myshopify.com` (191791136851) foi copiado e publicado como **Moldea ShapeWear Chile** (171129012459). Tema anterior no destino para reversão — Prestige (158008705259).
- A CLI usa a loja definitiva por padrão na raiz e em `theme-shapewear`. Confirme com `shopify theme list`. Em outros diretórios, informe `--store shapewear-cl.myshopify.com`.
- Antes de editar, baixe o tema ativo com `shopify theme pull --live --store shapewear-cl.myshopify.com --path <pasta-vazia>`. Trabalhe em rascunho e publique apenas com autorização. Os diretórios históricos não reproduzem necessariamente a versão em produção.
- A auditoria de 08/12 e os IDs de produtos e coleções da loja temporária são históricos. Consulte os IDs do destino antes de cadastrar produtos ou associar menus, arquivos e coleções.
