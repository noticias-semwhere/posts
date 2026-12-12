---
nome: "Falha no IIS"
codigo: CVE-2026-105519
categoria: "Falha · IIS"
severidade: ALTA
nota: "8,1"
data: 2026-12-12
noticia: microsoft-corrige-a-pressa-outra-falha-ja-atacada
resumo: "Falha no servidor de sites do Windows já usada por hackers. A Microsoft lançou uma correcção de emergência a 11 de Dezembro."
linhas:
  - rotulo: "Revelada"
    texto: "11 de Dezembro de 2026, pela Microsoft, numa correcção de emergência fora do calendário habitual. Créditos a Kyle Huang e Yizhou Feng (Microsoft) e Yangzheng Li."
  - rotulo: "Onde está"
    texto: "IIS (Internet Information Services), o servidor de sites do Windows e do Windows Server, nas versões ainda suportadas."
  - rotulo: "O que faz"
    texto: "Um pedido preparado, sem senha e sem acção da vítima, pode contornar restrições de acesso, expor dados, deixar o servidor fora de serviço ou executar código."
  - rotulo: "Alvos conhecidos"
    texto: "Sites que usam login por formulário do ASP.NET com áreas restritas. A Censys estima cerca de 72 mil servidores com este tipo de login, sem confirmar que estejam vulneráveis."
  - rotulo: "Ataques"
    texto: "A Microsoft confirma exploração activa, sem detalhes. A CISA juntou a falha à lista KEV, com prazo até 13 de Dezembro para as agências federais dos EUA."
  - rotulo: "Correcção"
    texto: "Disponível desde 11 de Dezembro para as versões suportadas. Instalar, reiniciar e confirmar a instalação."
acao: "Quem gere servidores IIS deve instalar já a correcção e reiniciar. O utilizador comum não precisa de agir."
fontes:
  - nome: "The Hacker News: Microsoft Issues Emergency Patch for Another Actively Exploited IIS RCE Vulnerability"
    url: https://thehackernews.com/2026/12/microsoft-releases-emergency-patch-for.html
  - nome: "SecurityWeek: Microsoft Ships Out-of-Band Fix for Another Exploited IIS Flaw"
    url: https://www.securityweek.com/microsoft-ships-out-of-band-fix-for-another-exploited-iis-flaw/
---

A falha resulta de uma resolução incorrecta de caminhos equivalentes no IIS (improper resolution of path equivalence), com nota CVSS 8,1. Só é explorável quando a aplicação usa autenticação por formulários do ASP.NET e restrições de acesso configuradas num endereço protegido. Em caso de suspeita de intrusão em servidores com ASP.NET clássico no .NET Framework, a Microsoft recomenda trocar as machine keys. A falha surge poucos dias depois da NemesIIS (CVE-2026-142748, nota 9,8), que a Huntress já viu em 3.247 servidores até 10 de Dezembro.
