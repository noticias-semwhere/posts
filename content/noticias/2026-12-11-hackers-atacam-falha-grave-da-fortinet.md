---
titulo: Hackers atacam falha grave nos painéis de gestão da Fortinet
resumo: Uma falha no FortiManager e no FortiAnalyzer deixa entrar sem senha e já é usada em ataques, confirmou a Fortinet. Os EUA mandaram as suas agências corrigi-la até 13 de Dezembro.
data: 2026-12-11
nivel: CRÍTICO
tema: ciberseguranca
ilustracao: firewall
caixa: O QUE FAZER
acao: Quem gere o FortiManager ou o FortiAnalyzer deve instalar as versões 7.6.9 ou 8.0.3 (ou superiores) e procurar o ficheiro a_auth_keys.bak. Quem não usa estes produtos não precisa de agir.
fontes:
  - nome: "The Hacker News: Critical Fortinet Flaw Allowing Unauthenticated Code Execution Under Active Exploitation"
    url: https://thehackernews.com/2026/12/critical-fortinet-flaw-allowing.html
---
A Fortinet confirmou na quarta-feira, 10 de Dezembro, que hackers já estão a usar uma falha grave no FortiManager e no FortiAnalyzer, os programas que muitas empresas usam para gerir e vigiar, a partir de um só painel, os seus firewalls (os aparelhos que filtram o que entra e sai da rede). A falha (CVE-2026-147577) tem nota 9,6 em 10 e deixa um atacante dar ordens ao sistema sem precisar de qualquer senha.

## O que se passa

O problema está na forma como estes programas confirmam quem está a tentar entrar. Com pedidos preparados de propósito, enviados pela Internet, um atacante consegue saltar essa verificação e executar comandos. É como um porteiro que deixa passar qualquer pessoa que diga a frase certa, sem pedir identificação.

Segundo o The Hacker News, a Fortinet publicou endereços de onde partiram os ataques e um sinal de que um aparelho pode ter sido invadido: a presença do ficheiro /tmp/a_auth_keys.bak. A CISA, a agência de cibersegurança dos EUA, juntou a falha à sua lista de falhas já atacadas e deu às agências federais até 13 de Dezembro para a corrigirem.

## Quem está em risco

Estão afectadas as versões 7.6.8 e 8.0.1 a 8.0.2 do FortiManager e do FortiAnalyzer, incluindo as versões na nuvem. A correcção está nas versões 7.6.9 e 8.0.3 ou superiores. Para quem não pode actualizar de imediato, a Fortinet sugere limitar o acesso ao painel a endereços de confiança ou desligar o acesso por HTTP/HTTPS.

No mesmo aviso, a empresa corrigiu outra falha nestes produtos (CVE-2026-149137, nota 9,8) e uma no FortiWeb (CVE-2026-142383, nota 9,8).

## E em Angola?

Os equipamentos da Fortinet são comuns em bancos, operadoras, empresas e instituições públicas, também em Angola. Um painel de gestão invadido pode dar aos hackers a chave de toda a rede de uma organização. O utilizador comum não tem de fazer nada, mas as equipas técnicas devem tratar esta actualização como urgente.
