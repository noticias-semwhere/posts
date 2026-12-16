---
nome: Falha no SAP NetWeaver
codigo: CVE-2026-120017
categoria: Falha · SAP NetWeaver
severidade: CRÍTICA
nota: "10,0"
data: 2026-12-16
noticia: hackers-atacam-falha-grave-nos-sistemas-sap
resumo: "Falha de gravidade máxima no início de sessão SAML do SAP NetWeaver AS ABAP que permite entrar como qualquer utilizador sem senha. A Onapsis já viu ataques automáticos."
linhas:
  - rotulo: Revelada
    texto: Corrigida pela SAP no pacote mensal de correcções de Novembro de 2026.
  - rotulo: Onde está
    texto: SAP NetWeaver AS ABAP, no serviço de início de sessão único por SAML 2.0 (Assertion Consumer Service e serviços ICF com SAML activo).
  - rotulo: O que faz
    texto: O sistema não verifica a assinatura das respostas de autenticação, por isso um atacante pode fingir ser qualquer utilizador, incluindo administradores, sem senha.
  - rotulo: Alvos conhecidos
    texto: Empresas com SAP NetWeaver e início de sessão SAML activo; os ataques visaram contas de administração como SAP* e DDIC.
  - rotulo: Ataques
    texto: A Onapsis viu ataques automáticos na semana anterior a 16 de Dezembro, cerca de um mês depois da correcção; não confirmou entradas bem-sucedidas.
  - rotulo: Correcção
    texto: Sim, no pacote de correcções de Novembro de 2026 da SAP.
acao: Equipas de informática com SAP devem aplicar já a correcção e rever as entradas em contas de administração. O utilizador comum não precisa de fazer nada.
fontes:
  - nome: "SecurityWeek: Max-Severity SAP NetWeaver Vulnerability Exploited in Attacks"
    url: https://www.securityweek.com/max-severity-sap-netweaver-vulnerability-exploited-in-attacks/
---
Para explorar a falha, o atacante só precisa de chegar pela rede ao serviço de autenticação SAML ou a um serviço ICF com SAML activo e de saber o nome de um utilizador existente. Nos ataques observados pela Onapsis, os atacantes consultaram primeiro as informações públicas do serviço SAML, pediram o painel Fiori e depois enviaram respostas de autenticação forjadas e sem assinatura. A SecurityWeek classifica a falha como de gravidade máxima; não foi indicado um nome próprio para ela nem a lista detalhada de versões afectadas.
