---
titulo: Hackers atacam segunda falha descoberta pela Anthropic no Drupal
resumo: Uma falha no Drupal, programa usado para criar muitos sites, deixa ler dados reservados sem senha. Já está a ser atacada, e a CISA juntou-a à lista de falhas exploradas.
data: '2026-12-19'
nivel: ALTO
tema: ciberseguranca
ilustracao: cadeia
caixa: O QUE FAZER
acao: Quem gere sites em Drupal deve instalar já a correcção mais recente. Os visitantes desses sites não precisam de fazer nada.
fontes:
- nome: 'SecurityWeek: Second Anthropic-Found Drupal Flaw Comes Under Attack'
  url: https://www.securityweek.com/second-anthropic-found-drupal-flaw-comes-under-attack/
- nome: 'The Hacker News: CISA Flags 21 Flaws Under Active Attack, Including PingAM, Barracuda ESG, and Drupal'
  url: https://thehackernews.com/2026/12/cisa-flags-21-flaws-under-active-attack.html
---
Hackers estão a aproveitar uma falha de segurança no Drupal, um dos programas mais usados para criar e gerir sites, incluindo de governos, universidades e empresas. A falha foi descoberta pela Anthropic, a empresa de inteligência artificial, e é a segunda encontrada por ela no Drupal a ser atacada, segundo a SecurityWeek. A CISA, a agência de cibersegurança dos EUA, juntou-a a 18 de Dezembro ao seu catálogo de falhas exploradas (KEV).

## O que se passa

O problema está no módulo JSON:API, a parte do Drupal que deixa outros programas pedir informação ao site de forma automática. A falha permite a qualquer pessoa, sem senha, ler dados que deviam estar reservados. É como um balcão de atendimento que entrega documentos internos a quem os pedir da forma certa, sem verificar quem pede.

A CISA incluiu esta falha num lote de 21 vulnerabilidades com ataques confirmados, onde estão também falhas no PingAM, da Ping Identity, e no filtro de e-mail Barracuda ESG.

## Quem está em risco

Os sites feitos em Drupal que usam o módulo JSON:API e ainda não foram actualizados. O risco é sobretudo para quem gere esses sites e para os dados que lá guardam, como informação de utilizadores registados. Quem apenas visita um site não precisa de fazer nada.

## Porque importa

Ferramentas de inteligência artificial estão a encontrar falhas antigas em programas muito usados a um ritmo que não se via. Isso é bom para corrigir os problemas, mas também encurta o tempo entre a revelação de uma falha e os primeiros ataques. Para quem gere sites, a regra é instalar as correcções logo que saem. Em Angola, onde muitos sites de instituições e empresas usam programas de código aberto como o Drupal, vale a pena confirmar que versão está instalada.
