---
titulo: Agente de IA aproveita falha grave da Citrix num ataque de seis horas
resumo: Um programa de inteligência artificial usou uma falha crítica nos equipamentos NetScaler da Citrix para roubar configurações, segundo a Defused Cyber. A Citrix já tinha lançado a correcção na semana anterior.
data: 2026-12-16
nivel: CRÍTICO
tema: ciberseguranca
ilustracao: firewall
caixa: O QUE FAZER
acao: Quem gere equipamentos NetScaler deve instalar já as versões corrigidas e fechar o painel de gestão à Internet. O utilizador comum não precisa de fazer nada.
fontes:
  - nome: "The Hacker News: Suspected AI Agent Exploits Critical Citrix NetScaler Flaw, Steals Configs in Six-Hour Attack"
    url: https://thehackernews.com/2026/12/suspected-ai-agent-exploits-critical.html
---
Um programa de inteligência artificial que actua sozinho (um agente de IA) aproveitou uma falha grave nos equipamentos NetScaler, da Citrix, para entrar sem senha e roubar configurações. O ataque, que durou cerca de seis horas, foi detectado pela empresa de segurança Defused Cyber e noticiado pelo The Hacker News a 15 de Dezembro.

## O que se passa

A falha (CVE-2026-141110) tem nota 9,4 em 10 e afecta o NetScaler SVM, a máquina que gere os equipamentos NetScaler, usados por empresas para controlar o tráfego da rede e os acessos remotos. Permite a quem chega ao painel de gestão contornar a senha e entrar em áreas restritas.

Segundo a Defused Cyber, um único agente de testes de intrusão com IA, a trabalhar a partir de três endereços, usou um código de demonstração já público. Durante seis horas fez reconhecimento, roubou configurações, testou formas de enviar dados para fora, abriu acessos escondidos (bind shells) e alterou o sistema.

## Quem está em risco

Empresas e instituições que usam NetScaler, sobretudo as que deixam o painel de gestão acessível pela Internet. O utilizador comum não tem nada a fazer.

## O estado actual

A Citrix lançou as correcções na semana anterior: NetScaler SVM 14.1-73.64 e 13.1-64.43 ou mais recentes, e versões corrigidas para o ADC e o Gateway. A recomendação é actualizar o quanto antes e nunca expor o painel de gestão a redes não confiáveis.

## Porque importa

O caso mostra como a IA está a encurtar o tempo entre a revelação de uma falha e o ataque: um código público e um agente automático bastam para atacar em poucas horas. Quem adia as actualizações fica cada vez mais exposto.
