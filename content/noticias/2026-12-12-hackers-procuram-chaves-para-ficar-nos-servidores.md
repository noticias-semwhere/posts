---
titulo: Hackers procuram chaves para continuar nos servidores mesmo após a correcção
resumo: Os ataques à falha NemesIIS, da Microsoft, já atingiram mais de 3200 servidores. Os hackers usam a ferramenta de IA ARTEX para procurar chaves que lhes podem manter o acesso.
data: 2026-12-12
nivel: ALTO
tema: ciberseguranca
ilustracao: vpn
caixa: O QUE FAZER
acao: Quem gere servidores IIS deve instalar a correcção, procurar sinais de intrusão e trocar as chaves do ASP.NET (machine keys). O utilizador comum não precisa de fazer nada.
fontes:
  - nome: "The Hacker News: NemesIIS Hackers Use ARTEX AI to Hunt for ASP.NET Keys That Could Preserve Post-Patch Access"
    url: https://thehackernews.com/2026/12/nemesiis-hackers-use-artex-ai-to-hunt.html
  - nome: "The Hacker News: Hackers Begin Probing Microsoft IIS2Bleed Flaw as NemesIIS Attacks Hit Over 3,200 Servers"
    url: https://thehackernews.com/2026/12/hackers-begin-probing-microsoft.html
---
Os ataques à NemesIIS, uma falha grave no ASP.NET, a tecnologia da Microsoft usada em muitos sites de empresas, já atingiram mais de 3200 servidores, segundo o The Hacker News. Agora há um passo novo: os hackers estão a usar a ARTEX, uma ferramenta de inteligência artificial, para vasculhar os servidores invadidos à procura de chaves e senhas.

## O que se passa

A NemesIIS foi corrigida pela Microsoft na actualização de Dezembro e começou a ser atacada poucas horas depois. Quem entra por esta falha pode correr programas no servidor. O problema é que os servidores ASP.NET guardam chaves especiais, as chamadas "machine keys", que servem para validar quem está ligado. Se um atacante copiar essas chaves, pode voltar a entrar mais tarde, mesmo depois de a empresa instalar a correcção. É como mudar a fechadura da porta, mas deixar uma cópia da chave mestra com o ladrão.

A ARTEX, uma ferramenta de ataque com IA que já tinha sido apontada pelo FBI em ataques a governos, ajuda os hackers a encontrar essas chaves de forma automática e rápida.

## Quem está em risco

Empresas, bancos e instituições que têm sites ou sistemas internos em servidores Windows com o IIS e o ASP.NET. Ao mesmo tempo, os hackers já começaram a testar outra falha nova do mesmo servidor, a IIS2Bleed, também corrigida em Dezembro.

## O que fazer

Para os técnicos, instalar a correcção já não chega. Quem teve servidores expostos à Internet antes de corrigir deve procurar sinais de intrusão e trocar as machine keys e as senhas guardadas no servidor. O utilizador comum não precisa de fazer nada, mas pode ver os seus dados afectados se uma empresa que usa não reagir a tempo.
