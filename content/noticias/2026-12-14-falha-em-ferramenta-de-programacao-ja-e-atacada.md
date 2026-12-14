---
titulo: Hackers atacam falha no Vite para roubar acessos a assistentes de IA
resumo: Uma falha grave no Vite, ferramenta usada para criar sites, está a ser aproveitada para instalar um programa que rouba os acessos ao Claude Code e ao Codex.
data: 2026-12-14
nivel: CRÍTICO
tema: ciberseguranca
ilustracao: cadeia
caixa: O QUE FAZER
acao: Quem usa o Vite deve actualizá-lo, não deixar o servidor de testes aberto à Internet e trocar chaves e senhas guardadas no computador. O utilizador comum não precisa de fazer nada.
fontes:
  - nome: "The Hacker News: Attackers Exploit Critical Vite Bug to Plant Backdoor Targeting Claude Code and Codex"
    url: https://thehackernews.com/2026/12/attackers-exploit-critical-vite-bug-to.html
  - nome: "SecurityWeek: Critical Vite Vulnerability Exploited Before CVE Publication"
    url: https://www.securityweek.com/critical-vite-vulnerability-exploited-before-cve-publication/
---
Hackers estão a aproveitar uma falha grave no Vite, uma ferramenta muito usada por programadores para criar sites e aplicações, para instalar um programa espião nos computadores das vítimas. A empresa de segurança Lupovis diz que o programa procura sobretudo os acessos ao Claude Code e ao Codex, dois assistentes de programação com inteligência artificial. A falha (CVE-2026-140097) tem nota 9,1 em 10.

## O que se passa

O Vite inclui um servidor de testes que o programador liga no seu computador enquanto trabalha. Quando esse servidor fica aberto à rede, a falha permite a um atacante ler ficheiros e correr comandos à distância. Segundo a SecurityWeek, os ataques começaram antes de a falha ter sequer um código público.

A Lupovis detectou três versões do programa espião em sete horas, a 12 de Dezembro, e encontrou-o em 48 endereços de 20 países. O programa esconde-se num endereço secreto do servidor, rouba as credenciais do Claude Code e do Codex e procura também chaves da AWS, do Docker, do Kubernetes e de outros serviços na nuvem. Depois tenta ganhar controlo total da máquina e deixa uma chave para o atacante voltar a entrar.

## Quem está em risco

Estão em risco programadores e empresas que usam o Vite com o servidor de testes acessível pela rede. A CISA, a agência de cibersegurança dos EUA, juntou a falha à lista das que já são usadas em ataques e deu às agências federais até 14 de Dezembro para a corrigir.

## O que fazer

Quem usa o Vite deve instalar a versão corrigida e nunca deixar o servidor de testes aberto à Internet. Se houver sinais de intrusão, a Lupovis recomenda desligar o servidor, apagar chaves SSH estranhas, terminar as sessões dos assistentes de IA e trocar todas as chaves e senhas guardadas no computador.
