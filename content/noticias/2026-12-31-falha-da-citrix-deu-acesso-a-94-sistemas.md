---
titulo: "Falha da Citrix deu acesso a 94 sistemas"
resumo: "Um atacante testou 9.337 equipamentos Citrix NetScaler em 69 países. Em 94 obteve acesso sem senha, em oito segundos. A correcção existe desde Agosto."
data: 2026-12-31
nivel: CRÍTICO
tema: ciberseguranca
ilustracao: vpn
caixa: "O QUE FAZER"
acao: "Quem gere equipamentos NetScaler deve instalar a actualização de Agosto de 2026 e rever as sessões abertas."
fontes:
  - nome: "The Hacker News: Hacker Exploits Critical Citrix NetScaler Flaw to Obtain 94 Unauthorized Sessions in 8 Seconds"
    url: "https://thehackernews.com/2026/12/hacker-exploits-critical-citrix.html"
---

A 24 de Dezembro, um atacante testou 9.337 equipamentos Citrix NetScaler em 69 países, à procura de uma falha que dá acesso sem senha (CVE-2026-19490). Segundo a empresa de segurança SOCRadar, 98 estavam vulneráveis e 94 deram uma sessão válida num teste de oito segundos.

## O que se sabe
A falha tem nota 9,3 em 10 e a Citrix corrigiu-a em Agosto de 2026. A empresa Previdian registou 67 tentativas de ataque com esta falha, vindas de 19 endereços no Brasil, Hong Kong, Panamá, Rússia e EUA. O atacante deixou aberta na Internet uma pasta com os resultados, os programas e um relatório em russo. Às 07:03 (hora universal) já tinha sessões de 94 equipamentos. Em seis deles tentou obter controlo total com outra falha, sem sucesso, segundo a SOCRadar.

## Onde estão os equipamentos
Os equipamentos vulneráveis estão sobretudo na Alemanha, em Taiwan, Hong Kong, Áustria, França, Espanha, Suíça, Coreia do Sul e Emirados Árabes Unidos.

## Quem está por trás
Não se sabe. O ritmo do ataque e o texto do relatório sugerem o possível uso de um agente de IA, diz a SOCRadar. Este caso é diferente da intrusão no serviço de nuvem Citrix Endpoint Management, também a 24 de Dezembro, já noticiada.

## O que fazer
Quem gere equipamentos NetScaler deve instalar a actualização de Agosto de 2026, rever as sessões abertas e mudar as credenciais se houver dúvidas.
