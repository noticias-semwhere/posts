---
titulo: Falha escondida há 21 anos no Linux fura a barreira de protecção da rede
resumo: Uma falha grave no Linux, com 21 anos, deixa passar ataques pela firewall com dados de internet manipulados. As correcções já começaram a ser distribuídas.
data: 2026-12-04
nivel: ALTO
tema: ciberseguranca
ilustracao: firewall
caixa: O QUE FAZER
acao: Quem gere servidores e equipamentos com Linux deve instalar as actualizações do sistema assim que estiverem disponíveis. No telemóvel e no computador pessoal, basta aceitar as actualizações.
fontes:
  - nome: "The Hacker News: Critical 21-Year-Old Linux Kernel Flaw Lets Attackers Bypass Firewalls with Crafted IPv6 Packets"
    url: https://thehackernews.com/2026/12/critical-21-year-old-linux-kernel-flaw.html
---
Foi descoberta uma falha grave no núcleo do Linux, o sistema usado na maioria dos servidores da internet, em muitos routers e na base do Android. O erro existe há 21 anos e permite a um atacante passar pela barreira de protecção da rede (firewall) enviando dados de internet preparados de propósito. A notícia foi publicada pelo The Hacker News a 3 de Dezembro, que indica que as correcções já começaram a ser distribuídas, mas ainda não chegaram a todos os sistemas.

## O que se passa

A falha está no Netfilter, a parte do Linux que decide que ligações entram e quais são bloqueadas. É como o porteiro de um prédio. O problema surge com dados enviados pela versão mais recente do protocolo da internet (IPv6) e partidos em pedaços de uma forma especial: o porteiro não consegue juntar bem os pedaços e deixa passar o que devia travar.

## Quem está em risco

O risco maior é para empresas e instituições com servidores, equipamentos de rede ou sistemas industriais baseados em Linux que usam IPv6 e dependem da firewall do próprio sistema para se protegerem. Se a falha for usada, um atacante pode chegar a serviços que deviam estar fechados ao exterior. A notícia não refere ataques que já estejam a aproveitar esta falha.

## E em Angola?

Bancos, operadoras, empresas de alojamento de sites e serviços públicos usam servidores Linux em grande número, também em Angola. Por isso, é importante que as equipas técnicas acompanhem os avisos das distribuições que usam, como Ubuntu, Debian ou Red Hat, e instalem as correcções logo que saiam.

## O que fazer

Os administradores de sistemas devem actualizar o núcleo do Linux e reiniciar os equipamentos. O utilizador comum não precisa de fazer nada de especial: basta manter as actualizações automáticas ligadas no telemóvel, no computador e no router.
