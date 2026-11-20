# Verificação de desempenho

## Mudanças medidas nos arquivos

| Item | Antes | Depois |
| --- | ---: | ---: |
| Seis fontes Montserrat | 508,308 bytes | 87,968 bytes |
| Imagens alteradas | 0 | 0 |
| Requisições externas síncronas que bloqueiam o HTML (CSS e bootstrap local do pixel) | 2 | 0 |

As fontes ficaram **82.7% menores**. Os desenhos e medidas de 197 caracteres por peso foram comparados com as fontes completas antes da conversão.

As 24 imagens originais foram preservadas byte a byte. Os hashes estão em `image-integrity.json`; o build verifica todas as cópias publicadas.

## Validação funcional e visual

- Build estático e verificação de todos os arquivos referenciados.
- PageView único, mesmo se o bootstrap executar duas vezes; mesmo ID de pixel e configuração manual.
- Checkout original da Wiapy preservado.
- Comparação no navegador: textos, altura da primeira seção, altura da headline, largura do mockup e alturas de todas as seções idênticas antes e depois.
- O carrossel e a ampliação são mantidos, com imagem ampliada carregada sob demanda.

## Limites

Esses resultados são medidas dos arquivos e verificações locais. Não representam uma medição de connect rate, Core Web Vitals reais ou conversões. Latência do visitante, navegador interno de anúncios, bloqueadores, hospedagem e carregamento da Meta também influenciam os resultados.
