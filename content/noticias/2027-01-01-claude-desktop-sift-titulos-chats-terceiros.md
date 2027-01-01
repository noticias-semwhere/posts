---
titulo: Claude Desktop enviou títulos de chats à Sift, diz investigador
resumo: Um investigador diz que a app Claude Desktop enviou à Sift, empresa antifraude, títulos de conversas em texto simples. A Anthropic ainda não comentou este ponto.
data: 2027-01-01
nivel: MÉDIO
tema: tecnologia
ilustracao: ia
caixa: O QUE FAZER
acao: Evite dados pessoais nos títulos das conversas, apague as antigas que tenham informação sensível e actualize a aplicação.
fontes:
- nome: 'Tom''s Hardware: Claude Desktop sent plaintext chat titles to third-party tracker Sift'
  url: https://www.tomshardware.com/tech-industry/cyber-security/claude-desktop-sent-plaintext-chat-titles-to-third-party-tracker-sift-through-a-cloaked-subdomain-telemetry-included-hardware-details-timestamps-and-chat-urls-with-zero-exemptions-for-enterprise-customers
- nome: 'How-To Geek: Someone found proof Claude sends conversation titles to a third party'
  url: https://www.howtogeek.com/someone-found-proof-claude-sends-conversation-titles-to-a-third-party/
- nome: 'explainx.ai: Claude Desktop after Umber Finch, Sift and Glistening Summit'
  url: https://explainx.ai/blog/claude-desktop-sift-glistening-summit-fingerprinting-after-umber-finch-claimed-vs-verified-december-2026
- nome: 'Data Studios: Anthropic deletes Claude Desktop fraud test data'
  url: https://www.datastudios.org/post/anthropic-deletes-claude-desktop-fraud-test-data-update-versions
---

Um investigador diz ter encontrado, na aplicação Claude Desktop, um programa de uma empresa antifraude, a Sift, que recebia os títulos das conversas dos utilizadores. A Anthropic, criadora do Claude, ainda não se pronunciou sobre este ponto em concreto, segundo as fontes que consultámos. O caso surge poucos dias depois de a empresa ter retirado outro teste escondido na mesma aplicação.

## O que se sabe
David Bellamy, que já tinha deixado de usar a aplicação, diz que a memória temporária do seu Mac guarda centenas de pedidos feitos em segundo plano. Segundo ele, vários foram para a Sift e um deles levava o título de uma conversa em texto simples, além de dados do aparelho. Os pedidos seguiam para um endereço da própria Anthropic, o que, dizem os críticos, dificulta o bloqueio por filtros e bloqueadores de anúncios. A Tom's Hardware e a How-To Geek noticiaram o caso.

O programa da Sift não é novo na aplicação. Uma auditoria da empresa Kaamel, publicada a 30 de Outubro, já o tinha encontrado. Numa análise do site Sulat, o programa tentava enviar 77 campos de informação num só pedido, como o tamanho do ecrã, o fuso horário e códigos calculados a partir da forma como o navegador desenha imagens e processa som. A mesma análise não viu código que lesse o microfone, a câmara ou o que se escreve, nem provas de que o programa seja malicioso.

## O que a Anthropic já confirmou
A 29 de Dezembro, a empresa explicou que um "teste de prevenção de fraude" correu no Claude Desktop entre 15 e 27 de Dezembro, em menos de 10% das contas gratuitas e pagas de uso pessoal. Disse que o teste não leu conversas nem documentos e que está a apagar os dados recolhidos. Essa explicação não nomeia a Sift nem um segundo módulo, chamado Glistening Summit, que investigadores dizem poder ser activado à distância e que versões recentes já trazem desligado.

## O que não está confirmado
Não está confirmado que a Anthropic ou a Sift tenham usado os títulos para outro fim, nem quantos utilizadores foram afectados. Também não é claro se o mesmo acontece no site do Claude.

## E em Angola?
Quem usa a aplicação num computador em Angola pode ter títulos de conversas com nomes de clientes, doenças ou valores em dinheiro. Até haver esclarecimentos, convém evitar esses dados nos títulos e apagar as conversas antigas que os tenham.
