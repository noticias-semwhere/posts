---
titulo: Versão oficial de ferramenta do Zotero trazia vírus escondido
resumo: Hackers usaram a conta roubada do autor para publicar uma versão com vírus da ferramenta que liga o Zotero a assistentes de IA. O vírus atacava computadores Windows e Mac.
data: 2026-12-15
nivel: ALTO
tema: ciberseguranca
ilustracao: cadeia
caixa: O QUE FAZER
acao: Quem instalou a versão 0.18.1 do zotero-mcp-server deve voltar à 0.18.0 e trocar, a partir de um computador limpo, todas as senhas e chaves a que a máquina tinha acesso.
fontes:
  - nome: "The Hacker News: Official Zotero MCP Server Release Hijacked to Deliver Malware for Windows and macOS"
    url: https://thehackernews.com/2026/12/official-zotero-mcp-server-release.html
---
Hackers usaram a conta roubada do autor do zotero-mcp-server para publicar, a 10 de Dezembro, uma versão com vírus desta ferramenta, que permite a assistentes de inteligência artificial consultar o Zotero, um programa muito usado por estudantes e investigadores para organizar referências. O ataque foi analisado pelas empresas de segurança StepSecurity, Socket e SafeDep.

## O que se passou

A versão 0.18.1 foi colocada no local oficial de publicação do projecto no GitHub, sem o conhecimento do autor. Trazia escondido um programa que descarregava outro vírus. A ferramenta tem mais de 10 mil downloads por semana no PyPI, o repositório de pacotes da linguagem Python. A versão maliciosa já foi retirada do PyPI e uma nova tentativa de publicar outra versão foi bloqueada.

O vírus só arrancava quando a ferramenta era usada a sério por um assistente de IA, e não durante os testes automáticos, para não ser detectado. No Windows, recolhia informação do computador, podia trocar o que estava copiado na área de transferência, tirar capturas de ecrã e copiar ficheiros dos navegadores. No Mac, instalava uma aplicação que permitia aos hackers correr comandos à distância.

## Quem está em risco

Correm risco quem instalou a versão 0.18.1 ou usou as imagens Docker do projecto marcadas como "latest", "main", "0.18" ou "0.18.1". A versão segura mais recente é a 0.18.0.

## Porque importa

Este é mais um ataque à cadeia de fornecimento: em vez de enganar cada vítima, os hackers envenenam um programa de confiança na origem. Os assistentes de IA ligados a outras ferramentas estão a tornar-se um alvo novo. Quem usa estas ferramentas, também em universidades angolanas, deve confirmar as versões instaladas e evitar actualizações automáticas sem verificação.
