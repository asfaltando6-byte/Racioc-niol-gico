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
- Estrutura conferida contra o index fornecido: sec-01 → sec-02 → sec-vsl → sec-14 → sec-16 → sec-15, mais rodapé sec-18.
- Browser QA: desktop e telas de 320 e 375 pixels sem rolagem horizontal; visualização das amostras, seleção da décima página, pausa e ampliação verificadas.
- Conteúdo e layout foram atualizados para o Kit RLM Prático. As 24 imagens originais permanecem inalteradas.
- Carrossel automático com pausa ao sair da tela, ocultar a aba, abrir ampliação ou preferir movimento reduzido. Ampliação com modos de ajuste à tela e detalhes, sem carregamento antecipado da imagem oculta.

## Limites

Esses resultados são medidas dos arquivos e verificações locais. Não representam uma medição de connect rate, Core Web Vitals reais ou conversões. Latência do visitante, navegador interno de anúncios, bloqueadores, hospedagem e carregamento da Meta também influenciam os resultados.

## Amostras atualizadas

Dez páginas adicionadas em WebP sem perdas, com comparação pixel a pixel contra os PNG aprovados. O PDF de amostras contém as mesmas dez páginas. As imagens do carrossel são solicitadas conforme a navegação, sem carregar todas na abertura da página.
