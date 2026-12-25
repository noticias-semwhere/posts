---
nome: Falha na Trellix HX
codigo: CVE-2026-13403
categoria: Comando remoto
severidade: CRÍTICA
nota: "10,0"
data: '2026-12-25'
noticia: falha-maxima-da-trellix-ja-e-usada-em-ataques
resumo: Três falhas graves nos aparelhos Trellix HX, uma com nota 10, permitem tomar o controlo sem senha e já foram atacadas.
linhas:
- rotulo: Revelada
  texto: A Trellix confirmou os ataques a 5 de Dezembro e as agências europeias avisaram a 24 de Dezembro
- rotulo: Onde está
  texto: Aparelhos Trellix HX ligados à Internet, em especial a consola de gestão
- rotulo: O que faz
  texto: Permite correr comandos na consola sem pedir senha e contornar o controlo de acesso
- rotulo: Alvos
  texto: Clientes com a consola HX acessível a partir da Internet
- rotulo: Ataques
  texto: 'Sim: a Trellix recebeu relatos de ataques de um pequeno número de clientes'
- rotulo: Correcção
  texto: Actualizações da Trellix, incluindo HX-DMZ HF1 para aparelhos na zona desmilitarizada
acao: Instale a correcção, tire a consola da Internet, limite o acesso a endereços de confiança e peça à Trellix os sinais de ataque.
fontes:
- nome: 'The Hacker News: Attackers Exploit 3 Critical Trellix HX Flaws'
  url: https://thehackernews.com/2026/12/attackers-exploit-3-critical-trellix-hx.html
- nome: 'SecurityWeek: Critical Trellix Vulnerabilities Linked to Zero-Day Attacks'
  url: https://www.securityweek.com/critical-trellix-vulnerabilities-linked-to-zero-day-attacks/
---

A Trellix HX é um conjunto de aparelhos de protecção para computadores de empresas. Três falhas graves na sua consola de gestão, identificadas como CVE-2026-107101, CVE-2026-107105 e CVE-2026-13403, já foram usadas em ataques. Esta ficha refere a de nota máxima (CVE-2026-13403, nota 10,0): permite a quem não tem conta correr comandos na consola. Os outros dois códigos têm nota 9,2 e permitem contornar a autorização. A Trellix publicou correcções e pede que sejam instaladas já.
