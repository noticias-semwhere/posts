---
titulo: Ataque à Acquia põe em risco senhas de sites feitos com Drupal
resumo: "A Acquia, que aloja sites feitos com Drupal, diz que hackers podem ter copiado senhas, chaves e certificados guardados pelos clientes. A intrusão foi detectada a 21 de Novembro."
data: 2026-12-05
nivel: ALTO
tema: ciberseguranca
ilustracao: fuga-dados
caixa: O QUE FAZER
acao: Os clientes da Acquia devem trocar todas as senhas e chaves guardadas na plataforma e gerar novos certificados de acesso. Quem apenas visita os sites não precisa de agir.
fontes:
  - nome: "SecurityWeek: Acquia Data Breach Puts Customer Credentials at Risk"
    url: https://www.securityweek.com/acquia-data-breach-puts-customer-credentials-at-risk/
---
A Acquia, empresa que oferece uma plataforma na nuvem para criar e gerir sites feitos com Drupal, revelou que hackers podem ter copiado dados de configuração dos ambientes dos seus clientes, incluindo senhas e chaves de acesso. A empresa foi cofundada por Dries Buytaert, o criador do Drupal. A intrusão foi descoberta a 21 de Novembro e pode ter começado dois dias antes.

## O que se passa

Segundo a SecurityWeek, os atacantes procuraram sobretudo credenciais, ou seja, senhas e chaves que dão acesso a outros serviços. Essas informações estavam em ficheiros de configuração, em variáveis do sistema e em bases de dados. Chaves privadas e certificados usados para iniciar sessão (SAML) também podem ter sido afectados. A empresa não indicou quantos clientes foram atingidos nem quem está por trás do ataque.

## Como a empresa reagiu

A 22 de Novembro, a Acquia desligou parte dos serviços para limpar os sistemas, mas os sites dos clientes continuaram a funcionar. A reposição começou no dia seguinte, foi interrompida a 27 de Novembro por nova actividade suspeita e retomada a 28. A 30 de Novembro, os principais serviços estavam de volta, mas algumas funções ainda não funcionavam a 2 de Dezembro.

## Quem está em risco

O perigo maior é para as organizações que guardavam senhas de outros serviços na plataforma: com elas, um atacante pode entrar em bases de dados, lojas online ou sistemas de pagamento ligados ao site. A Acquia pede aos clientes que revoguem e voltem a emitir todas as credenciais, bloqueiem os endereços suspeitos, revejam os registos de acesso desde 16 de Novembro e criem novos certificados de início de sessão.

## Porque importa

Este é mais um ataque a um fornecedor que serve muitas empresas ao mesmo tempo: basta entrar num para chegar às chaves de vários clientes. Quem visita os sites não precisa de fazer nada, mas as empresas que usam a Acquia devem agir já.
