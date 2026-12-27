---
titulo: Falha grave no Adminer dá controlo ao servidor
resumo: Qualquer visitante pode executar código no servidor pela página de login do Adminer (nota 9,8). Há correcção, mas a imagem Docker ainda trazia a versão com a falha.
data: '2026-12-27'
nivel: ALTO
tema: ciberseguranca
ilustracao: cloud
caixa: O QUE FAZER
acao: Quem gere o Adminer deve passar à versão 6.3.4 e, no Docker, recriar o contentor. Limite o acesso ao login.
fontes:
- nome: The Hacker News
  url: https://thehackernews.com/2026/12/adminer-fixes-critical-pre-auth-rce.html
- nome: Aviso de segurança do Adminer (GitHub)
  url: https://github.com/vrana/adminer/security/advisories/GHSA-ppcf-545x-q33p
---

O Adminer, uma ferramenta usada para gerir bases de dados através do navegador, tem uma falha crítica que deixa um visitante sem conta executar código no servidor através da página de login. A nota é 9,8 em 10. O programador lançou a versão 6.3.4 com a correcção.

## O que se sabe

A falha está na forma como o Adminer liga à base de dados PostgreSQL: abre a ligação ao servidor que o visitante indica antes de verificar a senha. Por isso, uma senha forte não trava o ataque. Todas as versões até à 6.3.3 estão afectadas.

O ataque publicado precisa de quatro condições: o suporte pdo_pgsql instalado, o servidor poder ligar-se a um endereço do atacante, a pasta temporária permitir executar programas e o OpenSSL 3.x com suporte de motores. As imagens oficiais 6.x do Docker instalam esse suporte.

## O que está confirmado e o que não está

Segundo o The Hacker News, até à publicação não havia ataques conhecidos a instalações reais, mas o aviso de segurança inclui uma demonstração funcional. A falha ainda não tem número CVE e está registada como GHSA-ppcf-545x-q33p.

## O que fazer

Quem usa o Adminer deve substituir o ficheiro pela versão 6.3.4 ou superior. No Docker, a imagem oficial ainda apontava para a versão 6.3.2 na tarde de 25 de Dezembro, por isso é preciso confirmar a versão dentro do contentor e recriá-lo. Até actualizar, limite quem pode aceder à página de login.
