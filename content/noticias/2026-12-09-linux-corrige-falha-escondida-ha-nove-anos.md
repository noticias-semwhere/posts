---
titulo: Linux corrige falha que esteve escondida durante nove anos
resumo: Uma falha com nove anos no núcleo do Linux deixava um utilizador local apoderar-se da ligação de rede de outro programa. A correcção já existe e chega numa vaga de mais de 2300 avisos em duas semanas.
data: 2026-12-09
nivel: MÉDIO
tema: ciberseguranca
ilustracao: cloud
caixa: O QUE FAZER
acao: Quem gere servidores Linux deve instalar as actualizações mais recentes do sistema. O utilizador comum de telemóvel ou computador não precisa de fazer nada.
fontes:
  - nome: "The Hacker News: Linux Issues 2,300+ CVE Notices in 2 Weeks, Including 9-Year-Old TCP Port Hijacking Flaw"
    url: https://thehackernews.com/2026/12/linux-issues-2300-cve-notices-in-2.html
---
Os responsáveis pelo Linux corrigiram uma falha de segurança que esteve escondida no núcleo do sistema durante nove anos. Segundo o The Hacker News, a falha permitia a um utilizador com acesso ao computador apoderar-se de uma "porta" de rede (porta TCP) usada por outro serviço. A correcção já está disponível.

## O que se passa

Num servidor, cada serviço, como um site ou uma base de dados, recebe ligações por uma porta própria, um pouco como cada loja de um centro comercial tem a sua entrada. A falha deixava um utilizador local tomar o lugar de outro serviço nessa entrada, o que podia servir para interceptar ou desviar ligações.

Para usar a falha, o atacante precisa de já ter uma conta no computador. Não é, por isso, um ataque que se faça à distância contra qualquer pessoa, mas é um risco real em servidores partilhados por vários utilizadores.

## Uma vaga de avisos

A falha faz parte de uma vaga invulgar: o Linux publicou mais de 2300 avisos de falhas (CVE) em apenas duas semanas. Um número tão alto mostra o volume de correcções que as equipas técnicas têm de acompanhar.

## Quem está em risco

O Linux corre na maioria dos servidores da Internet, em centros de dados e em muitos equipamentos de rede. Também está por baixo do Android, mas a correcção chega aos telemóveis pelas actualizações normais do fabricante.

## E em Angola?

Bancos, operadoras, empresas e organismos públicos angolanos usam servidores Linux. Para essas equipas técnicas, o conselho é instalar as actualizações do núcleo assim que forem publicadas pela distribuição que usam. Para o utilizador comum, basta manter o telemóvel e o computador actualizados.
