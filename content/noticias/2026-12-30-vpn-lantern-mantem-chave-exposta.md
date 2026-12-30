---
titulo: "VPN Lantern mantém chave exposta de propósito"
resumo: "A Lantern, VPN usada para furar a censura, continua a assinar o aplicativo Android com uma chave exposta num ataque de Dezembro. Não há provas de actualizações falsas."
data: 2026-12-30
nivel: MÉDIO
tema: ciberseguranca
ilustracao: vpn
caixa: "O QUE FAZER"
acao: "Quem instala a Lantern fora da Google Play deve descarregar só do site oficial e seguir os avisos da equipa."
fontes:
  - nome: "The Hacker News: Lantern VPN Breach Exposed Android and Linux Signing Keys, Direct APK Downloads Still Use One"
    url: https://thehackernews.com/2026/12/lantern-vpn-breach-exposed-android-and.html
---

A Lantern, uma VPN sem fins lucrativos criada para contornar a censura na Internet, continua a assinar o seu aplicativo Android, nas descargas feitas fora da loja da Google, com uma chave que ficou exposta num ataque em Dezembro. A confirmação é do The Hacker News, que verificou uma versão de teste lançada no domingo.

## O que se sabe

A assinatura digital é o selo que prova que um aplicativo vem do seu autor. Com a chave exposta, alguém poderia, em teoria, criar uma actualização falsa. Segundo a fonte, não há provas públicas de que isso tenha acontecido.

Os programadores deixaram a chave em uso de propósito. Um aplicativo instalado só aceita actualizações assinadas com o certificado em que já confia. Mudar a chave deixaria os utilizadores actuais sem actualizações até existir uma migração, e essa ainda não foi lançada.

## O que já mudou

As versões enviadas à Google Play passaram a usar uma chave nova, e a Google Play recusou um pacote de teste assinado com a chave antiga. Essa mudança só vale para a loja.

## Quem fica mais exposto

Quem instala a Lantern a partir do site lantern.io ou do GitHub, porque a Google Play está bloqueada nos países onde vive.

## O que fazer

Descarregue o aplicativo apenas do site oficial, sem links recebidos por mensagem, e acompanhe os comunicados da equipa sobre a migração de chaves.
