---
nome: Falha no Azure APIM
codigo: CVE-2026-139934
categoria: Falha · Azure
severidade: CRÍTICA
nota: "9,8"
data: 2026-12-05
noticia: eua-alertam-para-falhas-ja-atacadas-no-azure
resumo: Uma falha no Azure API Management Classic, da Microsoft, deixa estranhos fazer operações de administrador sem senha. Já foi usada contra empresas de energia na Noruega.
linhas:
  - rotulo: Revelada
    texto: Corrigida pela Microsoft a 19 de Novembro de 2026; descoberta por Bruno Mendes, investigador da Ethiack. A CISA juntou-a à lista de falhas atacadas a 4 de Dezembro.
  - rotulo: Onde está
    texto: Azure API Management (APIM), o serviço da Microsoft que liga e controla as aplicações das empresas. Só o nível Classic é afectado; os níveis v2 e Consumption não.
  - rotulo: O que faz
    texto: Um atacante sem conta nem senha envia pedidos preparados e faz operações de administrador, incluindo ler e gerir segredos (senhas e chaves de acesso a outros sistemas).
  - rotulo: Alvos conhecidos
    texto: Empresas do sector da energia na Noruega, segundo a NSM, a autoridade de segurança norueguesa.
  - rotulo: Ataques
    texto: Confirmados. A NSM revelou os ataques cerca de uma semana antes do aviso da CISA. Não há autores identificados.
  - rotulo: Correcção
    texto: Feita pela Microsoft no próprio serviço a 19 de Novembro, mas não anula credenciais já expostas. É preciso trocar senhas, chaves e segredos do Azure Key Vault ligados ao APIM.
acao: Quem usa o APIM Classic deve trocar todas as senhas e chaves lá guardadas e procurar actividade estranha. O utilizador comum não precisa de agir.
fontes:
  - nome: "The Hacker News: CISA Warns of 3 Critical PingIDM and Azure API Management Flaws Under Active Exploitation"
    url: https://thehackernews.com/2026/12/cisa-warns-of-3-critical-pingidm-and.html
---
O mesmo aviso da CISA inclui duas falhas no PingIDM, o antigo ForgeRock Identity Management (CVE-2026-80325 e CVE-2026-80326, ambas com nota 9,3), também descobertas por Bruno Mendes. Ao contrário da falha do Azure, estas exigem uma conta no sistema: a primeira deixa correr comandos no servidor através da validação de políticas e a segunda permite a um utilizador com poucas permissões ganhar privilégios ao copiar objectos geridos. Nem a CISA nem a Ping Identity divulgaram sinais de ataque ou vítimas. As agências federais dos EUA têm até 7 de Dezembro para corrigir as três falhas.
