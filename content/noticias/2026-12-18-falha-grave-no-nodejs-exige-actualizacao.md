---
titulo: Falha grave no Node.js 26 obriga programadores a actualizar
resumo: "Uma falha crítica no Node.js 26 pode deixar sites e aplicações fora do ar ou abrir a porta a hackers sem senha. A versão corrigida já está disponível."
data: 2026-12-18
nivel: MÉDIO
tema: ciberseguranca
ilustracao: cadeia
caixa: O QUE FAZER
acao: "Quem programa ou gere aplicações com Node.js 26 deve instalar a versão 26.15.1 ou mais recente. O utilizador comum não precisa de agir."
fontes:
  - nome: "The Hacker News: Critical Node.js 26 JSON.parse Flaw Could Allow Unauthenticated Remote Code Execution"
    url: https://thehackernews.com/2026/12/critical-nodejs-26-jsonparse-flaw-could.html
---

Os responsáveis pelo Node.js corrigiram uma falha crítica na versão 26 desta plataforma, muito usada para criar sites, lojas online e aplicações. Segundo o The Hacker News, que noticiou o caso a 17 de Dezembro, a falha pode deixar as aplicações fora do ar ou, no pior caso, permitir que alguém de fora corra código no servidor sem precisar de senha.

## O que se passa

O Node.js permite escrever em JavaScript, a linguagem das páginas web, programas que correm nos servidores. A falha está na função JSON.parse, que lê os dados trocados entre aplicações no formato JSON, um dos mais comuns na Internet. Uma mensagem preparada de propósito pode fazer a aplicação bloquear ou executar ordens do atacante. É como um formulário que, se for preenchido de certa maneira, faz o funcionário abrir o cofre.

## Quem está em risco

Estão em risco as aplicações que usam a versão 26 do Node.js sem a correcção e que recebem dados da Internet. Isto inclui muitos serviços modernos, desde lojas online a aplicações de bancos e de entregas, porque o Node.js é uma das plataformas mais populares entre programadores.

## O estado actual

A correcção está na versão 26.15.1. Até ao momento não há notícia de ataques a aproveitar esta falha, mas é provável que os hackers comecem a procurar servidores por actualizar nos próximos dias, como aconteceu com outras falhas graves este mês. Na mesma semana, o PHP, outra linguagem muito usada em servidores, também lançou correcções para falhas críticas, o que obriga muitas equipas técnicas a fazer várias actualizações ao mesmo tempo antes das festas.

## E em Angola?

Há cada vez mais startups e empresas angolanas a construir aplicações com Node.js. As equipas técnicas devem verificar que versão usam e actualizar já. Para quem só usa as aplicações, não há nada a fazer: a responsabilidade é de quem as mantém.
