---
titulo: Hackers usam nova falha nos servidores web da Microsoft (IIS2Bleed)
resumo: A Microsoft confirmou que a falha IIS2Bleed, nos servidores web do Windows, já está a ser usada em ataques. A falha deixa ler memória com chaves secretas e foi corrigida a 8 de Dezembro.
data: 2026-12-17
nivel: CRÍTICO
tema: ciberseguranca
ilustracao: firewall
caixa: O QUE FAZER
acao: Quem gere servidores Windows com IIS deve instalar a correcção de Dezembro, procurar sinais de intrusão e trocar as chaves e senhas guardadas no servidor. O utilizador comum não precisa de agir.
fontes:
  - nome: "SecurityWeek: Microsoft Flags In-the-Wild Exploitation of IIS2Bleed Vulnerability"
    url: https://www.securityweek.com/microsoft-flags-in-the-wild-exploitation-of-iis2bleed-vulnerability/
---
A Microsoft actualizou a 16 de Dezembro o aviso sobre a falha IIS2Bleed (CVE-2026-145705) para dizer que tem "provas fiáveis" de que já está a ser usada em ataques. A falha está no HTTP.sys, uma peça do Windows usada pelos servidores web IIS, e foi corrigida na actualização mensal de 8 de Dezembro. A CISA, a agência de cibersegurança dos EUA, deu às agências federais até 19 de Dezembro para a corrigirem.

## O que se passa

A falha tem nota 7,5 em 10. Permite a alguém na Internet, sem senha, ler partes da memória do servidor. Os investigadores que a descobriram, da HWG Sababa e da Equixly, mostraram que dessa memória podem sair chaves secretas usadas pelos sites (machineKeys), senhas de ligação a bases de dados e até páginas de outros utilizadores. Com essas chaves, um atacante pode depois passar a executar comandos no servidor. A falha também pode fazer o servidor ir abaixo.

Os detalhes técnicos e uma demonstração foram publicados a 8 de Dezembro. Segundo a ConnectWise, os hackers começaram a procurar servidores vulneráveis a 11 de Dezembro.

## Quem está em risco

Estão em risco os servidores web Windows de empresas e governos que ainda não instalaram a actualização de Dezembro. Esta falha junta-se à NemesIIS, outra falha grave nos mesmos servidores, já usada para invadir milhares de sistemas, incluindo um do Departamento de Justiça dos EUA. O mesmo tipo de chave secreta está em jogo nos dois casos.

## O que fazer

A recomendação é instalar a correcção quanto antes. Se não for possível, os técnicos podem desligar temporariamente os protocolos HTTP/2 e HTTP/3 no HTTP.sys, sabendo que alguns serviços podem deixar de funcionar. Depois, convém procurar sinais de intrusão, trocar as chaves e senhas que possam ter sido expostas e limitar o acesso aos servidores IIS a redes de confiança. Quem só visita sites não precisa de fazer nada.
