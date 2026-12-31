---
titulo: "Falha máxima em agente de IA da ByteDance"
resumo: "Uma falha de gravidade máxima (10 em 10) no agente de IA UI-TARS, da ByteDance, já é atacada. A correcção existe no GitHub, mas nunca chegou aos pacotes npm."
data: 2026-12-31
nivel: CRÍTICO
tema: ciberseguranca
ilustracao: ia
caixa: "O QUE FAZER"
acao: "Quem usa o UI-TARS deve evitar o modo HTTP e a versão npm, que não tem a correcção."
fontes:
  - nome: "SecurityWeek: Critical ByteDance AI Agent Vulnerability Exploited in Attacks"
    url: "https://www.securityweek.com/critical-bytedance-ai-agent-vulnerability-exploited-in-attacks/"
---

Uma falha de gravidade máxima no UI-TARS, um agente de IA de código aberto da ByteDance, a dona do TikTok, já está a ser usada em ataques. A falha (CVE-2026-81735) tem nota 10 em 10 e permite executar comandos no servidor sem pedir credenciais.

## O que se sabe
Segundo a Pluto Security, que descobriu e comunicou a falha em Junho de 2026, os servidores MCP incluídos no UI-TARS-desktop, no modo HTTP, aceitam ligações em todas as interfaces de rede e nunca pedem credenciais. Quem as alcançar pode obter uma consola ou aceder a ficheiros do computador onde o programa corre.

## Porque continua por corrigir
A ByteDance juntou a correcção ao código no GitHub, mas nunca a levou para os pacotes npm, que são os que os programadores instalam. Em três pacotes npm a falha continua por corrigir. O projecto foi arquivado a 9 de Novembro de 2026. Tem mais de 4.100 cópias e 39.600 estrelas no GitHub, ou seja, muita gente o usa.

## O que fazer
Programadores e equipas que usem o UI-TARS devem evitar o modo HTTP, não expor os servidores à rede e não confiar na versão npm. Como o projecto está arquivado, convém planear a troca por uma alternativa mantida.

## O que não está claro
As fontes que lemos não dizem quantas vítimas houve nem quem está por trás dos ataques.
