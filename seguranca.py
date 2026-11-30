"""Protecções do blog noticias.semwhere.

- limpar_html(): limpa o HTML gerado a partir do Markdown dos artigos. Só deixa passar etiquetas e
  atributos de texto (parágrafos, títulos, listas, tabelas, links, imagens) e retira scripts,
  iframes, formulários, atributos como onclick/style e links perigosos (javascript:, data:...).
  Assim, mesmo que alguém consiga pôr código num artigo do Notion, ele não chega ao site.
- url_fonte_segura(): aceita nas fontes só links http:// ou https:// com domínio.
Só usa a biblioteca padrão do Python.
"""
import html
from html.parser import HTMLParser
from urllib.parse import urlparse

TAGS = {
    "p", "br", "hr", "h2", "h3", "h4", "h5", "h6", "strong", "b", "em", "i", "u", "s", "del", "ins",
    "mark", "small", "code", "pre", "kbd", "blockquote", "ul", "ol", "li", "dl", "dt", "dd", "a",
    "img", "figure", "figcaption", "table", "thead", "tbody", "tfoot", "tr", "th", "td", "sup", "sub",
    "abbr", "span", "div",
}
VAZIAS = {"br", "hr", "img"}
# Etiquetas que saem com todo o conteúdo que têm dentro.
DESCARTAR = {
    "script", "style", "iframe", "frame", "frameset", "object", "embed", "applet", "noscript",
    "template", "svg", "math", "form", "input", "button", "select", "textarea", "option", "link",
    "meta", "base", "title", "head", "audio", "video", "source", "track", "canvas", "dialog",
}
COMUNS = {"id", "class", "title"}
ATRIBUTOS = {
    "a": {"href"},
    "img": {"src", "alt", "width", "height"},
    "th": {"colspan", "rowspan", "align"},
    "td": {"colspan", "rowspan", "align"},
    "ol": {"start"},
}
ESQUEMAS = {"http", "https", "mailto"}


def _sem_controlo(url):
    return "".join(c for c in url if c > " " and c != "\x7f")


def link_seguro(url):
    """Devolve o link se for http(s), mailto ou relativo (ex.: ../dicas/, #nota); senão None."""
    if url is None:
        return None
    limpo = _sem_controlo(url)
    esquema = urlparse(limpo).scheme.lower()
    if esquema and esquema not in ESQUEMAS:
        return None
    if not esquema and ":" in limpo.split("/", 1)[0].split("?", 1)[0].split("#", 1)[0]:
        return None  # algo como "javascript&colon;..." que o urlparse não reconheceu
    return url.strip()


def url_fonte_segura(url):
    """True se o link da fonte for http:// ou https:// e tiver domínio."""
    if not isinstance(url, str):
        return False
    p = urlparse(_sem_controlo(url))
    return p.scheme.lower() in ("http", "https") and bool(p.netloc)


class _Limpador(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.out = []
        self.abertas = []
        self.saltar = 0

    def _abrir(self, tag, attrs, fechar_ja=False):
        if tag in DESCARTAR:
            if not fechar_ja and tag not in VAZIAS:
                self.saltar += 1
            return
        if self.saltar or tag not in TAGS:
            return
        permitidos = COMUNS | ATRIBUTOS.get(tag, set())
        partes = [tag]
        externo = False
        for nome, valor in attrs:
            nome = (nome or "").lower()
            if nome not in permitidos or valor is None:
                continue
            if nome in ("href", "src"):
                valor = link_seguro(valor)
                if valor is None:
                    continue
                if nome == "src" and urlparse(_sem_controlo(valor)).scheme.lower() == "mailto":
                    continue
                if nome == "href" and urlparse(_sem_controlo(valor)).scheme.lower() in ("http", "https"):
                    externo = True
            partes.append(f'{nome}="{html.escape(valor, quote=True)}"')
        if tag == "a" and externo:
            partes.append('rel="noopener noreferrer"')
        if tag == "img":
            partes.append('loading="lazy"')
        self.out.append("<" + " ".join(partes) + ">")
        if tag not in VAZIAS:
            if fechar_ja:
                self.out.append(f"</{tag}>")
            else:
                self.abertas.append(tag)

    def handle_starttag(self, tag, attrs):
        self._abrir(tag, attrs)

    def handle_startendtag(self, tag, attrs):
        self._abrir(tag, attrs, fechar_ja=True)

    def handle_endtag(self, tag):
        if tag in DESCARTAR:
            if self.saltar and tag not in VAZIAS:
                self.saltar -= 1
            return
        if self.saltar or tag not in TAGS or tag in VAZIAS or tag not in self.abertas:
            return
        while self.abertas:
            t = self.abertas.pop()
            self.out.append(f"</{t}>")
            if t == tag:
                break

    def handle_data(self, data):
        if not self.saltar:
            self.out.append(html.escape(data, quote=False))

    def resultado(self):
        self.close()
        while self.abertas:
            self.out.append(f"</{self.abertas.pop()}>")
        return "".join(self.out)


def limpar_html(texto):
    """Limpa o HTML de um artigo (ver a descrição no topo do ficheiro)."""
    p = _Limpador()
    p.feed(texto or "")
    return p.resultado()
