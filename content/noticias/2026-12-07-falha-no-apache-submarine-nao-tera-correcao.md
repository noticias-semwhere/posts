---
titulo: Falha no Apache Submarine não terá correcção
resumo: A Fundação Apache alertou para uma falha com nota 9,8 no Submarine, uma plataforma para treinar modelos de IA. Como o projecto foi abandonado, a falha nunca será corrigida.
data: 2026-12-07
nivel: MÉDIO
tema: ciberseguranca
ilustracao: vpn
caixa: O QUE FAZER
acao: Quem ainda usa o Apache Submarine deve desligá-lo ou trocá-lo por outra ferramenta. O utilizador comum não precisa de fazer nada.
fontes:
  - nome: "The Hacker News: Apache Warns of Critical 9.8-Rated Submarine Vulnerability With No Patch Planned"
    url: https://thehackernews.com/2026/12/apache-warns-of-critical-98-rated.html
---
A Fundação Apache, organização que mantém muitos programas gratuitos usados por empresas, alertou para uma falha grave no Apache Submarine, uma plataforma usada para treinar modelos de inteligência artificial. A falha tem nota 9,8 em 10, mas não vai ser corrigida: o projecto foi abandonado e já não tem quem o mantenha.

## O que se passa

A falha permite contornar as regras que controlam quem pode usar as funções da plataforma através da sua interface de programação (API). Na prática, é como uma porta que deveria pedir identificação e deixa passar qualquer pessoa. Um atacante pode assim aproveitar funções que deviam estar reservadas a utilizadores autorizados.

## Quem está em risco

Só estão expostas as empresas e equipas técnicas que ainda têm o Apache Submarine instalado. A plataforma era usada sobretudo por equipas de dados para gerir o treino de modelos de IA em vários servidores. O utilizador comum não usa este programa e não precisa de fazer nada.

## O estado actual

Como o projecto foi "reformado" pela Fundação Apache, ninguém vai lançar uma correcção. A única forma de eliminar o risco é deixar de usar a plataforma ou, pelo menos, garantir que não está acessível pela Internet enquanto se procura uma alternativa.

A nota 9,8 em 10 coloca esta falha entre as mais graves possíveis. Isto acontece porque pode ser aproveitada à distância, sem senha e sem que ninguém do lado da vítima tenha de clicar em nada. Plataformas de IA guardam muitas vezes dados valiosos e têm acesso a servidores potentes, o que as torna alvos interessantes.

## Porque importa

O caso mostra um risco pouco falado: programas abandonados continuam instalados em muitos sistemas, mas deixam de receber correcções. Para quem gere sistemas, é um lembrete para fazer um inventário regular das ferramentas usadas e retirar as que já não têm manutenção. Um programa sem correcções é como uma casa cujas fechaduras ninguém troca: cada falha descoberta fica aberta para sempre.
