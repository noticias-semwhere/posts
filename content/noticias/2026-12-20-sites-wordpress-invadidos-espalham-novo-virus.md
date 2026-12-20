---
titulo: Sites WordPress invadidos espalham o vírus SUOMIRAT
resumo: Hackers usam sites invadidos para mostrar avisos falsos que pedem ao visitante para colar um comando no Windows. Esse comando instala um vírus que abre o computador aos atacantes e se pode espalhar sozinho.
data: 2026-12-20
nivel: ALTO
tema: ciberseguranca
ilustracao: cadeia
caixa: O QUE FAZER
acao: Nunca cole no computador comandos pedidos por um site, nem para provar que não é um robô. Quem gere sites WordPress deve actualizar plugins e trocar as senhas de administração.
fontes:
  - nome: "The Hacker News: New Rust-based SUOMIRAT backdoor with worm capabilities spreads via ClickFix attacks"
    url: https://thehackernews.com/2026/12/new-rust-based-suomirat-backdoor-with.html
---
Um novo vírus chamado SUOMIRAT está a ser espalhado através de sites feitos em WordPress que foram invadidos por hackers. Quem visita esses sites vê um aviso falso que pede para copiar e colar um comando no Windows, uma técnica conhecida como ClickFix. Ao fazê-lo, a pessoa instala o vírus sem saber, segundo o The Hacker News.

## O que se passa

O WordPress é o sistema usado por milhões de sites em todo o mundo, incluindo muitos sites de empresas e organizações angolanas. Quando um destes sites é invadido, os hackers acrescentam uma página falsa, muitas vezes a imitar uma verificação do tipo "prove que não é um robô". Em vez de clicar numa imagem, a vítima é instruída a abrir uma janela do Windows e colar um texto.

Esse texto descarrega o SUOMIRAT, um programa que dá aos hackers acesso ao computador (backdoor) e que tem capacidade para se espalhar a outros aparelhos (worm). Para enganar os antivírus, usa um programa verdadeiro, assinado pela empresa Embarcadero, para arrancar o código malicioso.

## Quem está em risco

Qualquer pessoa que use Windows e visite um site invadido. O perigo é maior em computadores de empresas, porque um vírus que se espalha sozinho pode passar de um posto para toda a rede.

## O que fazer

A regra é simples: nenhum site legítimo pede para colar comandos no computador. Se aparecer um aviso assim, feche a página. Se já colou um comando, desligue o computador da Internet e peça ajuda a um técnico. Quem gere sites WordPress deve manter o sistema e os plugins actualizados, remover plugins que não usa e trocar as senhas de administração.
