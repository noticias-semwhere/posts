---
titulo: Registo Ansible Galaxy invadido e desligado
resumo: Hackers carregaram no Ansible Galaxy código feito para roubar credenciais. O site está offline desde sábado. Não está confirmado que algum acesso do GitHub tenha sido roubado.
data: '2026-12-29'
nivel: ALTO
tema: ciberseguranca
ilustracao: cadeia
caixa: O QUE FAZER
acao: Quem entrou no Galaxy com o GitHub deve retirar o acesso da app Ansible Galaxy nas definições do GitHub.
fontes:
- nome: 'The Hacker News: Hackers Breached Ansible Galaxy and Planted Code Targeting Users'' GitHub OAuth Tokens'
  url: https://thehackernews.com/2026/12/hackers-breached-ansible-galaxy-and.html
- nome: 'Lava Security: Ansible Galaxy compromise'
  url: https://lava.security/blog/ansible-galaxy-compromise
- nome: 'The Next Web: Ansible Galaxy was breached weeks ago, security firm Lava says'
  url: https://thenextweb.com/news/ansible-galaxy-breach-lava-security-red-hat-offline
---

O Ansible Galaxy, o registo público onde equipas descarregam código de automação, foi invadido. Os atacantes carregaram colecções feitas para correr nos servidores do próprio Galaxy e roubar credenciais. O site foi desligado no sábado, 26 de Dezembro, e continuava offline na segunda-feira.

## O que se sabe
Segundo a StepSecurity, a última colecção carregada consultava a base de dados do Galaxy à procura de tokens OAuth do GitHub, as chaves criadas quando alguém entra no Galaxy com a conta do GitHub. Ainda não está confirmado que algum token tenha sido roubado ou usado. A Lava Security descobriu o problema e avisou a Red Hat no mesmo dia. Descreve-o como uma falha zero-day crítica, isto é, desconhecida do fabricante, e mantém os detalhes técnicos em reserva.

## A cronologia
Entre as 09:11 e as 09:22 (UTC) de 7 de Dezembro, 14 colecções foram carregadas a partir de um único espaço de nomes. As primeiras colhiam variáveis de ambiente, chaves da AWS e tokens do Kubernetes. A equipa do Ansible tirou o Galaxy do ar, mudou as credenciais e terminou todas as sessões. Os lançamentos do Ansible 15.2.0 e do community.general 14.2.0 ficaram bloqueados até o Galaxy voltar.

## O que está confirmado e o que não está
A Red Hat investiga o caso e confirmou a paragem do site. Não foi encontrado nenhum servidor externo de comando, nem sinais de que o código tenha enviado dados para fora. A análise de 1.026 versões de 318 colecções encontrou 16 substituições de versões já publicadas. Sete foram explicadas e nove não, por isso não podem ser dadas como limpas nem como maliciosas.

## O que fazer
Quem alguma vez entrou no Galaxy com o GitHub deve retirar o acesso da aplicação "Ansible Galaxy" nas definições do GitHub, em Applications e Authorized OAuth Apps, mesmo que não tenha descarregado nada este mês. As equipas devem trocar os tokens de publicação, verificar o que descarregaram desde 7 de Dezembro e comparar as colecções instaladas com cópias de confiança.

## E em Angola?
Empresas angolanas que automatizam servidores com Ansible devem seguir estes passos, sobretudo em ambientes de produção.
