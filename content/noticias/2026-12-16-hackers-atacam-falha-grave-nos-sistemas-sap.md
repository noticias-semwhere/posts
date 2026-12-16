---
titulo: Hackers atacam falha de gravidade máxima no SAP NetWeaver
resumo: "A Onapsis detectou ataques automáticos a uma falha no SAP NetWeaver que permite entrar como qualquer utilizador sem senha. A correcção existe desde Novembro."
data: 2026-12-16
nivel: CRÍTICO
tema: ciberseguranca
ilustracao: vpn
caixa: O QUE FAZER
acao: Quem gere sistemas SAP deve instalar a correcção de Novembro (CVE-2026-120017) e rever os registos de entradas em contas de administração. O utilizador comum não precisa de agir.
fontes:
  - nome: "SecurityWeek: Max-Severity SAP NetWeaver Vulnerability Exploited in Attacks"
    url: https://www.securityweek.com/max-severity-sap-netweaver-vulnerability-exploited-in-attacks/
  - nome: "Action1: CVE-2026-120017 – SAP NetWeaver and ABAP Platform"
    url: https://www.action1.com/vulnerabilities/cve-2026-120017/
---
Hackers estão a atacar uma falha de gravidade máxima no SAP NetWeaver, o sistema de gestão usado por muitas grandes empresas para contabilidade, recursos humanos, stocks e vendas. Segundo a SecurityWeek, a Onapsis, empresa especializada na segurança de sistemas SAP, viu na última semana ataques automáticos à falha CVE-2026-120017, cerca de um mês depois de a SAP ter publicado a correcção.

## O que se passa

A falha está na parte do NetWeaver AS ABAP que permite entrar com uma só conta em vários serviços (o início de sessão único por SAML). Quando recebe a resposta que confirma quem é o utilizador, o sistema não verifica a assinatura digital dessa resposta. É como um porteiro que aceita qualquer cartão de identificação sem confirmar se é verdadeiro.

Na prática, um atacante que consiga chegar a esse serviço pela rede e conheça o nome de um utilizador existente pode fingir ser essa pessoa, incluindo administradores, sem precisar de senha.

## O que viram os investigadores

A Onapsis descreve ataques automáticos: os atacantes consultaram as informações públicas do serviço de autenticação, pediram o painel de entrada Fiori e enviaram respostas de autenticação falsas, sem assinatura, a tentar entrar em contas de administração como SAP* e DDIC. A empresa não refere entradas bem-sucedidas nem viu código de ataque publicado na Internet.

## Quem está em risco

Estão em risco as empresas que usam SAP NetWeaver AS ABAP com o início de sessão SAML activo e que ainda não instalaram o pacote de correcções de Novembro de 2026. A SAP não deu uma lista detalhada das versões afectadas no aviso citado.

## E em Angola?

O SAP é usado por grandes empresas e instituições angolanas, sobretudo nos sectores do petróleo, da banca, das telecomunicações e da distribuição. Uma entrada como administrador num destes sistemas pode dar acesso a dados de clientes, salários e pagamentos. As equipas de informática devem confirmar que a correcção está instalada, limitar o acesso ao serviço de autenticação a partir da Internet e rever os registos de entrada nas contas de administração. Os clientes e trabalhadores destas empresas não precisam de fazer nada.
