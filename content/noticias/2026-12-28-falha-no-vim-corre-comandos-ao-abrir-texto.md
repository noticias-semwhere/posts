---
titulo: Falha no Vim corre comandos ao abrir um texto
resumo: Uma falha no editor Vim permite que um ficheiro de texto preparado execute comandos no computador de quem o abre. Afecta o Vim no terminal, em Linux e afins. Já há correcção.
data: '2026-12-28'
nivel: ALTO
tema: ciberseguranca
ilustracao: portatil
caixa: O QUE FAZER
acao: Actualize o Vim para a versão 9.2.1611 ou superior e evite abrir ficheiros de origem desconhecida.
fontes:
- nome: 'The Hacker News: Vim Flaw Can Run Commands When Users Open a Text File'
  url: https://thehackernews.com/2026/12/vim-flaw-can-run-commands-when-users.html
- nome: 'Vim: aviso de segurança GHSA-f7c2-f595-5frh'
  url: https://github.com/vim/vim/security/advisories/GHSA-f7c2-f595-5frh
---

Uma falha no Vim, um dos editores de texto mais usados em Linux e outros sistemas parecidos com Unix, permite que um ficheiro de texto preparado execute comandos no computador de quem o abre. O projecto Vim avisou a 27 de Dezembro e já lançou a correcção.

## O que se sabe
A falha tem o código CVE-2026-160591 e nota 8,5 em 10. Afecta as versões do Vim anteriores à 9.2.1608, quando o editor corre num terminal de um sistema Unix. O ataque precisa de um terminal que responda a uma pergunta que o Vim faz sozinho e de uma vítima que apenas abra o ficheiro.

## Como funciona
Os ficheiros podem ter linhas, chamadas modelines, que dizem ao Vim como mostrar o texto. O modo estrito limita o que essas linhas mudam, mas não verificava os códigos de teclas do terminal. Um ficheiro preparado redefinia o que a resposta do terminal significa, e o Vim lia essa resposta como teclas que correm um comando escolhido pelo autor do ficheiro.

## O que está confirmado e o que não está
Não havia notícia de ataques reais com esta falha. Desligar as modelines não resolve tudo, porque o mesmo erro existia no modo isolado e um ficheiro de índice de código podia correr comandos.

## O que fazer
Actualize o Vim para a versão 9.2.1608 ou, de preferência, para a 9.2.1611, que inclui as seis correcções do lote.
