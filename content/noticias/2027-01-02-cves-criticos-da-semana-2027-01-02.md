---
titulo: As 10 falhas mais graves da semana (os CVEs críticos)
resumo: As falhas de segurança mais graves de 27 de Dezembro a 1 de Janeiro, com as já atacadas primeiro. Para cada uma, o que fazer.
data: 2027-01-02
nivel: ALTO
tema: ciberseguranca
ilustracao: cloud
caixa: O QUE FAZER
acao: 'Administradores: confirmar se usam Trellix HX, SonicWall SMA 1000, HaloPSA, PaperCut, GLPI, Movable Type, vCenter ou NetScaler e aplicar as correcções indicadas.'
fontes:
- nome: 'The Hacker News: CISA Flags 8 Actively Exploited Flaws in Trellix HX, VMware vCenter, and PaperCut'
  url: https://thehackernews.com/2026/12/cisa-flags-8-actively-exploited-flaws.html
- nome: 'SecurityWeek: CISA Urges Immediate Patching of Seven Exploited Vulnerabilities'
  url: https://www.securityweek.com/cisa-urges-immediate-patching-of-seven-exploited-vulnerabilities/
- nome: 'The Hacker News: CISA Orders Federal Agencies to Patch HaloPSA by January 3 Amid Active Exploitation'
  url: https://thehackernews.com/2027/01/cisa-orders-federal-agencies-to-patch.html
- nome: 'The Hacker News: Hacker Exploits Critical Citrix NetScaler Flaw to Obtain 94 Unauthorized Sessions in 8 Seconds'
  url: https://thehackernews.com/2026/12/hacker-exploits-critical-citrix.html
- nome: 'CISA: CISA Adds Eight Known Exploited Vulnerabilities to Catalog'
  url: https://www.cisa.gov/news-events/alerts/2026/12/30/cisa-adds-eight-known-exploited-vulnerabilities-catalog
---

Esta lista reúne as falhas de segurança mais graves dos sete dias anteriores, de domingo, 27 de Dezembro, a sexta-feira, 1 de Janeiro. Cada falha tem um código chamado CVE, que serve de número de identificação. A nota CVSS vai de 0 a 10 e mede a gravidade.

## Como foi feita a lista
Primeiro vêm as falhas com ataques confirmados, por inclusão na lista de falhas atacadas da CISA (a agência de cibersegurança dos EUA) ou por aviso do fabricante, e dentro delas a nota mais alta. Depois vêm as que têm ataques só reportados por investigadores. Usámos o The Hacker News e o SecurityWeek. O site da CISA não abriu para leitura directa e o BleepingComputer não respondeu, por isso as datas da CISA vêm dos artigos que a citam. Lemos os artigos, não os avisos completos dos fabricantes. As notas são as que a fonte indica.

Estados: CONFIRMADO quer dizer que a CISA ou o fabricante confirmam. REPORTADO quer dizer que investigadores independentes o dizem. Nenhuma falha aqui é apenas ALEGADA.

## A lista

### 1. Trellix HX Console
- CVE: CVE-2026-13403, nota 10,0. Encadeada com CVE-2026-107101 (9,2) e CVE-2026-107105 (9,2).
- Estado: CONFIRMADO. Ataques: sim.
- Efeito: sem ter conta, um atacante pode contornar o acesso e executar comandos no equipamento. A Trellix disse que as falhas foram usadas como dia zero contra um pequeno número de clientes.
- O que fazer: aplicar as correcções da Trellix. A CISA deu aos organismos federais americanos até 2 de Janeiro.
- Fonte: [The Hacker News](https://thehackernews.com/2026/12/cisa-flags-8-actively-exploited-flaws.html)

### 2. SonicWall SMA 1000
- CVE: CVE-2026-152654, nota 9,8.
- Estado: CONFIRMADO (lista da CISA, 28 de Dezembro). Ataques: sim.
- Efeito: permite entrar sem autorização e ver as configurações do equipamento. A SonicWall corrigiu a falha a 17 de Dezembro e disse ter tido conhecimento de tentativas suspeitas de exploração.
- O que fazer: actualizar o equipamento. A CISA pede análise forense, ou seja, verificar se já houve intrusão.
- Fonte: [SecurityWeek](https://www.securityweek.com/cisa-urges-immediate-patching-of-seven-exploited-vulnerabilities/)

### 3. Nu.Validator (Nu HTML Checker)
- CVE: CVE-2026-161211, nota 9,8 (CVSS 3.1).
- Estado: CONFIRMADO (lista da CISA, 29 de Dezembro). Ataques: sim.
- Efeito: quem não tem conta pode enviar esquemas maliciosos e executar comandos no servidor. Foi usada no ataque de 19 de Dezembro ao W3C.
- O que fazer: instalar a versão 26.12.22, que tem a correcção.
- Fonte: [SecurityWeek](https://www.securityweek.com/cisa-urges-immediate-patching-of-seven-exploited-vulnerabilities/)

### 4. HaloPSA (falha conhecida como Halo2Shell)
- CVE: CVE-2026-160777, nota 9,3 (CVSS v4).
- Estado: CONFIRMADO (lista da CISA, 31 de Dezembro). Ataques: sim.
- Efeito: sem ter conta, um atacante consegue executar operações na base de dados, criar um administrador, repor senhas de administradores e apagar pedidos de suporte. A empresa detectou ataques a instalações próprias que não estavam actualizadas.
- O que fazer: quem tem a sua própria instalação deve aplicar a correcção da Halo. As instâncias alojadas pela Halo já foram corrigidas. Prazo da CISA: 3 de Janeiro.
- Fonte: [The Hacker News](https://thehackernews.com/2027/01/cisa-orders-federal-agencies-to-patch.html)

### 5. Carel boss (sistemas de supervisão)
- CVE: CVE-2026-149358, nota 9,3.
- Estado: CONFIRMADO (lista da CISA, 29 de Dezembro). Ataques: sim.
- Efeito: as credenciais de acesso são previsíveis, e quem chegue à página de gestão sem conta pode entrar como administrador. A Carel avisou a 21 de Dezembro que a falha foi atacada em Novembro.
- O que fazer: actualizar para o Service Pack 1.15.0 (boss, boss one e boss micro) ou para o Service Pack 1.15.0 com a correcção 20260501 (boss mini).
- Fonte: [SecurityWeek](https://www.securityweek.com/cisa-urges-immediate-patching-of-seven-exploited-vulnerabilities/)

### 6. Six Apart Movable Type
- CVE: CVE-2026-139968, nota 9,3.
- Estado: CONFIRMADO (lista da CISA, 28 de Dezembro). Ataques: sim.
- Efeito: sem ter conta, um atacante pode executar código no servidor. A Six Apart divulgou a falha a 22 de Dezembro e avisou a 24 de Dezembro que já era atacada.
- O que fazer: aplicar a actualização da Six Apart. A CISA pede análise forense.
- Fonte: [SecurityWeek](https://www.securityweek.com/cisa-urges-immediate-patching-of-seven-exploited-vulnerabilities/)

### 7. PaperCut NG e MF
- CVE: CVE-2026-160619, nota 9,2 (só afecta o PaperCut MF). Na mesma lista da CISA está a CVE-2026-94182, nota 9,3.
- Estado: CONFIRMADO (lista da CISA, 30 de Dezembro). Ataques: sim, a PaperCut diz saber de um pequeno número de ataques a servidores acessíveis pela Internet, mas não diz qual das falhas foi usada. Para a CVE-2026-94182 não há relatos públicos de exploração.
- Efeito: um atacante que consiga pôr um ficheiro preparado num local sensível pode executar código no servidor.
- O que fazer: actualizar, ou deixar o servidor fora da Internet até actualizar. A PaperCut publicou sinais para detectar intrusões.
- Fonte: [The Hacker News](https://thehackernews.com/2026/12/cisa-flags-8-actively-exploited-flaws.html)

### 8. GLPI
- CVE: CVE-2020-15175, nota 9,1, e CVE-2026-52728, nota 8,9.
- Estado: CONFIRMADO (lista da CISA, 29 de Dezembro). Ataques: sim.
- Efeito: a primeira pode expor ficheiros e pastas. A segunda, no plugin GenericObject (versões 2.12.0 a 2.14.14), deixa um utilizador autorizado executar código no servidor. A CISA diz que foi vista encadeada com outra falha de autorização, sem a identificar, para execução sem login.
- O que fazer: actualizar o GLPI e o plugin. Há correcções disponíveis.
- Fonte: [SecurityWeek](https://www.securityweek.com/cisa-urges-immediate-patching-of-seven-exploited-vulnerabilities/)

### 9. VMware vCenter (Broadcom)
- CVE: CVE-2026-149566, nota 7,2.
- Estado: CONFIRMADO (lista da CISA, 30 de Dezembro). Ataques: sim, mas as fontes lidas não dizem como nem por quem.
- Efeito: quem já é administrador e tem acesso à rede pode executar comandos no vCenter. A Broadcom corrigiu a falha a 17 de Dezembro.
- O que fazer: actualizar para a versão corrigida da Broadcom.
- Fonte: [The Hacker News](https://thehackernews.com/2026/12/cisa-flags-8-actively-exploited-flaws.html)

### 10. Citrix NetScaler
- CVE: CVE-2026-19490, nota 9,3.
- Estado: REPORTADO. Ataques: sim, segundo investigadores. Nas fontes lidas não consta da lista da CISA.
- Efeito: contorna o início de sessão. A 24 de Dezembro um atacante testou 9.337 equipamentos em 69 países: 98 estavam vulneráveis e 94 devolveram uma sessão válida em oito segundos, segundo a SOCRadar. A Previdian registou 67 tentativas a partir de 19 endereços.
- O que fazer: confirmar que a correcção da Citrix, publicada em Agosto de 2026, está aplicada.
- Fonte: [The Hacker News](https://thehackernews.com/2026/12/hacker-exploits-critical-citrix.html)

## Ficaram de fora
Duas falhas da Ubiquiti no UniFi OS (CVE-2026-162355 e CVE-2026-162356, ambas com nota 9,6) têm correcção e, nas fontes lidas, não há ataques. Ficou também de fora a Rocket RTE Web (CVE-2026-155261, nota 6,9), atacada mas de nota mais baixa.

## Já publicámos
A falha do vCenter tem notícia própria no blog: [Terceira falha do VMware vCenter em dois meses já é atacada](https://noticias-semwhere.github.io/posts/noticias/vcenter-terceira-falha-atacada-cve-2026-149566/).
