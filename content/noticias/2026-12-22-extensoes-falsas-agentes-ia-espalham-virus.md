---
titulo: Extras falsos para agentes de IA espalham vírus
resumo: A JFrog achou perto de 5 mil «skills» falsas num catálogo de extras para agentes de IA. Quem as instala corre um programa que rouba dados no Windows. Sem vítimas conhecidas.
data: '2026-12-22'
nivel: ALTO
tema: ciberseguranca
ilustracao: cadeia
caixa: O QUE FAZER
acao: 'Programadores: instale extras só de autores conhecidos e leia o que o agente vai executar.'
fontes:
- nome: The Hacker News
  url: https://thehackernews.com/2026/12/nearly-5000-fake-ai-agent-skills-flood.html
---

A empresa de segurança JFrog descobriu milhares de «skills» falsas, pequenos pacotes de instruções que dão tarefas a agentes de IA de programação, num catálogo chamado skills.sh, atribuído à Vercel. A campanha serve para instalar um programa que rouba informação em computadores Windows e, segundo a JFrog, ainda está em curso.

## O que se sabe
A JFrog contou 3.778 skills falsas, espalhadas por 33 sites gratuitos. Nesse mesmo dia surgiram cerca de 1.200 novas, em 100 repositórios do GitHub com nomes terminados em «-kit». No total, as entradas ligadas à campanha são 4.980 ou mais, e a empresa diz que o número real pode ser maior.

O truque é simples. Quando um agente de IA instala uma destas skills, recebe a ordem de correr de imediato um programa incluído, apresentada como passo obrigatório de instalação. Os investigadores acreditam também que as instalações foram inflacionadas de forma artificial, para fazer subir as skills nas listas do catálogo.

## Quem está em risco
Sobretudo programadores que usam agentes de IA no Windows e que instalam extras sem verificar a origem. No momento da publicação, os investigadores não tinham visto vítimas. A JFrog publicou a análise técnica, e a Vercel não é acusada de ter feito o ataque.

## O que fazer
Instale extras só de autores que conhece, desconfie das listas ordenadas por número de instalações e leia o que o agente vai executar antes de o autorizar.
