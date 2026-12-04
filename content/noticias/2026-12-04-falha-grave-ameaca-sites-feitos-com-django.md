---
titulo: Falha grave no Django ameaça sites e apps em todo o mundo
resumo: O Django, usado para construir muitos sites e aplicações, corrigiu uma falha (Django4Shell) que permite a hackers dar ordens ao servidor. Os detalhes de um ataque de demonstração já são públicos.
data: 2026-12-04
nivel: ALTO
tema: ciberseguranca
ilustracao: cadeia
caixa: O QUE FAZER
acao: Quem gere sites ou aplicações feitas em Django deve instalar já a correcção. Quem só visita esses sites não precisa de fazer nada.
fontes:
  - nome: "SecurityWeek: Django Patches 'Django4Shell' Flaw Leading to RCE"
    url: https://www.securityweek.com/django-patches-django4shell-flaw-leading-to-rce/
---

Os responsáveis pelo Django, uma das ferramentas mais usadas para construir sites e aplicações, corrigiram uma falha grave a que os investigadores chamaram Django4Shell. Segundo a SecurityWeek, a falha pode permitir que um atacante execute comandos à distância no servidor onde o site está instalado. Como os detalhes de um ataque de demonstração já foram publicados, o conselho é actualizar de imediato.

## O que se passa

O Django é uma estrutura de programação em Python, gratuita e de código aberto, usada por empresas, universidades, governos e pequenos negócios para criar sites e serviços online. Os programadores usam-no como base, em vez de escreverem tudo de raiz.

Uma falha que permite executar comandos à distância (RCE, na sigla em inglês) é das mais perigosas: quem a aproveita pode, em teoria, controlar o servidor, ler dados guardados, alterar páginas ou instalar programas maliciosos. É como se alguém de fora conseguisse dar ordens ao computador que guarda o site.

## Quem está em risco

O risco é para os sites e aplicações construídos com versões do Django que ainda não receberam a correcção. A publicação de um ataque de demonstração (uma prova de conceito) aumenta o perigo, porque facilita o trabalho a quem quer atacar: em casos anteriores, as tentativas de ataque começaram poucos dias depois de os detalhes se tornarem públicos.

Até agora, a SecurityWeek não refere ataques confirmados a aproveitar esta falha.

## E em Angola?

Há empresas, startups e instituições angolanas que usam Django nos seus sites e sistemas internos. As equipas técnicas e os prestadores de serviços que gerem esses sites devem confirmar a versão em uso e instalar a correcção publicada pelo projecto. Para o utilizador comum, que apenas visita estes sites, não há nada a fazer.
