---
titulo: PHP corrige falhas graves, algumas com mais de 20 anos
resumo: "O PHP, a linguagem por trás de grande parte dos sites, corrigiu 15 falhas de segurança. Cinco são graves e algumas existiam desde 2003."
data: 2026-12-18
nivel: ALTO
tema: ciberseguranca
ilustracao: cloud
caixa: O QUE FAZER
acao: "Quem gere sites ou servidores com PHP deve instalar as novas versões o quanto antes. Quem apenas visita sites não precisa de fazer nada."
fontes:
  - nome: "SecurityWeek: PHP Security Updates Resolve Critical Code Execution Vulnerabilities"
    url: https://www.securityweek.com/php-security-updates-resolve-critical-code-execution-vulnerabilities/
  - nome: "The Hacker News: PHP Patches 5 Critical Flaws, Including Decades-Old Command Execution Bugs in Its Apache Module"
    url: https://thehackernews.com/2026/12/php-patches-four-potential-rce-flaws.html
---

Os responsáveis pelo PHP, uma das linguagens de programação mais usadas para fazer sites, lançaram na quarta-feira, 17 de Dezembro, novas versões que corrigem 15 falhas de segurança. Segundo o SecurityWeek, cinco são críticas, três são graves e sete são moderadas. O The Hacker News acrescenta que algumas estavam escondidas no código desde 2003 e 2005.

## O que se passa

O PHP funciona nos servidores, as máquinas onde os sites estão guardados. Muitas lojas online, blogues e portais feitos com WordPress dependem dele. As falhas mais graves podem permitir que alguém de fora corra os seus próprios comandos no servidor (execução remota de código), ou seja, que mande na máquina como se fosse o dono.

Parte das falhas está no módulo que liga o PHP ao Apache, um programa muito usado para servir páginas na Internet. O facto de terem passado mais de 20 anos sem serem descobertas mostra como o código antigo pode esconder problemas.

## Quem está em risco

Estão em risco os sites e sistemas que usam versões do PHP sem estas correcções, em especial os que correm com o Apache. A actualização foi anunciada com antecedência, para que os técnicos se preparassem.

## O estado actual

As correcções já estão disponíveis. Até ao momento não há notícia de ataques a aproveitar estas falhas, mas os hackers costumam estudar as correcções para criar ataques poucos dias depois de serem publicadas. Este mês já houve vários casos de falhas atacadas horas depois de corrigidas, como aconteceu com servidores da Microsoft.

## E em Angola?

Muitos sites de empresas, escolas e serviços em Angola usam PHP, muitas vezes em servidores alugados. Quem gere esses sites deve pedir ao fornecedor de alojamento a actualização ou instalá-la já. Para quem apenas visita os sites, não há nada a fazer.
