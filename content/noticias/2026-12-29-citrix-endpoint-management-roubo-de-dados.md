---
titulo: 'Citrix: hacker roubou dados na nuvem'
resumo: Um atacante entrou no Citrix Endpoint Management a 24 de Dezembro e copiou dados de clientes, incluindo senhas e chaves. A Citrix pede a todos que mudem as credenciais.
data: '2026-12-29'
nivel: ALTO
tema: ciberseguranca
ilustracao: fuga-dados
caixa: O QUE FAZER
acao: Empresas que usam o serviço devem mudar todas as senhas, chaves e certificados nele guardados.
fontes:
- nome: 'The Hacker News: Citrix Says Hacker Stole Customer Data in Endpoint Management Cloud Breach'
  url: https://thehackernews.com/2026/12/citrix-says-hacker-stole-customer-data.html
---

A Citrix confirmou que um atacante entrou no Citrix Endpoint Management (CEM), um serviço na nuvem que as empresas usam para gerir os telemóveis e computadores dos funcionários, e copiou dados de clientes. A intrusão ocorreu a 24 de Dezembro e a empresa anunciou-a a 28.

## O que foi roubado
Segundo a Citrix, os dados incluem nomes de utilizadores, e-mails e números de telemóvel, detalhes dos dispositivos (com o histórico de localização) e configurações de directório. Há também credenciais, chaves, certificados e tokens guardados no serviço. A empresa trata como expostas todas as credenciais e chaves de um cliente afectado, mesmo as cifradas.

## Como entrou
O atacante aproveitou a falha CVE-2026-90436, no Apache Axis 1.4, um componente antigo que o serviço usava. A falha foi divulgada a 6 de Novembro e a CISA, a agência de cibersegurança dos EUA, deu-lhe nota 9,8 em 10 a 18 de Novembro. Já havia ataques noutros produtos. A intrusão aconteceu 48 dias depois da divulgação.

## O que a Citrix fez e o que pede
A empresa revogou o acesso do atacante, isolou os servidores para análise, reconstruiu o serviço em servidores novos e corrigiu o componente. Pede a todos os clientes, mesmo aos que não contactou, que mudem chaves e tokens, renovem certificados, redefinam as senhas do Active Directory, do Microsoft Entra ID, do Wi-Fi e da VPN, e procurem actividade estranha desde 24 de Dezembro. Os utilizadores devem também ser avisados de possíveis mensagens de burla que usem os seus nomes ou números.

## O que não se sabe
Não se sabe quantas organizações foram afectadas, se o atacante conseguiu decifrar os dados nem quem está por trás. Segundo a Citrix, os servidores instalados nas próprias empresas (XenMobile Server) não foram usados no roubo, mas devem receber as correcções.

## E em Angola?
Empresas e instituições angolanas que usem o serviço devem seguir a lista da Citrix. Quem trabalha numa organização afectada deve desconfiar de mensagens inesperadas que mencionem o seu nome ou número de telemóvel.
