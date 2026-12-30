---
titulo: "CISA alerta para falhas já atacadas na SonicWall"
resumo: "A agência de cibersegurança dos EUA avisa que uma falha grave nos equipamentos de acesso remoto SonicWall SMA 1000 já está a ser usada. Outras duas falhas também estão em ataque."
data: 2026-12-30
nivel: CRÍTICO
tema: ciberseguranca
ilustracao: firewall
caixa: "O QUE FAZER"
acao: "Técnicos: sigam o aviso da SonicWall e não deixem a gestão do equipamento acessível pela Internet."
fontes:
  - nome: "The Hacker News: CISA Warns of Active Attacks Exploiting SonicWall, Movable Type, and Rocket Software Flaws"
    url: https://thehackernews.com/2026/12/cisa-warns-of-active-exploitation-of.html
  - nome: "CISA: CISA Adds Three Known Exploited Vulnerabilities to Catalog"
    url: https://www.cisa.gov/news-events/alerts/2026/12/28/cisa-adds-three-known-exploited-vulnerabilities-catalog
---

A CISA, a agência de cibersegurança dos Estados Unidos, acrescentou na segunda-feira, 28 de Dezembro, três falhas de segurança à sua lista de falhas já usadas em ataques. Duas delas afectam produtos de empresas: os equipamentos de acesso remoto SonicWall SMA 1000 e o programa de gestão de sites Movable Type. A terceira atinge o Rocket Terminal Emulator.

## As três falhas

A mais grave está no SonicWall SMA 1000 (CVE-2026-152654, nota 9,8 em 10). Permite contornar o início de sessão. Um atacante que consiga chegar à página de gestão do equipamento pode ler a configuração, alterar definições de segurança e, se o acesso SSH estiver aberto, tomar conta do sistema.

No Movable Type (CVE-2026-139968, nota 9,3), um atacante sem conta pode executar código Perl, uma linguagem de programação, no servidor. A fabricante Six Apart confirmou que já viu ataques, mas não deu pormenores sobre quem os faz. Na semana passada, a CISA já tinha incluído outras duas falhas do mesmo programa.

No Rocket Terminal Emulator Web Edition (CVE-2026-155261, nota 7,0), um atacante sem conta pode usar a aplicação como ponte para ligações a outros endereços da rede. A Rocket diz ter conhecimento de "exploração reportada" e pede actualização para a versão 10.3.1.5. Recomenda ainda mudar as senhas de sistemas centrais (mainframe) guardadas nas sessões.

## O que está confirmado e o que não está

Para a SonicWall, a empresa reconheceu há pouco mais de uma semana suspeitas de tentativas de ataque, mas diz que a exploração em sistemas de clientes não está confirmada. A inclusão na lista da CISA indica que a agência tem provas de uso em ataques. Quem está por trás dos ataques não é conhecido.

## O que fazer

A CISA deu até 31 de Dezembro às agências federais dos EUA para corrigirem. Para as outras entidades, a recomendação prática é aplicar as correcções dos fabricantes e restringir quem consegue chegar às páginas de gestão destes equipamentos. Quem usa o Rocket deve trocar também as senhas guardadas.

## E em Angola?

As fontes não falam de Angola. As empresas e os serviços do Estado que usam estes produtos devem verificar se têm versões afectadas.
