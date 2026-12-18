# Fabio Higor | Portfólio

Landing page estática para apresentar a experiência profissional, projetos em produção e projetos pessoais em desenvolvimento.

## Conteúdo

- Apresentação e contato
- Projetos em destaque e resultados
- Trajetória profissional
- Tecnologias
- Currículos em PDF para download em português e inglês

## Publicação

- Repositório: <https://github.com/fhoalbino/portfolio>
- GitHub Pages: <https://fhoalbino.github.io/portfolio/>
- Sitemap: <https://fhoalbino.github.io/portfolio/sitemap.xml>

## Arquivos

- `index.html`: conteúdo e estrutura semântica.
- `style.css`: identidade visual, layout responsivo e estilos de impressão.
- `assets/fabio-higor.jpeg`: foto de perfil usada na apresentação.
- `favicon.svg`: monograma FH em papel claro e ferrugem.
- `output/pdf/Fabio_Higor_Curriculo_Full_Stack_PT_BR.pdf`: currículo em português.
- `output/pdf/Fabio_Higor_Resume_Full_Stack_EN.pdf`: resume in English.
- `scripts/generate_resumes.py`: fonte e geração dos currículos em português e inglês.
  Requer Python 3.10+, ReportLab e Arial no Windows.

O site usa HTML e CSS sem framework ou dependências externas.

## SEO e limites do GitHub Pages

- O site é estático e não tem etapa local de build. O GitHub Pages publica os arquivos da fonte configurada em Settings > Pages.
- `sitemap.xml` lista a URL canônica do portfólio. Ele pode ser enviado pelo Google Search Console.
- `robots.txt` precisa estar na raiz do host. Como este projeto é servido em `/portfolio/`, um arquivo neste repositório seria publicado em `/portfolio/robots.txt` e não controlaria o domínio. O arquivo reconhecido precisa estar em `https://fhoalbino.github.io/robots.txt`, fora deste projeto.
- O GitHub Pages não oferece configuração de headers HTTP personalizados. A CSP e a Referrer-Policy deste site são aplicadas por metatags, mas não aparecem como headers de resposta.
- A CSP por metatag controla os recursos carregados pela página. A diretiva `frame-ancestors` não funciona por metatag, e `X-Frame-Options` e `X-Content-Type-Options` não podem ser configurados dessa forma. Essas proteções exigem suporte a headers HTTP no servidor ou em um proxy.

Referências: [limitação de headers do GitHub Pages](https://github.com/orgs/community/discussions/54257), [local e escopo do robots.txt](https://developers.google.com/crawling/docs/robots-txt/create-robots-txt), [limite de frame-ancestors em metatag](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Security-Policy/frame-ancestors), [sitemaps](https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap).
