---
titulo: Hackers roubam contas GitHub de dois engenheiros da Redis
resumo: "Hackers tomaram as contas GitHub de dois engenheiros da Redis num ataque à chave que assina os seus pacotes Linux. Levaram cópias de dados de 26 bases de dados de clientes."
data: 2026-12-17
nivel: ALTO
tema: ciberseguranca
ilustracao: cadeia
caixa: O QUE FAZER
acao: Empresas que usam a Redis devem acompanhar os avisos oficiais e trocar senhas e chaves. Até agora não foram encontradas versões do programa alteradas.
fontes:
  - nome: "The Hacker News: Two Redis Engineers' GitHub Accounts Hijacked in Attack on Linux Package Signing Key"
    url: https://thehackernews.com/2026/12/two-redis-engineers-github-accounts.html
---
Hackers tomaram o controlo das contas GitHub de dois engenheiros da Redis, um programa usado por muitos sites e aplicações para guardar dados de forma rápida. O ataque, noticiado pelo The Hacker News a 16 de Dezembro, tinha como alvo a chave usada para assinar os pacotes Linux da Redis, que garante aos utilizadores que o programa é verdadeiro.

## O que se passa

O GitHub é a plataforma onde os programadores guardam e partilham código. Com as contas dos dois engenheiros, o atacante enviou instruções automáticas (workflows) para tentar extrair segredos, como senhas e chaves de acesso. Conseguiu ainda obter cópias de segurança de dados de 26 bases de dados de clientes.

Segundo o The Hacker News, até agora não foi encontrada nenhuma versão da Redis alterada pelos hackers.

## Quem está em risco

Este tipo de ataque é chamado ataque a fornecedores: em vez de atacar directamente as vítimas, os hackers tentam entrar numa empresa cujo software é usado por muitas outras. Se a chave de assinatura fosse roubada, os atacantes poderiam distribuir versões falsas com aspecto oficial.

Os 26 clientes cujos dados foram copiados são os mais expostos. As restantes empresas que usam a Redis devem estar atentas aos avisos oficiais.

## O estado actual

A investigação continua. Nas últimas semanas, ataques semelhantes atingiram outros projectos usados por programadores, como a linguagem Julia, onde foram roubadas chaves da Amazon Web Services. A tendência mostra que as contas dos programadores se tornaram um alvo valioso.

## Porque importa

Muitas empresas angolanas usam a Redis nos seus sites e aplicações. As equipas técnicas devem confirmar de onde instalam o programa, trocar chaves e activar a verificação em dois passos nas contas GitHub.
