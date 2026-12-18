---
titulo: Hackers já atacam falha grave na plataforma da ServiceNow
resumo: A ServiceNow confirmou ataques limitados a uma falha que deixa um estranho correr programas na sua plataforma sem precisar de senha. A empresa já corrigiu os serviços na nuvem.
data: 2026-12-18
nivel: CRÍTICO
tema: ciberseguranca
ilustracao: cloud
caixa: O QUE FAZER
acao: Quem instala a ServiceNow nos próprios servidores deve aplicar já a correcção indicada no aviso KB3241765. O utilizador comum não precisa de fazer nada.
fontes:
  - nome: "The Hacker News: Critical ServiceNow AI Platform Bug Exploited in Attacks Allows Unauthenticated Code Execution"
    url: https://thehackernews.com/2026/12/critical-servicenow-ai-platform-bug.html
---
A ServiceNow, plataforma que grandes empresas e governos usam para gerir pedidos internos, apoio informático e recursos humanos, confirmou que hackers atacaram uma falha grave antes de ela ser corrigida. A falha (CVE-2026-138442) tem nota 9,3 em 10 e permite a alguém sem conta nem senha fugir às regras de segurança da plataforma e correr os seus próprios programas. A notícia foi divulgada a 18 de Dezembro pelo The Hacker News, com base no aviso da própria empresa.

## O que se passa

A ServiceNow AI Platform tem uma espécie de "caixa fechada" (sandbox) onde correm pequenos programas de automatização. A falha permite sair dessa caixa. Na prática, é como se alguém de fora conseguisse entrar no escritório sem cartão de acesso e mexer nos computadores. A empresa diz ter detectado "exploração limitada" antes da correcção e avisou directamente os clientes afectados. Não revelou quantas organizações foram atingidas, nem se os ataques tiveram sucesso.

## Quem está em risco

Estão em causa as versões Zurich, Australia e Brazil da plataforma. A ServiceNow já aplicou a correcção nos serviços que gere na nuvem. Os clientes que instalam a plataforma nos próprios servidores, e os parceiros que a gerem por eles, têm de instalar as actualizações. O mesmo aviso corrige mais duas falhas: uma de controlo de acesso (nota 6,9) e outra que permite inserir código malicioso em páginas (nota 8,7).

## Porque importa

Plataformas como a ServiceNow guardam muita informação interna: pedidos de funcionários, dados de clientes e acessos a outros sistemas. Uma falha que não exige senha é das mais procuradas pelos hackers, porque dá entrada directa. Por isso, as equipas de informática devem tratar esta correcção como urgente. Para o cidadão comum não há nada a fazer, mas os serviços que usa no dia-a-dia, como bancos e operadoras, podem depender destas plataformas.
