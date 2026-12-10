---
titulo: Hackers já atacam nova falha grave da Microsoft
resumo: Horas depois de a Microsoft a corrigir, a falha NemesIIS no ASP.NET já está a ser usada contra servidores de sites. A Huntress contou cerca de 400 servidores atingidos em 200 organizações.
data: 2026-12-10
nivel: CRÍTICO
tema: ciberseguranca
ilustracao: cloud
caixa: O QUE FAZER
acao: Quem gere sites em servidores Windows com IIS deve instalar já a correcção de Dezembro e reiniciar o servidor. O utilizador comum não precisa de fazer nada.
fontes:
  - nome: "The Hacker News: Critical ASP.NET NemesIIS Flaw Draws Exploitation Attempts Just Hours After Disclosure"
    url: https://thehackernews.com/2026/12/critical-aspnet-nemesiis-flaw-draws.html
  - nome: "SecurityWeek: Microsoft 'NemesIIS' Vulnerability Exploited Within Hours of Disclosure"
    url: https://www.securityweek.com/microsoft-nemesiis-vulnerability-exploited-within-hours-of-disclosure/
---
Poucas horas depois de a Microsoft publicar a correcção, os hackers começaram a atacar uma falha grave no ASP.NET clássico, a tecnologia usada por muitos sites que correm em servidores Windows com o programa IIS. A falha recebeu o nome NemesIIS (CVE-2026-142748) e tem nota 9,8 em 10. Os ataques foram confirmados pelas empresas de segurança watchTowr, Huntress, Previdian e Defused Cyber.

## O que se passa

A falha permite que alguém, sem conta nem senha, envie um único pedido pela Internet e ponha o servidor a cumprir as suas ordens, com as mesmas permissões do site atacado. Foi descoberta pela Searchlight Cyber, com a ajuda de modelos de inteligência artificial da OpenAI, e corrigida nas actualizações de Dezembro da Microsoft.

No início, os atacantes limitavam-se a testar se os servidores estavam vulneráveis. A Previdian registou 126 tentativas vindas de 16 endereços diferentes. Pouco depois, segundo a watchTowr, a actividade passou a ataques em massa, com cada vez mais servidores a executar comandos dos hackers.

## Quem está em risco

A Huntress encontrou cerca de 400 servidores atingidos em 200 organizações. Nesses casos, os atacantes confirmaram que conseguiam dar ordens ao servidor e correram comandos para reconhecer o terreno. Ainda não foram vistos roubos de dados nem saltos para outros computadores da rede.

O número de alvos possíveis é grande: a VulnCheck conta pelo menos 2,2 milhões de servidores com IIS e ASP.NET visíveis na Internet, incluindo mais de 111 mil servidores de e-mail Exchange e cerca de 6 mil SharePoint. As versões modernas (.NET 5 ou mais recente e .NET Core) não são afectadas.

## E em Angola?

Bancos, empresas públicas, escolas e lojas online que usam servidores Windows para os seus sites podem estar expostos. Os técnicos devem instalar a correcção, reiniciar os servidores e procurar sinais de ataque: a Huntress explica que cada tentativa faz o IIS abrir duas vezes o programa vbc.exe. Também convém confirmar com os fornecedores de programas feitos em ASP.NET se precisam de actualizações próprias. Para o cidadão comum não há nada a fazer.
