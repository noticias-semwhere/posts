---
titulo: Hackers deixam acessos escondidos em firewalls de sites da Fortinet
resumo: "Hackers estão a usar uma falha grave no FortiWeb, a firewall de sites da Fortinet, para criar contas de administrador escondidas. A correcção fecha a falha, mas não apaga essas contas."
data: 2026-12-18
nivel: CRÍTICO
tema: ciberseguranca
ilustracao: firewall
caixa: O QUE FAZER
acao: "Quem gere FortiWeb deve actualizar já, procurar e apagar contas de administrador desconhecidas e trocar senhas e chaves. O utilizador comum não precisa de fazer nada."
fontes:
  - nome: "The Hacker News: Hackers Exploit Critical FortiWeb Flaw to Plant Admin Backdoors that Survive Patching"
    url: https://thehackernews.com/2026/12/hackers-exploit-critical-fortiweb-flaw.html
  - nome: "SecurityWeek: Recently Patched FortiWeb Vulnerability Comes Under Attack"
    url: https://www.securityweek.com/recently-patched-fortiweb-vulnerability-comes-under-attack/
---

Hackers estão a aproveitar uma falha grave no FortiWeb, o equipamento da Fortinet que protege sites e aplicações de empresas, para criar contas de administrador escondidas. A empresa de segurança Lava Security viu os primeiros ataques a 15 de Dezembro, e a CISA, a agência de cibersegurança dos EUA, confirmou-os no dia seguinte ao juntar a falha à sua lista de falhas já usadas por hackers.

## O que se passa

A falha (CVE-2026-142383) tem nota 9,8 em 10. Permite a alguém, pela Internet e sem senha, dar ordens ao aparelho como se fosse o administrador. É como encontrar a chave-mestra de um prédio pendurada na porta.

Os investigadores da Lava Security contam que os atacantes criam primeiro contas de administrador falsas. No dia seguinte voltam a entrar com elas e, em menos de duas horas, copiam a configuração, recuperam as senhas guardadas e chegam a aplicações internas que o FortiWeb devia proteger. Num dos casos, o intruso fez mais de 120 tentativas de senha num servidor interno.

## Quem está em risco

Estão em risco as empresas e instituições que usam as versões 7.2.12, 7.4.10 a 7.4.13, 7.6.5 a 7.6.9 e 8.0.2 a 8.0.5 do FortiWeb, sobretudo se o painel de gestão estiver aberto à Internet. Bancos, operadoras e serviços públicos usam muitas vezes este tipo de equipamento para proteger os seus sites.

## O estado actual

A Fortinet já lançou as versões corrigidas (7.2.13, 7.4.14, 7.6.10 e 8.0.6). O problema é que actualizar fecha a falha, mas não apaga as contas escondidas que os hackers já tenham criado. Por isso, os técnicos devem rever a lista de administradores, retirar o painel de gestão da Internet e, se houver sinais de invasão, trocar todas as senhas e chaves.

## E em Angola?

Os equipamentos da Fortinet são comuns em empresas angolanas. Quem gere estes sistemas deve verificar hoje se está numa versão afectada. Para o cliente comum não há nada a fazer.
