---
titulo: Falha máxima da Trellix já é usada em ataques
resumo: Três falhas graves nos aparelhos Trellix HX permitem tomar o controlo sem senha. Agências europeias avisam que já foram atacadas. A Trellix lançou correcções.
data: '2026-12-25'
nivel: CRÍTICO
tema: ciberseguranca
ilustracao: cadeia
caixa: O QUE FAZER
acao: Instalar a correcção, retirar a consola da Internet e pedir à Trellix os sinais de ataque.
fontes:
- nome: 'The Hacker News: Attackers Exploit 3 Critical Trellix HX Flaws'
  url: https://thehackernews.com/2026/12/attackers-exploit-3-critical-trellix-hx.html
- nome: 'SecurityWeek: Critical Trellix Vulnerabilities Linked to Zero-Day Attacks'
  url: https://www.securityweek.com/critical-trellix-vulnerabilities-linked-to-zero-day-attacks/
---

Agências europeias de cibersegurança avisaram que três falhas graves nos aparelhos Trellix HX já estão a ser exploradas por hackers. A mais grave tem nota máxima, 10 em 10, e permite correr comandos na consola do aparelho sem precisar de senha.

## O que se sabe

O Centro Nacional de Cibersegurança dos Países Baixos (NCSC-NL) explica que as falhas podem ser exploradas sem autenticação e que há "fontes fiáveis" a confirmar ataques. As três foram acrescentadas, a 16 de Dezembro, ao catálogo europeu de falhas exploradas. Duas delas, com nota 9,2, permitem contornar o controlo de acesso. A terceira, com nota 10, permite correr comandos.

A Trellix diz que lançou actualizações para corrigir uma falha "de dia zero", depois de receber relatos de ataques de um número pequeno de clientes. A empresa confirmou a exploração a 5 de Dezembro.

## O que está confirmado e o que não está

A exploração está confirmada pela Trellix e pelas autoridades holandesas. Não se sabe quantos clientes foram atingidos, quem são os atacantes, nem quantas das três falhas foram usadas antes de haver correcção.

## O que fazer

A Trellix pede que os clientes instalem a correcção de imediato, desliguem da rede os aparelhos HX-DMZ para os actualizar, limitem o acesso directo da consola à Internet e restrinjam o acesso web e SSH a endereços de confiança. Quem encontrar sinais de ataque deve trocar as chaves PKI e reinstalar os agentes.
