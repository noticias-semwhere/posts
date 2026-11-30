---
titulo: Ataque à easyDNS expõe chaves de clientes à nuvem da Amazon
resumo: Uma intrusão na easyDNS, empresa que gere domínios de sites, expôs chaves de acesso de clientes à nuvem da Amazon e senhas cifradas do e-mail easyMail. Já há relatos de uso indevido das chaves.
data: 2026-11-30
nivel: ALTO
tema: ciberseguranca
ilustracao: cloud
caixa: O QUE FAZER
acao: Os clientes da easyDNS devem trocar já as chaves de acesso da Amazon (AWS) ligadas à conta e a senha do e-mail easyMail, e verificar se houve actividade estranha.
fontes:
  - nome: "The Hacker News: easyDNS Breach Exposes Customer AWS Keys and Mail Password Hashes, with Key Misuse Reported"
    url: https://thehackernews.com/2026/11/easydns-breach-exposes-customer-aws.html
---
A easyDNS, empresa canadiana que gere nomes de domínio, ou seja, os endereços dos sites na Internet, sofreu uma intrusão que expôs chaves de acesso de clientes à nuvem da Amazon (AWS). O ataque também expôs as senhas do serviço de e-mail easyMail, guardadas de forma cifrada (hashes). A notícia foi publicada a 30 de Novembro pelo The Hacker News, que refere já haver relatos de uso indevido das chaves.

## O que se passa

Muitas empresas ligam os seus domínios a serviços da Amazon para gerir sites e servidores. Para isso, guardam chaves de acesso, que funcionam como uma senha para controlar esses serviços. Quem fica com uma chave destas pode, por exemplo, criar servidores em nome do cliente, mexer em ficheiros ou gerar custos na conta.

As senhas do easyMail estavam cifradas, o que torna mais difícil descobri-las, mas não impossível, sobretudo se forem curtas ou fáceis de adivinhar.

## Quem está em risco

Os clientes da easyDNS que ligaram contas da Amazon ao serviço e os utilizadores do easyMail. O relato de uso indevido das chaves mostra que os atacantes já tentaram tirar partido do que roubaram.

## O que fazer

Quem usa a easyDNS deve apagar e criar novas chaves de acesso da Amazon, rever a actividade recente da conta e trocar a senha do easyMail, sobretudo se a usar noutros serviços. Activar a verificação em dois passos em todas as contas reduz o risco de alguém entrar só com a senha.
