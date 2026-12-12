---
titulo: "Microsoft corrige à pressa outra falha já atacada"
resumo: "Na sexta-feira, a Microsoft lançou uma correcção de emergência para uma falha nos servidores de sites do Windows (IIS), que os hackers já estão a usar."
data: 2026-12-12
nivel: CRÍTICO
tema: ciberseguranca
ilustracao: cloud
caixa: O QUE FAZER
acao: "Quem gere servidores Windows com sites deve instalar já a correcção. Quem só usa o computador não precisa de agir."
fontes:
  - nome: "The Hacker News: Microsoft Issues Emergency Patch for Another Actively Exploited IIS RCE Vulnerability"
    url: https://thehackernews.com/2026/12/microsoft-releases-emergency-patch-for.html
  - nome: "SecurityWeek: Microsoft Ships Out-of-Band Fix for Another Exploited IIS Flaw"
    url: https://www.securityweek.com/microsoft-ships-out-of-band-fix-for-another-exploited-iis-flaw/
---

A Microsoft lançou na sexta-feira, 11 de Dezembro, uma correcção de emergência para uma falha grave no IIS, o programa do Windows que põe sites a funcionar. A empresa confirma que a falha (CVE-2026-105519) já está a ser usada por hackers, embora não tenha dado detalhes sobre os ataques. É a segunda falha do IIS e do ASP.NET explorada em poucos dias, depois da NemesIIS.

## O que se passa

A falha tem nota 8,1 em 10. Um atacante, sem senha e sem precisar que alguém clique em nada, pode enviar um pedido preparado pela Internet. Conforme a configuração do servidor, isso pode servir para entrar em áreas protegidas de um site, ver informação sensível, deixar o servidor fora de serviço ou até executar programas nele.

Há uma condição: o site tem de usar o login por formulário do ASP.NET, a tecnologia da Microsoft para fazer sites, com áreas de acesso restrito. A Microsoft lembra que nem todos os servidores estão configurados assim.

## Quem está em risco

A Censys, empresa que analisa a Internet, conta cerca de 2 milhões de servidores IIS visíveis. Destes, perto de 72 mil mostram um login compatível com o tipo de configuração afectada. A Censys sublinha que isto não prova que estejam vulneráveis, mas dá uma ideia da escala.

A CISA, a agência de cibersegurança dos EUA, juntou a falha à lista de falhas já atacadas e deu às agências federais até 13 de Dezembro para a corrigirem.

## O estado actual

A correcção já está disponível para as versões suportadas do Windows e do Windows Server. A Microsoft recomenda instalá-la quanto antes, reiniciar e confirmar que ficou instalada. Quem suspeitar de uma intrusão em servidores com ASP.NET deve também trocar as chaves de segurança do servidor (as chamadas machine keys).

Entretanto, a NemesIIS continua a fazer estragos: a empresa Huntress contou 3.247 servidores afectados até 10 de Dezembro.

## E em Angola?

Bancos, empresas, institutos e serviços públicos angolanos também usam servidores Windows para os seus sites. As equipas de informática devem verificar se instalaram a correcção. Quem apenas visita sites ou usa o computador em casa não precisa de fazer nada.
