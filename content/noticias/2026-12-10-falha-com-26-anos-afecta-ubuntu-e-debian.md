---
titulo: Falha com 26 anos afecta Ubuntu e Debian
resumo: Uma falha na glibc, a biblioteca base de quase todos os sistemas Linux, existe desde 2000 e pode dar controlo total a quem já tem acesso ao computador. O Ubuntu e o Debian já têm correcções.
data: 2026-12-10
nivel: MÉDIO
tema: ciberseguranca
ilustracao: portatil
caixa: O QUE FAZER
acao: Quem usa Ubuntu ou Debian, em computadores pessoais ou servidores, deve instalar já as actualizações do sistema, que corrigem a falha.
fontes:
  - nome: "The Hacker News: 26-Year-Old glibc Flaw Could Let Local Attackers Escalate Privileges on Ubuntu and Debian"
    url: https://thehackernews.com/2026/12/26-year-old-glibc-flaw-could-let-local.html
---
Investigadores encontraram uma falha com 26 anos na glibc, a biblioteca de funções básicas usada por quase todos os sistemas Linux, que pode permitir a quem já tem acesso a um computador ganhar controlo total sobre ele. O Ubuntu e o Debian já publicaram correcções, noticiou o The Hacker News na quarta-feira.

## O que se passa

A glibc é uma peça invisível mas essencial: quase todos os programas do Linux usam-na para tarefas simples, como ler ficheiros ou gerir memória. A falha existe no código desde o ano 2000 e pode ser aproveitada através de programas especiais que correm com permissões de administrador, conhecidos como programas setuid.

Na prática, um utilizador sem privilégios, ou um programa malicioso que já entrou no computador, pode usar a falha para se tornar administrador (escalada de privilégios). Não é uma falha que permita entrar à distância num computador; o atacante precisa de já ter algum acesso.

## Quem está em risco

Estão em risco computadores e servidores com Ubuntu e Debian que ainda não instalaram as actualizações. O perigo é maior em servidores partilhados por várias pessoas, em alojamento de sites e em sistemas onde um atacante já conseguiu entrar por outra falha, porque esta permite-lhe ir mais longe.

## Porque importa

O Linux está por trás da maioria dos servidores da Internet, de muitos sistemas de bancos, operadoras e empresas, e de equipamentos como routers. Falhas antigas como esta mostram que o código mais usado também pode esconder problemas durante décadas, e que as ferramentas modernas, incluindo a IA, estão a encontrá-los cada vez mais depressa.

Quem usa Ubuntu ou Debian deve abrir o gestor de actualizações e instalar as correcções. Nos servidores, os técnicos devem actualizar a glibc e reiniciar os serviços.
