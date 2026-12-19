---
titulo: Hackers atacam servidores de sites através de falhas na Acronis
resumo: A Acronis confirmou ataques a duas falhas no seu programa de cópias de segurança para servidores cPanel. A CISA juntou-as à lista de falhas exploradas.
data: '2026-12-19'
nivel: ALTO
tema: ciberseguranca
ilustracao: cloud
caixa: O QUE FAZER
acao: Empresas de alojamento de sites e técnicos que usam o plugin da Acronis no cPanel devem instalar já a correcção. O utilizador comum não precisa de agir.
fontes:
- nome: 'The Hacker News: Hackers Exploit Two Acronis Backup Plugin Flaws Threatening Linux Hosting Servers'
  url: https://thehackernews.com/2026/12/hackers-exploit-two-acronis-backup.html
- nome: 'The Hacker News: Hackers Exploit Two More Acronis Backup Flaws in cPanel Privilege Escalation Attacks'
  url: https://thehackernews.com/2026/12/hackers-exploit-two-more-acronis-backup.html
---
Hackers estão a aproveitar duas falhas de segurança num programa da Acronis, empresa conhecida pelas cópias de segurança, usado em servidores que alojam sites. A Acronis reconheceu ataques dirigidos e lançou uma correcção. A 19 de Dezembro, a CISA, a agência de cibersegurança dos EUA, juntou as duas falhas ao seu catálogo de vulnerabilidades exploradas, segundo o The Hacker News.

## O que se passa

O programa afectado é o plugin da Acronis para o cPanel e o WHM, os painéis que muitas empresas de alojamento usam para gerir sites, e-mails e bases de dados dos clientes. As duas falhas permitem a quem já tem um acesso limitado ao servidor ganhar poderes de administrador. É como alguém que entra num prédio com a chave de um apartamento e consegue a chave-mestra de todos.

Não é a primeira vez: o The Hacker News refere que estas são mais duas falhas no mesmo plugin a serem atacadas, depois de outros casos noticiados no início de Dezembro.

## Quem está em risco

Sobretudo as empresas de alojamento de sites e os técnicos que gerem servidores Linux com cPanel e o plugin da Acronis. Se um atacante tomar conta de um servidor destes, pode chegar aos sites, e-mails e dados de todos os clientes alojados nele.

## Porque importa

Muitos pequenos negócios, incluindo em Angola, têm o site e o e-mail em servidores partilhados geridos com cPanel. O utilizador comum não precisa de fazer nada no seu computador, mas quem paga alojamento pode perguntar ao fornecedor se já aplicou a correcção. Para os técnicos, a recomendação é actualizar o plugin da Acronis e rever as contas e acessos do servidor.
