---
nome: Falha no NetScaler
codigo: CVE-2026-141110
categoria: "Falha · NetScaler"
severidade: CRÍTICA
nota: "9,4"
data: 2026-12-16
noticia: agente-de-ia-ataca-falha-da-citrix
resumo: Falha crítica no NetScaler SVM, da Citrix, que deixa entrar no painel de gestão sem senha. Já foi usada por um agente de inteligência artificial para roubar configurações.
linhas:
  - rotulo: Revelada
    texto: Na semana anterior a 15 de Dezembro de 2026, num aviso de segurança da Citrix com as respectivas correcções.
  - rotulo: Onde está
    texto: NetScaler SVM, a máquina que gere os equipamentos NetScaler; a Citrix lançou também versões corrigidas do NetScaler ADC e do Gateway.
  - rotulo: O que faz
    texto: Permite a um atacante sem conta contornar a senha e entrar em áreas restritas do equipamento, desde que chegue ao painel de gestão.
  - rotulo: Alvos conhecidos
    texto: Empresas e instituições que usam NetScaler para gerir o tráfego da rede e os acessos remotos, sobretudo com o painel exposto à Internet.
  - rotulo: Ataques
    texto: "Sim. A Defused Cyber detectou um agente de testes de intrusão com IA que, em cerca de seis horas, roubou configurações e alterou o sistema."
  - rotulo: Correcção
    texto: "Sim, desde a semana anterior: NetScaler SVM 14.1-73.64 e 13.1-64.43 ou mais recentes, e versões corrigidas do ADC e do Gateway."
acao: Quem gere NetScaler deve actualizar já e fechar o painel de gestão à Internet. O utilizador comum não precisa de fazer nada.
fontes:
  - nome: "The Hacker News: Suspected AI Agent Exploits Critical Citrix NetScaler Flaw, Steals Configs in Six-Hour Attack"
    url: https://thehackernews.com/2026/12/suspected-ai-agent-exploits-critical.html
---
O ataque detectado pela Defused Cyber usou um código de demonstração já público, partiu de três endereços e incluiu testes para enviar dados para fora e a abertura de acessos escondidos (bind shells). Para ser explorada, a falha exige acesso ao painel de gestão do SVM, por isso restringir esse painel a redes internas reduz muito o risco, mesmo antes da actualização. Na mesma semana, a Citrix corrigiu outras falhas críticas do NetScaler que podiam permitir executar código e contornar a autenticação.
