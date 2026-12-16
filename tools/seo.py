#!/usr/bin/env python3
"""Gera o bloco de SEO de cada pagina (titulo, descricao, canonical, robots,
Open Graph, Twitter, JSON-LD) e o sitemap.xml. Pode rodar quantas vezes quiser.

    python3 tools/seo.py

Para LANCAR o site: troque DOMINIO pelo dominio final, mude LANCADO para True
e rode de novo. Depois atualize a linha Sitemap do robots.txt (o script faz)."""
import glob, html, json, os, re, subprocess

DOMINIO = 'https://jozzi.vercel.app'
LANCADO = False   # False = todas as paginas com noindex (endereco de teste)

os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
CAPA = DOMINIO + '/assets/img/og-capa.jpg'
NEGOCIO = DOMINIO + '/#negocio'

FIXAS = {
 'index.html': ('Agência de Marketing de Moda em Curitiba | Jozzi',
   'Agência de marketing com foco em moda em Curitiba: social media, conteúdo, branding, styling, tráfego pago e sites. Criamos para todo o Brasil.'),
 'projetos.html': ('Projetos de marketing e moda em Curitiba | Jozzi',
   'Conheça os projetos da Jozzi Creative Lab: marcas que chegaram com um objetivo e saíram com um posicionamento, e o portfólio de styling.'),
 'styling.html': ('Styling e produção de moda em Curitiba | Jozzi',
   'Portfólio de styling, produção de moda e direção criativa da Jozzi Creative Lab, em Curitiba: projetos autorais e para marcas.'),
 'privacidade.html': ('Privacidade e LGPD | Jozzi Creative Lab',
   'Como a Jozzi Creative Lab trata dados pessoais neste site, de acordo com a Lei Geral de Proteção de Dados (LGPD).'),
 'projetos/collab.html': ('Collab Brechós: comunicação de moda circular | Jozzi',
   'Como a Jozzi criou a identidade e o plano de comunicação que posicionaram o Collab como o maior encontro de brechós de Curitiba.'),
 'projetos/claudia-choma.html': ('Claudia Choma: marca e conteúdo para nutricionista | Jozzi',
   'Identidade de marca, plano de conteúdos e site profissional para Claudia Choma, nutricionista materno-infantil com mais de 33 anos de carreira.'),
 'projetos/descomplica-pericias.html': ('Descomplica Perícias: marketing para advocacia | Jozzi',
   'Identidade, blog, styling, plano de postagens e tráfego pago para o Descomplica Perícias, escritório focado em perícias e direito médico.'),
 'projetos/shop-carol.html': ('Shop Carol: social media para brechó premium | Jozzi',
   'Styling, produção de moda, direção criativa e conteúdo para o Instagram da Shop Carol, curadoria secondhand premium de Curitiba.'),
 'projetos/widepine-cafes.html': ('Widepine Cafés: web development e copywriting | Jozzi',
   'Banners mais dinâmicos, ferramentas de acesso otimizadas e novo copywriting para o site da Widepine Cafés.'),
}

def ler(f): return open(f, encoding='utf-8').read()
def texto(t): return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', t))).strip()
def cortar(t, n=155):
    if len(t) <= n: return t
    frase = t[:n+1].rfind('. ')
    if frase > 80: return t[:frase+1]
    return t[:t[:n-1].rfind(' ')].rstrip(',;:') + '…'

def url(f): return DOMINIO + '/' + ('' if f == 'index.html' else f)

def dados(f, s):
    """titulo, descricao, nome, indexavel"""
    m = re.search(r'<h1[^>]*>(.*?)</h1>', re.sub(r'<!--.*?-->', '', s, flags=re.S), re.S)
    nome = texto(m.group(1)) if m else 'Jozzi'
    if f in FIXAS: return (*FIXAS[f], nome, True)
    corpo = re.search(r'<div class="caso__corpo">(.*?)</div>', s, re.S)
    corpo = re.sub(r'<!--.*?-->', '', corpo.group(1), flags=re.S) if corpo else ''
    paras = texto(' '.join(re.findall(r'<p[^>]*>(.*?)</p>', corpo, re.S)))
    tags = re.search(r'<ul class="serv__tags[^"]*"[^>]*>(.*?)</ul>', s, re.S)
    tags = [texto(t) for t in re.findall(r'<li>(.*?)</li>', tags.group(1))] if tags else []
    if not paras or 'a fornecer' in paras.lower():
        return (f'{nome}: styling | Jozzi Creative Lab',
                f'{nome}: projeto de styling da Jozzi Creative Lab, agência de Curitiba.', nome, False)
    tags = [t for t in tags if 'fornecer' not in t] or ['styling']
    return (f'{nome}: {", ".join(tags[:2])} | Jozzi', cortar(paras), nome, True)

def negocio(idx):
    servicos = [texto(x) for x in re.findall(r'class="serv__nome"[^>]*>(.*?)</(?:a|button)>', idx, re.S)]
    servicos = servicos or ['Social Media','Captação de Conteúdos','Branding','Styling','Tráfego Pago','Web Development']
    return {
     '@type': 'ProfessionalService', '@id': NEGOCIO, 'name': 'Jozzi Creative Lab', 'alternateName': 'Jozzi',
     'url': DOMINIO + '/', 'image': CAPA, 'logo': DOMINIO + '/assets/img/favicon-512.png',
     'description': FIXAS['index.html'][1],
     'telephone': '+55-41-99169-2374', 'email': 'contato@jozzicreative.com.br',
     'address': {'@type': 'PostalAddress', 'streetAddress': 'Av. João Gualberto, 1342, Urban Office, sala 1912',
                 'addressLocality': 'Curitiba', 'addressRegion': 'PR', 'addressCountry': 'BR'},
     'geo': {'@type': 'GeoCoordinates', 'latitude': -25.4162, 'longitude': -49.2613},
     'areaServed': [{'@type': 'City', 'name': 'Curitiba'}, {'@type': 'Country', 'name': 'Brasil'}],
     'founder': {'@type': 'Person', 'name': 'Letícia Cruz', 'jobTitle': 'Fundadora e diretora criativa'},
     'sameAs': ['https://www.instagram.com/jozzicreative'],
     'hasOfferCatalog': {'@type': 'OfferCatalog', 'name': 'Serviços', 'itemListElement': [
        {'@type': 'Offer', 'itemOffered': {'@type': 'Service', 'name': n, 'provider': {'@id': NEGOCIO}}} for n in servicos]},
    }

def grafo(f, titulo, desc, nome, idx):
    u = url(f)
    pagina = {'@type': 'CollectionPage' if f in ('projetos.html', 'styling.html') else 'WebPage',
              '@id': u + '#pagina', 'url': u, 'name': titulo, 'description': desc, 'inLanguage': 'pt-BR',
              'isPartOf': {'@id': DOMINIO + '/#site'}, 'about': {'@id': NEGOCIO}}
    site = {'@type': 'WebSite', '@id': DOMINIO + '/#site', 'url': DOMINIO + '/', 'name': 'Jozzi Creative Lab',
            'inLanguage': 'pt-BR', 'publisher': {'@id': NEGOCIO}}
    g = [negocio(idx), site, pagina]
    if f != 'index.html':
        trilha = [('Início', url('index.html'))]
        if f.startswith('projetos/'): trilha.append(('Projetos', url('projetos.html')))
        if f.startswith('styling/'): trilha.append(('Styling', url('styling.html')))
        trilha.append((nome, u))
        pagina['breadcrumb'] = {'@id': u + '#trilha'}
        g.append({'@type': 'BreadcrumbList', '@id': u + '#trilha', 'itemListElement': [
            {'@type': 'ListItem', 'position': i + 1, 'name': n, 'item': x} for i, (n, x) in enumerate(trilha)]})
    return {'@context': 'https://schema.org', '@graph': g}

paginas = ['index.html', 'projetos.html', 'styling.html', 'privacidade.html'] + sorted(glob.glob('projetos/*.html') + glob.glob('styling/*.html'))
idx = ler('index.html')
mapa, titulos = [], {}
for f in paginas:
    s = ler(f)
    titulo, desc, nome, ok = dados(f, s)
    titulos.setdefault(titulo, []).append(f)
    s = re.sub(r'\n?<!-- seo:ini -->.*?<!-- seo:fim -->', '', s, flags=re.S)
    cab, resto = s.split('</head>', 1)
    cab = re.sub(r'<!-- Capa do link.*?-->\n?', '', cab, flags=re.S)
    cab = re.sub(r'[ \t]*<meta\s+(?:name="(?:description|robots|twitter:[^"]*)"|property="og:[^"]*")[^>]*>\n?', '', cab)
    cab = re.sub(r'[ \t]*<link rel="canonical"[^>]*>\n?', '', cab)
    robots = 'noindex' if not LANCADO else ('index,follow,max-image-preview:large' if ok else 'noindex,follow')
    e = lambda t: html.escape(t, quote=True)
    og_t = 'Jozzi — We create for you' if f == 'index.html' else titulo
    og_d = 'O laboratório de marketing e comunicação que transforma a sua marca para o mundo real.' if f == 'index.html' else desc
    bloco = '\n'.join(['<!-- seo:ini -->',
      f'<meta name="description" content="{e(desc)}">',
      f'<meta name="robots" content="{robots}">',
      f'<link rel="canonical" href="{url(f)}">',
      '<meta property="og:type" content="website">', '<meta property="og:locale" content="pt_BR">',
      '<meta property="og:site_name" content="Jozzi">',
      f'<meta property="og:title" content="{e(og_t)}">', f'<meta property="og:description" content="{e(og_d)}">',
      f'<meta property="og:url" content="{url(f)}">', f'<meta property="og:image" content="{CAPA}">',
      '<meta property="og:image:type" content="image/jpeg">', '<meta property="og:image:width" content="1200">',
      '<meta property="og:image:height" content="630">',
      '<meta property="og:image:alt" content="Jozzi Creative Lab — We create for you.">',
      '<meta name="twitter:card" content="summary_large_image">', f'<meta name="twitter:title" content="{e(og_t)}">',
      f'<meta name="twitter:description" content="{e(og_d)}">', f'<meta name="twitter:image" content="{CAPA}">',
      '<script type="application/ld+json">' + json.dumps(grafo(f, titulo, desc, nome, idx), ensure_ascii=False).replace('<', '\\u003c') + '</script>',
      '<!-- seo:fim -->'])
    cab = re.sub(r'<title>.*?</title>', lambda m: f'<title>{e(titulo)}</title>\n{bloco}', cab, count=1, flags=re.S)
    # textos alternativos das galerias: um por foto, sem repetir
    n = [0]
    def alt(m):
        n[0] += 1
        return f'alt="{m.group(1)} &mdash; styling, foto {n[0]}"'
    resto = re.sub(r'alt="([^"]*?) &mdash; (?:foto de moda|styling, foto \d+)"', alt, resto)
    open(f, 'w', encoding='utf-8').write(cab + '</head>' + resto)
    if ok:
        data = subprocess.run(['git', 'log', '-1', '--format=%cs', '--', f], capture_output=True, text=True).stdout.strip()
        mapa.append(f'  <url><loc>{url(f)}</loc>' + (f'<lastmod>{data}</lastmod>' if data else '') + '</url>')

open('sitemap.xml', 'w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + '\n'.join(mapa) + '\n</urlset>\n')
open('robots.txt', 'w').write(f'User-agent: *\nAllow: /\n\nSitemap: {DOMINIO}/sitemap.xml\n')
dup = {t: v for t, v in titulos.items() if len(v) > 1}
print(len(paginas), 'paginas,', len(mapa), 'no sitemap, titulos repetidos:', dup or 'nenhum')
