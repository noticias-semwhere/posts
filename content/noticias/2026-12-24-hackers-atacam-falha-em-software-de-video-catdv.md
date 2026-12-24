---
titulo: "Falha em software de vídeo já é atacada"
resumo: "A CISA, a agência de cibersegurança dos EUA, avisou que hackers já atacam falhas no CatDV, software de gestão de vídeo, e no Movable Type, usado em sites. Já há versões corrigidas."
data: 2026-12-24
nivel: CRÍTICO
tema: ciberseguranca
ilustracao: cloud
caixa: "O QUE FAZER"
acao: "Quem usa o CatDV deve instalar a versão 10.8.1 e tirar o servidor da rede até actualizar."
fontes:
  - nome: "The Hacker News: Hackers Exploit Two Quantum CatDV Zero-Days to Create Admin Accounts and Write Files"
    url: "https://thehackernews.com/2026/12/hackers-exploit-two-quantum-catdv-zero.html"
---

A agência de cibersegurança dos EUA, a CISA, acrescentou quatro falhas de segurança à sua lista de falhas já exploradas por hackers. Duas estão no Quantum CatDV Server, um programa de gestão de ficheiros de vídeo, e duas no Movable Type, um programa para criar sites. A inclusão foi feita a 23 de Dezembro, segundo o The Hacker News.

## O que se sabe

A falha mais grave, no CatDV, tem nota 9,1 em 10 (CVE-2026-156441). Permite a alguém sem login criar uma conta, incluindo de administrador, e entrar na aplicação. A segunda, com nota 7,7, é uma injecção na base de dados e exige já um utilizador com poderes elevados. A Quantum detectou a exploração num único cliente, na versão 10.8.0. Os atacantes criaram contas de administrador e escreveram ficheiros no servidor.

## Movable Type

No Movable Type, uma falha com nota 9,3 (CVE-2026-125615) está no assistente de instalação e permite executar comandos no servidor sem login. A segunda, com nota 8,7, expõe informação sensível pela interface de dados. A PowerCMS confirmou que foi afectada pelas duas.

## Quem ataca e o que fazer

Os autores são desconhecidos. As agências federais dos EUA têm até 26 de Dezembro para corrigir. O CatDV foi corrigido na versão 10.8.1 e a Quantum recomenda tirar o servidor da rede até actualizar. O Movable Type tem versões corrigidas: 9.3.2, 9.0.12 e 8.8.8 para a falha do assistente, e 9.3.3, 9.0.13 e 8.8.9 para a outra.
