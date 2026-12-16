---
titulo: Nova versão do iPhone traz de volta falha que revela o endereço real
resumo: Com o iOS 27.3, alguns sites voltam a conseguir ver o endereço real de quem usa o Relay Privado do iCloud. A falha tinha sido corrigida em Agosto e regressou com uma alteração no Safari.
data: 2026-12-16
nivel: MÉDIO
tema: ciberseguranca
ilustracao: telemovel
caixa: O QUE FAZER
acao: Quem precisa mesmo de esconder a ligação pode activar o Modo de Bloqueio, que desliga a função usada pela falha, até a Apple lançar a correcção.
fontes:
  - nome: "The Hacker News: Apple iOS 27.3 Brings Back iCloud Private Relay Bug Exposing Real IP Addresses"
    url: https://thehackernews.com/2026/12/apple-ios-273-brings-back-icloud.html
---
A actualização iOS 27.3 trouxe de volta uma falha que permite a alguns sites ver o endereço real da ligação à Internet (o endereço IP) de quem usa o Relay Privado do iCloud. O problema foi revelado pelos investigadores Talal Haj Bakry e Tommy Mysk e noticiado pelo The Hacker News a 15 de Dezembro.

## O que se passa

O Relay Privado é um serviço pago da Apple, incluído no iCloud+, que esconde o endereço do utilizador quando navega no Safari. O endereço IP pode revelar a cidade aproximada e o fornecedor de Internet de quem está ligado.

A falha passa por uma tecnologia recente do motor do Safari (o WebTransport). A Apple tinha corrigido o problema em Agosto, no iOS 26.6.1 e no macOS 26.6.2 (CVE-2026-65352), e a correcção manteve-se até ao iOS 27.2.1. Com o iOS 27.3, a falha voltou. Os investigadores suspeitam que parte da correcção de Agosto não foi incluída no código que trouxe as novas alterações.

## Quem está em risco

Só quem usa o Relay Privado do iCloud e actualizou para o iOS 27.3. Para a maioria das pessoas, o risco é baixo: um site passa a ver o endereço que veria de qualquer forma sem o serviço. O problema é maior para quem conta com o Relay para esconder a sua localização, como jornalistas ou activistas.

## O estado actual

Até à publicação, a Apple não tinha respondido nem anunciado uma data para a correcção. Enquanto isso, a principal protecção é o Modo de Bloqueio (Definições > Privacidade e segurança > Modo de Bloqueio), que desliga o WebTransport. Este modo limita outras funções do telemóvel, por isso só se justifica para quem precisa mesmo de esconder a ligação.
