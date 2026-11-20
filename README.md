# Raciocínio Lógico Visual

Projeto completo da landing page em português: apresentação do kit, amostras em carrossel automático com ampliação, entrega digital, três bônus, oferta e perguntas frequentes. Layout responsivo em Montserrat. Página estática, sem dependências de servidor.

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
| `src/styles.css` | Estilos originais e responsividade |
| `src/app.js` | Carrossel, gestos, teclado e ampliação |
| `src/pageview.js` | Inicialização do Meta Pixel e PageView |
| `public/assets/` | Imagens originais, amostra PDF, fontes e licença |
| `source-fonts/` | Fontes TTF completas usadas pelos geradores |
| `scripts/build.mjs` | Build com minificação, CSS inline e nomes com hash |
| `scripts/verify.mjs` | Verificação de integridade, links, pixel e configuração |
| `scripts/optimize-fonts.py` | Regeneração opcional dos subconjuntos WOFF2 |
| `make_ebook_samples.py` | Geração opcional das seis páginas de amostra |
| `make_assets.py` | Gerador dos primeiros mapas vetoriais, mantido como fonte |

Edite `src/` ou `public/` e execute o build novamente. Os nomes dos arquivos publicados recebem um hash de conteúdo para permitir cache longo sem manter versões antigas após uma alteração.

Os geradores Python são opcionais e não participam da hospedagem. Para usá-los, instale `requirements.txt`. O PDF incluído é uma amostra de seis páginas; não é o entregável comercial completo de 30 mapas. A entrega ao comprador deve ser configurada na plataforma de vendas.

## Integrações

- Checkout: `https://pay.wiapy.com/6b006e8e1d7e7de75cf781b1`.
- Meta Pixel: `1460916306180181`, somente **PageView**.
- O pixel é iniciado uma vez por carregamento, com configuração automática e eventos de histórico desativados. Não há eventos de clique, Lead, InitiateCheckout ou Purchase implementados.
- Não há notificações simuladas de compradores.

## Desempenho e preservação visual

- Todas as imagens publicadas são cópias byte a byte das originais. Não houve recompressão, redimensionamento ou alteração dos desenhos.
- Montserrat convertida para subconjuntos WOFF2, preservando os contornos e medidas dos caracteres usados no site.
- CSS minificado e incluído no HTML para evitar uma requisição bloqueante.
- Bootstrap do PageView inline; biblioteca externa da Meta continua assíncrona.
- Mockup principal pré-carregado com prioridade alta; imagens abaixo da primeira seção mantêm carregamento tardio e prioridade baixa.
- Imagem da ampliação carregada apenas quando o visitante abre a página.
- Assets com nomes por hash e cache de um ano na Vercel; HTML deve ser revalidado.

Veja `PERFORMANCE.md` para os resultados verificáveis. O connect rate real depende do tráfego, rede e navegador; não foi medido nem é garantido pelo código.
