---
titulo: Hackers já atacam falhas graves no Veeam
resumo: Duas falhas graves no Veeam Service Provider Console, usado para gerir cópias de segurança de clientes, já estão a ser atacadas. A correcção existe desde Agosto.
data: 2026-12-06
nivel: CRÍTICO
tema: ciberseguranca
ilustracao: cloud
caixa: O QUE FAZER
acao: Quem gere a consola Veeam para clientes deve instalar a versão 9.3.0.35057 e trocar as credenciais dos agentes. O utilizador comum não precisa de fazer nada.
fontes:
  - nome: "The Hacker News: Hackers Exploit 10 Veeam and OpenEMR Vulnerabilities in Active Cyberattacks"
    url: https://thehackernews.com/2026/12/hackers-exploit-10-veeam-and-openemr.html
---
Duas falhas graves no Veeam Service Provider Console, um programa usado por empresas de informática para gerir as cópias de segurança dos seus clientes, já estão a ser aproveitadas por hackers. O alerta foi dado pelo Centro Canadiano de Cibersegurança e noticiado na sexta-feira pelo The Hacker News.

## O que se passa

A primeira falha (CVE-2026-58073) tem nota 9,5 em 10 e permite a um atacante, sem senha, fingir ser um dos agentes que a consola controla e ficar com as credenciais desse agente. A segunda (CVE-2026-58072), com nota 9,0, permite gravar ficheiros no servidor de gestão, o que pode abrir caminho a correr programas à distância.

As duas foram corrigidas pela Veeam em Agosto de 2026, na versão 9.3.0.35057. A União Europeia já as tinha juntado à sua lista de falhas atacadas a 23 de Novembro. O aviso canadiano não diz quem está por trás dos ataques nem quantas empresas foram atingidas.

## Quem está em risco

Estão em risco as empresas que prestam serviços de cópias de segurança a outras empresas e que ainda não actualizaram a consola. Como a consola controla os sistemas de vários clientes ao mesmo tempo, uma única intrusão pode chegar a muitas organizações.

## Porque importa

As cópias de segurança são a última defesa contra os ataques que bloqueiam os sistemas e exigem resgate (ransomware). Se os hackers chegarem primeiro às cópias, podem apagá-las e deixar a vítima sem forma de recuperar os dados. Por isso, os programas de cópias de segurança são alvos muito procurados.

## E em Angola?

O Veeam é usado por empresas e prestadores de serviços de informática em todo o mundo, incluindo em Angola. Quem gere esta consola deve confirmar já a versão instalada, actualizar e trocar as credenciais. Os clientes destas empresas podem perguntar ao fornecedor se a correcção já foi aplicada.
