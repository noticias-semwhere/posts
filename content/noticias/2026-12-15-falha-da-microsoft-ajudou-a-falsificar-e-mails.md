---
titulo: Falha da Microsoft ajudou a enviar e-mails falsos de 100 marcas
resumo: Hackers aproveitaram uma falha do Microsoft 365 para enviar e-mails falsos que pareciam vir de marcas como GitHub, Cisco e Hilton. A Microsoft já corrigiu o problema.
data: 2026-12-15
nivel: ALTO
tema: ciberseguranca
ilustracao: phishing
caixa: O QUE FAZER
acao: Mesmo que o e-mail pareça vir de uma marca conhecida, não clique em links que pedem senhas, códigos ou pagamentos. Abra o site ou a app oficial por conta própria.
fontes:
  - nome: "The Hacker News: Microsoft 365 Flaw Let Attackers Spoof Over 100 Brands and Bypass Email Authentication"
    url: https://thehackernews.com/2026/12/microsoft-365-flaw-let-attackers-spoof.html
---
Desde Outubro, hackers usaram uma falha no serviço de e-mail do Microsoft 365 para enviar mensagens falsas que pareciam vir de mais de 100 marcas conhecidas, como GitHub, Cisco, Accenture, Hilton, American Airlines e o banco UBS. A campanha foi descoberta pela empresa de segurança Guardio, que lhe chamou SoftSeal. A Microsoft confirmou o problema e lançou uma correcção a 6 de Dezembro.

## Como funcionava o truque

Os serviços de e-mail têm verificações para confirmar que uma mensagem vem mesmo de quem diz vir. Os hackers criaram uma conta gratuita no Microsoft 365 e ligaram-lhe um servidor alugado, como se fosse o servidor interno de uma empresa. Depois acrescentavam à mensagem um endereço copiado da lista de servidores autorizados da marca imitada. O filtro da Microsoft aceitava essa informação, carimbava a mensagem como verdadeira e enviava-a pelos seus próprios servidores.

Resultado: quem recebia o e-mail via uma mensagem que passava em todas as verificações habituais (SPF e DMARC) e que vinha da infra-estrutura da Microsoft. Segundo estimativas citadas pela Guardio, foram enviadas dezenas de milhões de mensagens.

## O estado actual

A Guardio avisou a Microsoft a 9 de Novembro. Além da correcção, a empresa aplicou uma regra que faz falhar a verificação das mensagens com este padrão e agiu contra as contas usadas. A Microsoft diz que não há sinais de acesso a caixas de correio ou dados de clientes e que o abuso foi um "uso indevido" de uma função pensada para empresas.

## E em Angola?

Muitas empresas e instituições angolanas usam o Microsoft 365. O caso mostra que um e-mail pode parecer perfeito e mesmo assim ser falso. A regra continua a mesma: não use links de e-mails para entrar em contas ou pagar, e confirme pedidos estranhos por outro canal.
