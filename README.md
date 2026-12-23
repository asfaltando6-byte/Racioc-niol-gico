# Raciocínio Lógico Visual

Landing page do Kit RLM Prático, adaptada à estrutura do index fornecido: hero, carrossel com oito amostras, demonstração de páginas, método de estudo, lista da oferta e garantia. As seis seções foram reordenadas conforme solicitado: prévia após a hero e método imediatamente antes da oferta. Layout responsivo em Montserrat, sem dependências de servidor.

## Executar e gerar

Requer Node.js 20 ou superior.

```bash
npm ci
npm run build
npm run check
```

O resultado pronto para hospedagem está em `dist/`. Ele também está incluído no repositório.

## Hospedar na Vercel

Importe este repositório com a raiz do projeto na pasta principal. O arquivo `vercel.json` já define:

- Framework: **Other** (`null`).
- Instalação: `npm ci`.
- Build: `npm run build`.
- Diretório publicado: `dist`.

Não são necessárias variáveis de ambiente para a página. A Vercel publica apenas `dist/`. Os arquivos de origem, fontes completas e geradores Python ficam fora do diretório publicado.

## Editar

| Pasta ou arquivo | Finalidade |
| --- | --- |
| `src/index.html` | Conteúdo e estrutura da página |
| `src/styles.css` | Estilos do template fornecido e responsividade |
| `src/app.js` | Carrossel horizontal automático e ampliação das miniaturas |
| `src/pageview.js` | Inicialização do Meta Pixel e PageView |
| `public/assets/` | Imagens originais, amostra PDF, fontes e licença |
| `source-fonts/` | Fontes TTF completas usadas pelos geradores |
| `scripts/build.mjs` | Build com minificação, CSS inline e nomes com hash |
| `scripts/verify.mjs` | Verificação de integridade, links, pixel e configuração |
| `scripts/optimize-fonts.py` | Regeneração opcional dos subconjuntos WOFF2 |
| `make_ebook_samples.py` | Gerador legado das seis amostras iniciais |
| `make_assets.py` | Gerador dos primeiros mapas vetoriais, mantido como fonte |

Edite `src/` ou `public/` e execute o build novamente. Os nomes dos arquivos publicados recebem um hash de conteúdo para permitir cache longo sem manter versões antigas após uma alteração.

Os geradores Python são opcionais e não participam da hospedagem. Para usá-los, instale `requirements.txt`. O PDF incluído é uma amostra de dez páginas; não é o entregável comercial completo de 100 mapas e questões guiadas. A oferta reúne fichas de consulta, método Identificado → Aplicado, treino, gabarito e tracker; os arquivos finais desses blocos não são gerados pela landing page. A entrega ao comprador deve ser configurada na plataforma de vendas.

## Integrações

- Checkout: `https://pay.wiapy.com/6b006e8e1d7e7de75cf781b1`.
- Deu ROI assíncrono no head: `https://deuroi.com.br/utm/pxkh9yq5skh2j75hr386awxv.js`.
- Meta Pixel: `1460916306180181`, somente **PageView** no código próprio do site.
- Apenas o botão da oferta abre o checkout; os CTAs da hero e da garantia rolam para `#sec-16`.
- Não há outros rastreadores de terceiros no HTML, além de Deu ROI e Meta.
- O pixel é iniciado uma vez por carregamento, com configuração automática e eventos de histórico desativados. Não há eventos de clique, Lead, InitiateCheckout ou Purchase implementados.
- Preço anunciado: R$ 27,00, pagamento único.
- Oito imagens aprovadas aparecem em um carrossel horizontal automático, sem texto descritivo, setas, indicadores, botões ou CTA ao redor. A troca acontece a cada 11 segundos, com movimento de 2,4 segundos. As dez imagens originais e o PDF de dez páginas permanecem nos assets.
- Entrega informada: e-mail após confirmação do pagamento, com garantia de sete dias.
- Não há notificações simuladas de compradores, contagem regressiva ou desconto de referência fictício.

## Desempenho e preservação visual

- Todas as imagens publicadas são cópias byte a byte das originais. Não houve recompressão, redimensionamento ou alteração dos desenhos.
- Montserrat convertida para subconjuntos WOFF2, preservando os contornos e medidas dos caracteres usados no site.
- CSS minificado e incluído no HTML para evitar uma requisição bloqueante.
- Bootstrap do PageView inline; biblioteca externa da Meta continua assíncrona.
- Mockup principal pré-carregado com prioridade alta; imagens abaixo da primeira seção mantêm carregamento tardio e prioridade baixa.
- Imagem da ampliação carregada apenas quando o visitante abre a página.
- Assets com nomes por hash e cache de um ano na Vercel; HTML deve ser revalidado.

Veja `PERFORMANCE.md` para os resultados verificáveis. O connect rate real depende do tráfego, rede e navegador; não foi medido nem é garantido pelo código.
