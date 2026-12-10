# Shapewear Chile — migração VANT para Horizon

Esta pasta usa o código oficial do Shopify Horizon como base e recebe as personalizações VANT. A migração está em andamento: não corresponde ainda à preservação integral de todos os comportamentos do tema original. Os arquivos globais proprietários do Prestige (theme.js, theme.css, vendor e shadow DOM) não foram incorporados à base.

- Loja de trabalho atual: `ShapeWear` — `eqpici-ve.myshopify.com`.
- Tema ativo confirmado pelo Shopify CLI: `E-commerce - ShapeWear - Chile`, ID `191678283859` (`live`).
- Tema não publicado disponível na loja: `Horizon`, ID `191678218323`; ainda não foi confirmado como cópia do tema ativo.
- CLI e conector Shopify estão autenticados na loja ShapeWear. Conferência do CLI: `shopify theme list --store eqpici-ve.myshopify.com`.
- O antigo rascunho `198697091438` em `usesunsetclub.myshopify.com` é apenas histórico e não deve ser usado como destino deste projeto.
- O remoto Git `origin` é `https://github.com/eabmatheus-hue/E-commerce-ShapeWear.git`, repositório separado do Sunset Club.
- A copy do tema está adaptada ao espanhol chileno e Natal no verão. Textos de avaliações ficam como `x`; números de vendas e claims sem comprovação foram removidos. Preços e políticas permanecem placeholders até validação comercial.
- O tema ativo é a referência atual. Antes de futuras alterações, crie ou selecione uma cópia não publicada dele; esta verificação não editou nem publicou tema algum.

## Implementado e conferido em 7 de dezembro de 2026

- Hero, faixas, benefícios, seções de identidade, qualidade, vídeos e FAQ personalizados portados.
- Vitrines com abas, rodapé, painel de preço e barra de oferta do carrinho reimplementados sobre Horizon.
- Cartão de preço escuro restaurado com preços e desconto percentual da variante, usando a atualização nativa Horizon. Campos de prazo, frete e parcelamento editáveis; nenhum parcelamento calculado com taxa presumida. Etapas visuais de 2, 5 e 8 peças do carrinho recriadas e desativáveis no editor; o total continua vindo da Shopify.
- Galeria, variantes, formulário de compra e carrinho nativos Horizon preservados.
- Doze templates de produtos específicos, comprovadamente idênticos ao padrão na origem, receberam a versão Horizon mantendo seus nomes. Templates de pré-venda e sem oferta exigem conversão separada.
- Corrigido o placeholder das vitrines vazias para não herdar o produto aberto. Checkout acelerado desativado no template para acompanhar a configuração original. Contador da faixa implementado com prazo real opcional, sem reinício por visita.
- Na prévia: troca para tamanho M, abertura/fechamento da tabela, adição dessa variante e remoção do item funcionaram. Carrinho de teste ficou vazio. Nenhuma compra foi concluída.
- Home conferida em desktop e viewport estreito; abas e controles do hero responderam. Nenhum erro de console observado nesses testes.
- Theme Check após as correções: dois erros de filtro `applicable_disclosures`, também presentes na base oficial usada, e 27 warnings. JavaScript próprio passou em `node --check`. Não é uma certificação de ausência de problemas.

## Pendências para concluir a preservação

- Conferir paridade do cabeçalho/menu, filtros de coleção, cartões de preço e níveis progressivos do carrinho.
- Migrar e validar templates de pré-venda, sem oferta e fluxos personalizados ainda não cobertos pelo template padrão. `page.kit-builder` foi identificado como herança ZAYA de joias, não como customização VANT; não foi importado para este projeto.
- Validar todos os scripts de oferta, contadores, popups e ações de kit; copiar um arquivo não comprova integração funcional.
- Coleções, menus e algumas imagens VANT referenciados não existem na loja Sunset. Não foram criados dados de backend. Algumas vitrines exibem placeholders e páginas nativas usam o catálogo da loja hospedeira.
- Revisar proveniência de cada componente antes de afirmar remoção integral de código licenciado. Prefixo VANT, isoladamente, não comprova autoria.
- O tema ativo recém-confirmado é a referência de continuidade na loja ShapeWear. O histórico Shopify e o repositório E-commerce-ShapeWear são separados de Sunset Club; não trate dados da loja antiga como dados comerciais da ShapeWear.

## Paleta aprovada

- Vermelho principal: `#B00020`
- Verde secundário: `#163C32`
- Branco suave: `#F5F5F7`
- Texto escuro: `#302326`
- Ouro suave: `#C8A15A`

O conteúdo comercial, imagens e produto ainda precisam ser substituídos por material autorizado da nova marca.


## Copy de Natal — 7 de dezembro de 2026

- Homepage, coleção e templates padrão e alternativos de produto sincronizados em espanhol chileno para o tema ativo `191678283859` da nova loja ShapeWear; a publicação foi feita pelo usuário e não foi alterada nesta verificação.
- Oferta sazonal apresentada como “Lleva 2 y paga 1”; preço, vigência e condições de desconto marcados para confirmação.
- Blocos de avaliações preservados com `xxxxxxxx`, conforme instrução. Métricas não verificadas, alegações de frete grátis e políticas herdadas foram removidas ou substituídas por placeholders.
- Guia de tallas antiga de camisetas foi substituída por aviso até validar medidas reais de shapewear.
- Paleta global ajustada para vermelho principal `#B00020`, verde secundário `#163C32`, branco suave `#F5F5F7`, texto `#302326` e ouro `#C8A15A`.
- A Shopify rejeitou cinco nomes de seção por excederem o limite de 25 caracteres; os rótulos foram encurtados e reenviados com sucesso.
- Preços exibidos pelo Shopify e catálogo seguem os dados da loja hospedeira; moeda CLP, produtos, descontos, idioma publicado, frete e políticas dependem de configuração comercial separada.


## Reconexão da loja — 7 de dezembro de 2026

- Shopify CLI autenticado na conta com acesso à ShapeWear; acesso validado ao tema ativo e ao rascunho Horizon.
- Conector Shopify trocado da conexão anterior para a loja `eqpici-ve.myshopify.com`; `store_info` confirmou nome e domínio.
- GitHub `origin` conferido no repositório independente `eabmatheus-hue/E-commerce-ShapeWear`.
- Os temas da Sunset Club não foram usados nem alterados neste procedimento.


## Atualização de direção — 10 de dezembro de 2026

O registro acima descreve o estado e as decisões técnicas documentadas em 7 de dezembro de 2026. A orientação mais recente do usuário é desenvolver o site da **Moldea** em uma direção leve, minimalista e mais próxima da experiência de produto da Shapermint, afastando-se da estética streetwear inspirada na VANT.

Para futuras alterações visuais, o tema indicado é o rascunho **“Moldea ShapeWear - Chile 🇨🇱”**, visto no admin da Shopify. Confirmar seu ID e estado antes de editar. Não alterar o tema publicado como parte desta orientação.

As cores vermelha, verde, dourada, branca e bege anotadas acima pertencem à campanha de Natal e não definem a identidade permanente da Moldea. A escolha de fontes, paleta de marca e composição visual continua em aberto.

A arquitetura funcional da PDP está documentada em [07-briefing-pdp-moldea.md](../07-briefing-pdp-moldea.md). O PDF correspondente define blocos, conteúdo e comportamento; deixa a composição visual detalhada para uma etapa posterior. Esta atualização registra a direção e não muda o código nem configurações Shopify.