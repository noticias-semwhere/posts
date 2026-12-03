---
titulo: Actualização de Dezembro do Android trava ataques à distância
resumo: A Google corrigiu 85 falhas no Android. Duas permitiam atacar o telemóvel à distância sem a vítima tocar em nada, mas não há ataques conhecidos.
data: 2026-12-03
nivel: ALTO
tema: ciberseguranca
ilustracao: telemovel
caixa: O QUE FAZER
acao: Vá a Definições > Segurança (ou Acerca do telefone) e confirme se a correcção de segurança é de 1 de Dezembro de 2026 ou mais recente. Se não for, procure actualizações.
fontes:
  - nome: "The Hacker News: Google Fixes Android Video Decoder and IMS Flaws That Could Allow RCE Without User Interaction"
    url: https://thehackernews.com/2026/12/google-fixes-android-video-decoder-and.html
---
A Google publicou a 1 de Dezembro o boletim de segurança do Android com 85 correcções. Entre elas estão duas falhas que, segundo o The Hacker News, podiam permitir a um atacante correr código num telemóvel à distância, sem que a vítima tivesse de abrir um ficheiro ou tocar num link. A Google diz que não há relatos de ataques a aproveitar estas falhas.

## O que se passa

A falha mais grave (CVE-2026-59024) está no componente que lê vídeos no formato MPEG-2. Um erro de lógica faz o programa escrever fora da zona de memória que lhe cabe, o que pode ser usado para assumir o controlo de parte do sistema. A CISA, a agência de cibersegurança dos EUA, deu-lhe 9,8 numa escala de 10.

A segunda (CVE-2026-59039) está no IMS, a parte do Android que trata das chamadas e mensagens pela rede da operadora. É mais difícil de aproveitar e recebeu nota 8,1. O boletim inclui ainda uma falha classificada como crítica pela Google, mas que só pode ser usada por quem já tem acesso ao aparelho.

A Google e a CISA avaliam a gravidade de formas diferentes, por isso a Google classifica as duas primeiras como "altas" e a CISA dá-lhes notas mais elevadas.

## Quem está em risco

As falhas afectam o Android 17, na versão de actualização mais recente (QPR2). Os telemóveis Pixel, da própria Google, começaram a receber a correcção a 1 de Dezembro, em 23 modelos, do Pixel 6a ao Pixel 11 Pro Fold. Nas outras marcas, como Samsung, Xiaomi, Tecno ou Infinix, a actualização chega nas próximas semanas ou meses, conforme cada fabricante.

## E em Angola?

O Android é o sistema da grande maioria dos telemóveis usados em Angola. A forma mais simples de saber se está protegido é ver a data da correcção de segurança nas Definições: tem de ser 1 de Dezembro de 2026 ou mais recente. Se o telemóvel já não recebe actualizações há muito tempo, fica exposto a esta e a outras falhas, e vale a pena ter isso em conta na próxima troca de aparelho. A Google recomenda também manter activo o Google Play Protect, que verifica as aplicações instaladas.
