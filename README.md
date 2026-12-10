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

A loja de trabalho agora é **ShapeWear** (`eqpici-ve.myshopify.com`). O Shopify CLI foi autenticado com uma conta que tem acesso a essa loja; `shopify theme list --store eqpici-ve.myshopify.com` confirmou:

- Tema ativo: `E-commerce - ShapeWear - Chile` — `191678283859`.
- Tema não publicado: `Horizon` — `191678218323`.

O tema ativo é a versão atual indicada pelo usuário e serve como referência de continuidade. O rascunho antigo `198697091438` em `usesunsetclub.myshopify.com` é histórico; não use mais a Sunset como destino deste projeto. Para inspeções do CLI, informe explicitamente `--store eqpici-ve.myshopify.com`. Antes de futuras alterações de tema, trabalhe em uma cópia não publicada do tema ativo; não envie alterações diretamente para o tema ativo sem autorização específica.

**Atualização de direção em 10 de dezembro de 2026:** para o próximo trabalho visual, o usuário indicou o tema em rascunho **“Moldea ShapeWear - Chile 🇨🇱”** como alvo. Confirmar o ID e o estado desse rascunho na Shopify antes de implementar. Esta instrução prevalece sobre a orientação técnica registrada anteriormente de usar uma cópia do tema ativo.

O conector Shopify também foi conferido: loja `ShapeWear`, domínio `eqpici-ve.myshopify.com`, moeda BRL e fuso `America/Fortaleza`. O repositório remoto `origin` permanece `https://github.com/eabmatheus-hue/E-commerce-ShapeWear.git`, separado do projeto Sunset. Consulte `theme-shapewear/SHAPEWEAR-CHILE.md` para o histórico técnico e as pendências. Nenhum tema foi alterado ou publicado nesta atualização.
