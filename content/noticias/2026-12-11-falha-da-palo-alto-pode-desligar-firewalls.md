---
titulo: Falha já atacada pode desligar firewalls da Palo Alto Networks
resumo: Hackers estão a usar uma falha na forma como os firewalls da Palo Alto Networks verificam os inícios de sessão. O ataque pode deixar estes aparelhos fora de serviço.
data: 2026-12-11
nivel: ALTO
tema: ciberseguranca
ilustracao: vpn
caixa: O QUE FAZER
acao: Quem gere firewalls da Palo Alto Networks deve seguir o aviso do fabricante e aplicar as correcções indicadas para a CVE-2026-0342. Quem não usa estes aparelhos não precisa de agir.
fontes:
  - nome: "The Hacker News: Palo Alto Networks Warns of Exploited PAN-OS SAML Flaw That Can Disrupt Firewalls"
    url: https://thehackernews.com/2026/12/palo-alto-networks-warns-of-exploited.html
---
A Palo Alto Networks, uma das maiores fabricantes de firewalls do mundo, avisou que hackers já estão a usar uma falha no PAN-OS, o sistema que faz funcionar os seus aparelhos. A falha (CVE-2026-0342) pode ser usada para deixar os firewalls fora de serviço, noticiou o The Hacker News a 10 de Dezembro.

## O que se passa

O problema está na verificação dos inícios de sessão feitos por SAML, um sistema que deixa os funcionários de uma empresa entrar em vários serviços com uma só conta. Uma falha nessa verificação permite a um atacante perturbar o funcionamento do firewall. A empresa confirma que a falha já está a ser explorada.

Um firewall é a porta de entrada da rede de uma organização: decide o que pode entrar e sair. Se for desligado, a empresa pode ficar sem ligação à Internet, sem acesso remoto para os funcionários ou com a rede menos protegida durante esse tempo.

## Quem está em risco

Estão em risco as organizações que usam firewalls da Palo Alto Networks com o início de sessão por SAML activo. O fabricante publicou um aviso com as versões afectadas e as correcções, que as equipas técnicas devem consultar e aplicar.

## Porque importa

Esta é a segunda grande fabricante de firewalls a avisar, no mesmo dia, para falhas já atacadas: a Fortinet também confirmou ataques a uma falha nos seus painéis de gestão. Os aparelhos que protegem as redes estão entre os alvos preferidos dos hackers, porque ficam ligados à Internet e dão acesso a tudo o que está por trás. Para o utilizador comum, não há nada a fazer; para quem gere redes em empresas e instituições angolanas, é altura de rever os avisos dos fabricantes.
