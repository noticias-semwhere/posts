---
titulo: Apple corrige falha do iPhone já usada em ataques
resumo: A Apple lançou o iOS 27.3.1 para corrigir uma falha que pode ter sido usada num ataque muito sofisticado contra pessoas concretas. A empresa não diz quem foi visado.
data: '2026-12-22'
nivel: ALTO
tema: ciberseguranca
ilustracao: telemovel
caixa: O QUE FAZER
acao: 'Actualize o iPhone e o iPad para a versão 27.3.1: Definições, Geral, Actualização de software.'
fontes:
- nome: The Hacker News
  url: https://thehackernews.com/2026/12/apple-patches-iphone-zero-day.html
- nome: Apple, avisos de segurança
  url: https://support.apple.com/en-us/100100
---

A Apple lançou esta segunda-feira, 22 de Dezembro, a versão 27.3.1 do iOS e do iPadOS para corrigir uma falha de segurança que, segundo a própria empresa, pode ter sido usada num ataque «extremamente sofisticado» contra pessoas específicas. A falha tem o código CVE-2026-145459 e a nota 7,0 em 10.

## O que se sabe
A falha está no MobileBackup, a parte do sistema que trata das cópias de segurança do aparelho. Quando processava uma base de dados SQLite criada de propósito para o ataque, o iPhone podia executar código escolhido pelo atacante. A Apple resolveu o problema limitando as pastas onde estas bases de dados são tratadas durante a cópia.

A empresa indica que a falha foi comunicada por dois investigadores: Maddie Stone, da OpenAI, e Bill Marczak, do Citizen Lab, o laboratório da Universidade de Toronto que investiga o uso de programas espiões contra jornalistas e activistas. A Apple não deu detalhes sobre os ataques. O The Hacker News nota que a presença do Citizen Lab sugere ligação a programas espiões comerciais, mas isso é uma leitura do jornal e não uma confirmação da Apple.

## Quem está em risco
Segundo a Apple, os ataques visaram pessoas muito concretas e não o público em geral. Mesmo assim, a recomendação vale para todos: instalar a actualização. A correcção chegou ao iOS e ao iPadOS 27.3.1 e também a versões mais antigas, como o iPadOS 26.7.5, o iOS e iPadOS 18.7.13 e o iPadOS 17.7.12, além do macOS, do Safari, do watchOS, do tvOS e do visionOS.

## Outras correcções
A mesma actualização resolve mais duas falhas. Uma, no WebKit (CVE-2026-145443, nota 6,5), permitia a um site descobrir o endereço de Internet real do utilizador, mesmo com o Private Relay do iCloud ligado. Outra, numa biblioteca de ligações seguras chamada boringssl (CVE-2026-114015, nota 8,1), permitia a um atacante colocado no caminho da ligação interceptar tráfego. Os investigadores Tommy Mysk e Talal Haj Bakry dizem que a fuga do endereço fica resolvida, mas que os pedidos de DNS ainda revelam as definições de DNS do iPhone.

## E em Angola?
A actualização aplica-se a qualquer iPhone ou iPad compatível, também em Angola. Abra Definições, Geral, Actualização de software e instale a versão 27.3.1.
