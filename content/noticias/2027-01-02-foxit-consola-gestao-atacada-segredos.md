---
titulo: Foxit confirma ataque à consola e pede que clientes revoguem segredos
resumo: A Foxit confirmou um ataque coordenado que explorou uma falha na Admin Console e acedeu a credenciais de clientes. A empresa Huntress viu um só endereço entrar em 100 organizações.
data: '2027-01-02'
nivel: ALTO
tema: ciberseguranca
ilustracao: conta
caixa: O QUE FAZER
acao: Clientes da Foxit devem revogar os segredos da aplicação de início de sessão único e rever os acessos.
fontes:
- nome: 'The Hacker News: Foxit Confirms Admin Console Breach, Urges Microsoft Entra Users to Revoke App Secrets'
  url: https://thehackernews.com/2027/01/foxit-confirms-admin-console-breach.html
---

A Foxit, fabricante de programas para trabalhar com ficheiros PDF, confirmou que foi alvo de um ataque coordenado aos seus sistemas, incluindo a Foxit Admin Console, a consola onde os clientes empresariais gerem a sua conta. O caso surgiu depois de relatos de inícios de sessão maliciosos em massa nas aplicações de início de sessão único da Foxit.

## O que se sabe

Segundo a empresa, os atacantes aproveitaram uma falha de autorização entre clientes da consola e acederam a certas definições de integração e a credenciais de clientes. A Foxit lançou uma correcção de emergência, mas avisa que ela não anula as credenciais já existentes: cada cliente tem de agir.

A Foxit diz que bloqueou os endereços conhecidos e começou a avisar os clientes. Segundo a The Hacker News, a primeira actividade não autorizada ligada ao caso data de 24 de Novembro de 2026 e a actividade invulgar foi detectada a 29 de Dezembro. A empresa de segurança Huntress viu um único endereço (149.88.98[.]71) entrar com segredos de cliente em aplicações da Foxit de 100 organizações, em cerca de 16 minutos. A Huntress contou 400 tentativas e 237 inícios de sessão bem-sucedidos entre os seus próprios clientes.

## O que a Foxit recomenda

Os clientes da consola que usam o Microsoft Entra devem verificar inícios de sessão vindos do endereço indicado, revogar o segredo da aplicação usada para o início de sessão único e para a sincronização de diretório, e apagar também segredos antigos da Foxit. A empresa pede ainda que se pause a sincronização, se reveja a actividade da aplicação e se guardem os registos de auditoria antes de expirarem. Apagar o segredo interrompe a sincronização, mas o início de sessão único continua a funcionar, salvo se a aplicação for desactivada.

## O que não se sabe

A Foxit ainda investiga quais clientes foram atingidos, que outros dados foram vistos e se outros sistemas foram comprometidos. Não há número total de clientes afectados. O caso está classificado como confirmado, porque vem da própria empresa. Lemos a notícia através da The Hacker News e os números da Huntress não os confirmámos por outra fonte independente.

## Porque importa

Os segredos de integração funcionam como chaves que ligam serviços entre si. Quem as rouba pode entrar como se fosse um programa de confiança. Por isso, depois de um ataque deste tipo, corrigir a falha não basta: é preciso trocar as chaves que podem ter sido vistas.
