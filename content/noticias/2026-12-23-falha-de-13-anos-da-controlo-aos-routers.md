---
titulo: Falha de 13 anos dá controlo a routers
resumo: O OpenWrt, sistema usado em muitos routers, corrigiu uma falha que deixa correr comandos como administrador sem senha. Em regra, o atacante tem de estar na rede local.
data: '2026-12-23'
nivel: ALTO
tema: ciberseguranca
ilustracao: firewall
caixa: O QUE FAZER
acao: Instale o OpenWrt 25.12.7 e limite o painel de gestão a aparelhos de confiança.
fontes:
- nome: 'The Hacker News: OpenWrt Patches 13-Year-Old Router Web Interface Flaw'
  url: https://thehackernews.com/2026/12/openwrt-patches-13-year-old-router-web.html
- nome: 'GitHub: Aviso de segurança GHSA-788h-w5m4-j5xv'
  url: https://github.com/openwrt/uhttpd/security/advisories/GHSA-788h-w5m4-j5xv
---

O projecto OpenWrt, um sistema usado em muitos routers, lançou a versão 25.12.7 para corrigir uma falha crítica no servidor web do painel de gestão (o uhttpd, usado com a interface LuCI). A falha permite que quem consiga chegar ao painel corra comandos como administrador, sem senha. O código afectado tem origem em 2013, por isso todas as versões que incluem o módulo uhttpd-mod-ubus estão afectadas.

## Quem está em risco
Com a firewall por omissão, o painel não está acessível a partir da Internet. O atacante precisa de estar na rede local ou numa rede com permissão para chegar ao painel. A falha tem nota 9,8 em 10 e o código GHSA-788h-w5m4-j5xv, ainda sem número CVE. O controlo total foi demonstrado numa só versão, mas o projecto diz que as outras devem ser vistas como igualmente vulneráveis. Não há relatos públicos de ataques, nem entrada no catálogo da agência CISA.

## O que fazer
Instale a 25.12.7 ou mais recente para o seu aparelho. Se não puder, permita o acesso ao painel só a aparelhos de confiança, ou desligue o uhttpd e gira o router por SSH. Mudar a senha de administrador não ajuda, porque a falha é explorada antes do início de sessão. A versão 24.10 e as anteriores já não recebem correcções de segurança.
