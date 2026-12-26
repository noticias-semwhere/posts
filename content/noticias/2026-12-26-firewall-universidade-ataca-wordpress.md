---
titulo: Firewall de universidade usada para atacar sites
resumo: Investigadores da Censys descreveram uma campanha em que um atacante usou a firewall de uma universidade da Indonésia para procurar mais de 351 mil sites WordPress com extensões vulneráveis.
data: '2026-12-26'
nivel: MÉDIO
tema: ciberseguranca
ilustracao: firewall
caixa: O QUE FAZER
acao: 'Donos de sites: actualizem ou removam as extensões Forminator, File Manager e a de envio de ficheiros do Contact Form 7.'
fontes:
- nome: The Hacker News
  url: https://thehackernews.com/2026/12/attacker-abuses-universitys-firewall-in.html
---

Investigadores da empresa Censys descreveram uma campanha em que um atacante usou uma firewall de uma universidade da Indonésia como base para atacar sites WordPress. Os endereços em causa pertencem à rede da universidade e correspondem a uma só firewall (OPNsense, baseada em FreeBSD).

## O que se sabe

Segundo os investigadores Andrew Northern e Mark Ellzey, a partir de 22 de Dezembro a firewall serviu a pasta de trabalho do atacante, programas de controlo remoto de sites e receptores de ligações. Numa só operação foram procurados mais de 351 mil sites que usam a extensão "Drag and Drop Multiple File Upload for Contact Form 7". Depois foram visados 54.029 sites com a extensão Forminator e 24.995 com a File Manager.

O ataque procura sites com extensões vulneráveis, explora falhas no modo como tratam o envio de ficheiros e usa-as para ganhar controlo do site.

## Quem está em risco

Os donos de sites WordPress que usam estas extensões, sobretudo em versões desactualizadas. A universidade é aqui a infra-estrutura usada pelo atacante, e não o alvo do ataque.

## O que fazer

Actualize as extensões do seu site ou remova as que não usa, em especial as que permitem enviar ficheiros e preencher formulários. Verifique também se há ficheiros desconhecidos nas pastas de envio.
