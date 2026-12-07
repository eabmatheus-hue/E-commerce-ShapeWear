# Shapewear Chile — migração VANT para Horizon

Esta pasta usa o código oficial do Shopify Horizon como base e recebe as personalizações VANT. A migração está em andamento: não corresponde ainda à preservação integral de todos os comportamentos do tema original. Os arquivos globais proprietários do Prestige (theme.js, theme.css, vendor e shadow DOM) não foram incorporados à base.

- Destino remoto: tema não publicado `Rascunho - Shapewear Chile — Horizon limpo`.
- Loja: `usesunsetclub.myshopify.com`.
- Tema remoto: `198697091438`.
- O tema ativo e o rascunho antigo não são alterados por este checkout.
- A copy das páginas principais foi adaptada para espanhol chileno e Natal no verão, com a paleta aprovada. Os textos de avaliações ficam como `xxxxxxxx`; números de vendas e claims sem comprovação foram removidos. Preços e políticas permanecem placeholders até validação comercial.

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
- A implementação atual está local e no rascunho Shopify. O registro desta etapa é separado no repositório E-commerce-ShapeWear; código e mídia da migração ainda aguardam revisão de proveniência antes da sincronização integral ao repositório público.

## Paleta aprovada

- Bege cálido: `#F5EBDD`
- Texto escuro: `#302326`
- Vermelho natalino: `#B00020`
- Verde bosque: `#163C32`
- Ouro suave: `#C8A15A`
- Rosa queimado de apoio: `#B9787D`

O conteúdo comercial, imagens e produto ainda precisam ser substituídos por material autorizado da nova marca.


## Copy de Natal — 7 de dezembro de 2026

- Homepage, coleção e templates padrão e alternativos de produto sincronizados em espanhol chileno para o tema rascunho `198697091438`; tema permanece não publicado.
- Oferta sazonal apresentada como “Lleva 2 y paga 1”; preço, vigência e condições de desconto marcados para confirmação.
- Blocos de avaliações preservados com `xxxxxxxx`, conforme instrução. Métricas não verificadas, alegações de frete grátis e políticas herdadas foram removidas ou substituídas por placeholders.
- Guia de tallas antiga de camisetas foi substituída por aviso até validar medidas reais de shapewear.
- Paleta global do Horizon ajustada para bege `#F5EBDD`, texto `#302326`, vermelho `#B00020`, verde `#163C32` e dourado `#C8A15A`.
- A Shopify rejeitou cinco nomes de seção por excederem o limite de 25 caracteres; os rótulos foram encurtados e reenviados com sucesso.
- Preços exibidos pelo Shopify e catálogo seguem os dados da loja hospedeira; moeda CLP, produtos, descontos, idioma publicado, frete e políticas dependem de configuração comercial separada.
