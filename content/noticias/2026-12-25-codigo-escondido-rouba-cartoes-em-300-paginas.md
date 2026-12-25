---
titulo: Código escondido rouba cartões em 300 páginas
resumo: A Guardio encontrou código que rouba dados de cartões em mais de 300 páginas de pagamento de oito países, de multas a lojas. O código age quando o cliente vai pagar.
data: '2026-12-25'
nivel: ALTO
tema: ciberseguranca
ilustracao: phishing
caixa: O QUE FAZER
acao: Confira o extracto depois de pagar online e avise o banco de qualquer débito que não reconheça.
fontes:
- nome: 'The Hacker News: Hackers Plant Card-Skimming Loaders on 300+ Payment Pages'
  url: https://thehackernews.com/2026/12/hackers-plant-card-skimming-loaders-on.html
- nome: 'Guardio Labs: PartyLine'
  url: https://guard.io/labs/partyline---the-card-skimming-crew-behind-papercut-on-300-payment-pages
---

A empresa de segurança Guardio Labs descobriu uma operação, a que chamou PartyLine, que esconde código malicioso em mais de 300 páginas de pagamento em oito países. O código rouba os dados do cartão no momento em que o cliente se prepara para pagar.

## O que se sabe

As páginas afectadas incluem portais de multas de estacionamento, contas de serviços, impostos, segurança social, bilhetes e uma plataforma por detrás de mais de 220 lojas de móveis. O ataque não visa o cliente directamente: os criminosos alteram scripts partilhados que as páginas carregam, por isso a loja nem sempre dá por isso.

Segundo a Guardio, o código fica à espera até aparecer um campo de cartão, liga-se a um servidor dos atacantes e envia um programa pequeno que copia o número, a validade e o código CVV, e, se o formulário os pedir, nome, e-mail, telefone e morada. Isto acontece quando o rato chega ao botão de pagar.

## O que está confirmado e o que não está

Os dados vêm de investigação da Guardio e de outras empresas de segurança, que descreveram casos parecidos na última semana. Não há confirmação, nas fontes lidas, de páginas angolanas afectadas.

## O que fazer

Depois de pagar online, confira o extracto e as notificações do banco. Se vir um débito que não reconhece, avise o banco e bloqueie o cartão. Quem gere uma página de pagamento deve rever os scripts de terceiros que carrega.
