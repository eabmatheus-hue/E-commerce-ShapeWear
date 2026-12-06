# Arquitetura do e-commerce

## Páginas do MVP

1. Home/landing de campanha.
2. Página de produto principal.
3. Guia de medidas.
4. Envio, trocas e devoluções.
5. FAQ.
6. Contato/atendimento.
7. Políticas legais e privacidade.

## Primeira dobra

- Foto ou vídeo autorizado mostrando o caimento real.
- Nome do produto e benefício principal sem claim médico.
- Preço em CLP, parcelamento quando confirmado, e condição da oferta.
- Prazo estimado por região ou aviso de confirmação no checkout.
- CTA claro.

## PDP

- Galeria mobile-first.
- Variantes de cor e tamanho.
- Tabela de medidas com instrução de medição.
- Materiais, composição, cuidados e transparência sobre origem.
- Demonstração de ajuste sem edição enganosa.
- Frete e prazo.
- Trocas/devoluções.
- FAQ.
- Reviews somente com origem e autorização.

## Design system inicial

- Identidade própria da marca chilena; não reutilizar visual VANT/Red Beach/Sunset.
- Base leve e premium, com contraste alto e CTA de destaque.
- Animação curta e funcional, respeitando `prefers-reduced-motion`.
- CSS próprio; GSAP/Swiper apenas quando reduzirem tempo ou melhorarem a experiência.
- Sem 3D/WebGL no MVP antes de validar velocidade e conversão mobile.

## Operação Shopify

Preservar variantes, formulário de compra, carrinho, checkout, descontos e cálculo de frete nativos. Não criar um segundo controlador de compra que possa divergir dos dados da Shopify.
