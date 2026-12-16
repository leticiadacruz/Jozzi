# Relatório de SEO — Jozzi Creative Lab (16/12/2026)

## A. Diagnóstico inicial
**Fortes:** site estático e leve no primeiro carregamento, HTML semântico, um H1 por página, fontes com preload, imagens AVIF com largura/altura, vídeos com `preload="none"`, cabeçalhos de segurança, nenhum link interno quebrado.
**Problemas:** nenhuma página com canonical ou dados estruturados; descrições cortadas no meio da palavra ou genéricas; título da home sem serviço nem cidade; páginas internas sem imagem de compartilhamento; textos alternativos iguais em até 12 fotos; poucos links entre páginas internas; todo o site em `noindex`.
**Conteúdo fraco:** `styling/a-tec`, `maysa`, `new-again`, `old-money` sem texto; páginas de `projetos/` com "Foto 1, 2, 3" no lugar de fotos; Murilo sem cargo e biografia.

## B. Implementado
- `tools/seo.py`: gera título, descrição, canonical, robots, Open Graph, Twitter Card, JSON-LD, sitemap e robots.txt. Rodar de novo sempre que mudar o texto de uma página.
- Dados estruturados: ProfessionalService (endereço, telefone, e-mail, área atendida, serviços), WebSite, WebPage/CollectionPage, BreadcrumbList. Sem FAQ, avaliações, CEP ou horário: não há informação verdadeira para eles.
- Sitemap com 28 URLs (as 4 páginas sem texto ficam fora e terão `noindex` mesmo após o lançamento).
- Rodapé das páginas internas: Início, Projetos, Styling e "Próximo".
- Textos alternativos numerados ("Cliente — styling, foto N"). Descrever cada foto pelo conteúdo ainda é um trabalho manual.
- Banner da home com prioridade de carregamento; cache longo para fontes, imagens e vídeos; `/index.html` redireciona para `/`.
- Proteção contra um erro de JavaScript no efeito da abertura.

## Palavras-chave
| Página | Principal | Secundárias / cauda longa | Intenção |
|---|---|---|---|
| Home | agência de marketing de moda em Curitiba | social media para marcas de moda, branding, tráfego pago, sites | contratar |
| /projetos | projetos de marketing de moda | cases de agência em Curitiba | avaliar |
| /styling | styling e produção de moda em Curitiba | direção criativa, stylist para marcas, editorial | contratar/avaliar |
| Collab | comunicação para evento de brechó | moda circular em Curitiba | prova |
| Claudia Choma | marketing para nutricionista | identidade e site para profissional de saúde | prova |
| Descomplica Perícias | marketing para advocacia | conteúdo jurídico, perícias e direito médico | prova |
| Shop Carol | social media para brechó | secondhand premium Curitiba | prova |
| Widepine Cafés | web development e copywriting | site de marca de café | prova |
| styling/cliente | nome da marca + styling | produção de moda | marca |
| Privacidade | (marca) | LGPD | informativa |

As palavras-chave foram definidas a partir do conteúdo do site. Não há dados de volume de busca nem de posição.

## C. Validação
Não há build (site estático). Conferido por script: JSON-LD válido, um canonical por página, sem título/descrição/canonical repetidos, um H1 por página, sitemap consistente, zero links internos quebrados, hash do CSP intacto. No navegador em 375 px: home e uma página de styling sem rolagem lateral.
**Não medido:** LCP, INP, CLS, Lighthouse, links externos, teste de resultados avançados do Google, redirecionamento e cache (só valem na Vercel).

## D. Scorecard (estimativa qualitativa, não é medição)
| Área | Nota |
|---|---|
| Technical SEO | 85 |
| On-page | 80 |
| Semantic | 70 |
| Local | 70 |
| Performance (sem medição) | 70 |
| Dados estruturados | 85 |
| Indexabilidade | 10 hoje (noindex) · 90 após lançar |
| Mobile | 80 |

## E. O que depende de você
1. **Domínio final** e decisão de lançar: em `tools/seo.py`, mudar `DOMINIO` e `LANCADO = True`, rodar, e atualizar o que restar de `jozzi.vercel.app`.
2. **Google Search Console** e **Bing Webmaster**: criar a propriedade, enviar o código de verificação (ou verificar por DNS) e enviar o sitemap.
3. **Google Analytics 4**: ID `G-…`. Exige liberar o domínio no CSP (`vercel.json`) e aviso de cookies; atualizar a política de privacidade.
4. **Google Business Profile**: criar ou reivindicar o perfil com o mesmo nome, endereço e telefone; mandar CEP e horário de atendimento.
5. Textos das 4 páginas de styling vazias, fotos dos 5 cases, cargo e bio do Murilo, link do TikTok.
6. Depois do lançamento: medir no PageSpeed Insights e acompanhar o Search Console. Oportunidades de conteúdo: uma página por serviço (styling e social media primeiro) e textos de bastidor dos projetos.

Internacionalização: não se aplica (só português).
