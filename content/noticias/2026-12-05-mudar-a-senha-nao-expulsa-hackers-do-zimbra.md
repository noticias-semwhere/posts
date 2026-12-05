---
titulo: Mudar a senha não expulsa hackers do Zimbra
resumo: "A empresa Rapid7 revelou nove falhas no Zimbra, um programa de e-mail usado por empresas e governos. Cinco ainda não têm correcção e uma permite ao intruso manter o acesso mesmo depois da troca de senha."
data: 2026-12-05
nivel: ALTO
tema: ciberseguranca
ilustracao: conta
caixa: O QUE FAZER
acao: Quem gere servidores Zimbra deve instalar a versão mais recente, rever quem pode abrir cada caixa de e-mail e, em caso de suspeita, não ficar só pela troca de senhas.
fontes:
  - nome: "The Hacker News: New Unpatched Zimbra Flaw Lets Hackers Keep Mailbox Access Even After Password Resets"
    url: https://thehackernews.com/2026/12/new-unpatched-zimbra-flaw-lets-hackers.html
---
A empresa de segurança Rapid7 publicou na quarta-feira, 2 de Dezembro, os detalhes de nove falhas de segurança no Zimbra, um programa de e-mail e calendário usado por muitas empresas, escolas e governos. Cinco destas falhas ainda não têm correcção pública. A mais preocupante permite a um intruso continuar a ler o e-mail de outra pessoa mesmo depois de esta mudar a senha.

## O que se passa

O Zimbra tem uma função que deixa uma conta abrir a caixa de correio de outra, por exemplo para um assistente gerir o e-mail de um director. Segundo a Rapid7, um código malicioso corrido no webmail da vítima consegue dar essa permissão a uma conta controlada pelo atacante. A partir daí, trocar a senha ou terminar as sessões não chega para o expulsar. A falha tem o código CVE-2026-137843 e nota de gravidade 8,1 em 10.

A correcção de Julho fechou o caminho principal, mas um segundo caminho antigo continuou a aceitar a mesma permissão. Para o ataque funcionar, o intruso precisa de uma conta no mesmo servidor com poderes sobre a caixa da vítima.

## As outras falhas

A Rapid7 descreveu ainda falhas que permitem esconder código malicioso em convites de calendário (uma delas ainda sem correcção), falsificar respostas a reuniões e, no módulo de documentos OnlyOffice, correr comandos no servidor. A versão 10.1.22, lançada na quarta-feira, só corrige problemas no componente NGINX e não resolve as falhas pendentes. A Rapid7 publicou exemplos de ataque para todas as nove.

## O estado actual

Não há ataques conhecidos com estas falhas novas. Ainda assim, o Zimbra já foi alvo de ataques reais este ano: outra falha, no componente SNMP, foi usada para instalar portas escondidas e roubar e-mails.

## Porque importa

O e-mail de uma instituição guarda contratos, dados de clientes e conversas internas. Quem gere servidores Zimbra deve actualizar, rever as permissões de cada caixa de correio e retirar as que não foram dadas de propósito. O utilizador comum não precisa de fazer nada além de estar atento a convites de calendário estranhos.
