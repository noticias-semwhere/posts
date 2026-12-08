---
titulo: Ataque obriga a Mixpanel a cancelar as chaves de acesso dos clientes
resumo: Hackers aproveitaram uma falha num programa externo usado pela Mixpanel entre 26 e 30 de Novembro. A empresa cancelou chaves e acessos e diz que só uma parte dos clientes foi afectada.
data: 2026-12-08
nivel: MÉDIO
tema: ciberseguranca
ilustracao: cadeia
caixa: O QUE FAZER
acao: As empresas que usam a Mixpanel devem criar chaves de acesso novas e voltar a ligar as aplicações externas. O utilizador comum das apps não precisa de fazer nada.
fontes:
  - nome: "SecurityWeek: Mixpanel Resets Credentials in Response to Cyberattack"
    url: https://www.securityweek.com/mixpanel-resets-credentials-in-response-to-cyberattack/
---
A Mixpanel, uma empresa norte-americana que ajuda milhares de empresas a medir como as pessoas usam as suas apps e sites, cancelou as chaves de acesso dos clientes depois de um ataque informático. A SecurityWeek noticiou o caso a 7 de Dezembro.

## O que se passa

Segundo a investigação da empresa, um atacante começou a 26 de Novembro a explorar a parte do site da Mixpanel que serve para carregar imagens e outros ficheiros. Para isso usou uma falha num programa de código aberto, feito por terceiros, que a Mixpanel usa na sua aplicação web.

A empresa detectou a actividade a 30 de Novembro, bloqueou o endereço de internet do atacante e, no dia seguinte, chamou especialistas externos. A falha foi corrigida a 1 de Dezembro e, desde então, não houve mais acessos indevidos.

## O que a empresa fez

Por precaução, a Mixpanel terminou as sessões abertas, trocou as credenciais internas e cancelou as chaves de acesso dos clientes (chaves de API) anteriores ao ataque, as contas de serviço e as ligações feitas por aplicações externas. As chaves antigas não voltam a funcionar.

A empresa começou a avisar os clientes por e-mail a 4 de Dezembro e disse, no dia seguinte, que só uma parte foi afectada. Não revelou quantos, nem se dados dos clientes foram vistos ou levados.

## Porque importa

O caso é mais um exemplo de ataque pela cadeia de fornecedores: os hackers não atacaram directamente o código da Mixpanel, mas um programa de outra entidade que ela usa. Como a Mixpanel guarda dados de uso de muitas apps, um problema numa só empresa pode tocar em muitas outras. Para quem gere sistemas, a lição é manter uma lista dos programas externos usados e actualizá-los depressa. Para o utilizador comum, por agora, não há nada a fazer.
