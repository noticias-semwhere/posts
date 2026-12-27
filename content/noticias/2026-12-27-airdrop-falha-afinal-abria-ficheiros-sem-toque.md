---
titulo: 'AirDrop: falha afinal abria ficheiros sem toque'
resumo: A empresa Calif mostrou que uma falha já corrigida do iPhone deixava alguém por perto fingir ser o dono e enviar um ficheiro que abria sem qualquer toque.
data: '2026-12-27'
nivel: MÉDIO
tema: ciberseguranca
ilustracao: telemovel
caixa: O QUE FAZER
acao: Instale o iOS 27.3.1 ou superior em Definições, Geral, Actualização de software.
fontes:
- nome: The Hacker News
  url: https://thehackernews.com/2026/12/researchers-exploit-ios-certificate.html
---

Uma falha do iPhone, já corrigida pela Apple, permitia a alguém por perto enviar um ficheiro por AirDrop que abria sem o dono tocar em nada, segundo a empresa de segurança Calif. A correcção chegou na segunda-feira, 21 de Dezembro, com o iOS 27.3.1.

## O que se sabe

A falha tem o código CVE-2026-114015. Quando a Apple a corrigiu, o aviso descrevia apenas um risco de intercepção de tráfego. A investigação de Stefan Esser, da Calif, mostrou que a mesma falha também quebrava a verificação de identidade do AirDrop. Assim, um atacante podia fingir ser o dono do aparelho e enviar um ficheiro, mesmo em telemóveis definidos para receber só de contactos. O pedido que normalmente deixa o destinatário recusar o ficheiro não aparecia.

## Quem estava em risco

O ataque exigia estar perto do telemóvel e que o AirDrop estivesse activo. O atacante precisava ainda de dois registos ligados à conta Apple do dono, o certificado da conta e um registo de validação assinado. A chave privada do dono não era necessária.

## O que fazer

Quem tem iPhone deve instalar o iOS 27.3.1 ou superior, em Definições, Geral, Actualização de software. O texto que lemos não menciona ataques reais com esta falha.
