---
titulo: Chave exposta altera download do Temurin
resumo: Uma chave de assinatura do Eclipse Adoptium ficou exposta em registos públicos do GitHub e foi usada para apontar por quatro minutos um download do Java Temurin 17 para outro servidor.
data: '2026-12-26'
nivel: ALTO
tema: ciberseguranca
ilustracao: cloud
caixa: O QUE FAZER
acao: Quem descarrega o Temurin deve conferir sempre o código de verificação (SHA-256) do ficheiro.
fontes:
- nome: The Hacker News
  url: https://thehackernews.com/2026/12/leaked-adoptium-key-used-to-sign.html
---

O projecto Eclipse Adoptium, responsável pelo Temurin, um conjunto de ferramentas Java gratuito e muito usado, confirmou um incidente de segurança. Uma conta automática do projecto apontou, durante pouco mais de quatro minutos, o link de descarga de uma versão Linux do Temurin 17 para um servidor externo.

## O que se sabe

Segundo o The Hacker News, a lista alterada tinha assinaturas novas, que são válidas para a chave de assinatura do projecto. Isso aconteceu poucas horas depois de essa chave e de outros segredos do sistema de construção terem sido impressos em registos públicos do GitHub. A Adoptium confirmou o incidente na noite de 24 de Dezembro, trocou todos os segredos afectados e desligou a sua interface de descargas enquanto verifica os sistemas e as versões do Temurin.

## O que não está estabelecido

Não se sabe se o mercado de descargas chegou a servir a lista alterada a alguém. Os investigadores não encontraram nenhum ficheiro de versão do Temurin modificado. A lista alterada manteve o nome do ficheiro oficial e o código de verificação SHA-256, por isso um programa que confira esse código rejeitaria o que viesse do servidor externo.

## O que fazer

Quem descarrega o Temurin deve conferir sempre o código SHA-256 do ficheiro com o publicado pelo projecto, e aguardar o aviso oficial da Adoptium antes de retomar descargas automáticas. Quem mantém projectos próprios deve garantir que chaves e segredos não aparecem nos registos de construção.
