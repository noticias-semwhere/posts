---
titulo: Hackers entram na W3C e copiam senhas
resumo: A W3C, que define as normas da Web, diz que um intruso entrou pela ferramenta que valida páginas e copiou senhas cifradas. Todas as senhas das contas foram repostas.
data: '2026-12-23'
nivel: ALTO
tema: ciberseguranca
ilustracao: fuga-dados
caixa: O QUE FAZER
acao: Quem tem conta na W3C deve criar nova senha e mudá-la nos sítios onde a repetiu.
fontes:
- nome: 'The Hacker News: Hacker Breaches W3C via Critical HTML Validator Flaw'
  url: https://thehackernews.com/2026/12/hacker-breaches-w3c-via-critical-html.html
- nome: 'W3C: Security incident of 19-20 December 2026'
  url: https://www.w3.org/blog/2026/security-incident-of-19-20-december-2026/
- nome: 'GitHub: Aviso de segurança GHSA-h42g-x9f9-rgvr'
  url: https://github.com/validator/validator/security/advisories/GHSA-h42g-x9f9-rgvr
---

A W3C, a organização que define as normas da Web, repôs as senhas de todas as contas depois de um intruso entrar na sua rede e copiar as senhas cifradas dos utilizadores. A entrada foi feita através do verificador público de páginas HTML da organização.

Segundo a W3C, o atacante entrou no fim da semana passada e andou 32 horas pelos sistemas internos até lhe cortarem o acesso. Um alerta sobre um acesso que a organização não tinha criado levou à descoberta no dia seguinte, e o acesso foi cortado nesse mesmo dia.

## Como entraram
A falha está no Nu HTML Checker, o programa livre por trás do verificador, que outras entidades também podem usar como serviço próprio. Permite que quem consiga enviar pedidos ao serviço corra comandos no servidor, sem senha nem qualquer acção da vítima. Os responsáveis classificam-na como crítica, com nota 9,8 em 10, e identificam-na como GHSA-h42g-x9f9-rgvr, sem número CVE. A correcção chegou na versão 26.12.22.

## O que ficou exposto
O atacante copiou o directório onde ficam as credenciais das contas. A W3C não diz quantas senhas cifradas ele continha. Também leu ou copiou várias caixas de correio de funcionários e da direcção. Bases de dados de membros, documentos internos e código estavam ao alcance, e a organização trata tudo como exposto.

O atacante procurou no correio termos ligados a pagamentos, bancos e moedas digitais, o que a W3C vê como sinal de motivo financeiro. Não há provas de uso indevido, e as especificações publicadas não foram alteradas.

## O que fazer
Quem tem conta deve criar uma nova senha na página de recuperação e mudá-la noutros serviços onde a tenha repetido. Mensagens que peçam pagamentos urgentes ou novos dados bancários em nome da W3C devem ser confirmadas por um canal que já conhece. A organização diz que nunca pede senhas por e-mail. O verificador e mais cinco serviços continuam desligados.

## Para quem usa o verificador
Quem corre o verificador como serviço na sua rede deve actualizar para a versão 26.12.22 e procurar sinais de ataque nos registos. Os responsáveis avisam que um servidor acessível desta forma deve ser tratado como possivelmente comprometido.
