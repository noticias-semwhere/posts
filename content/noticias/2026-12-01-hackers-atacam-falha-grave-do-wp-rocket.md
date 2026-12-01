---
titulo: Hackers atacam falha grave do WP Rocket, usado em milhões de sites
resumo: Uma falha no WP Rocket, programa que acelera mais de 5,5 milhões de sites WordPress, deixa estranhos tomar conta do site. A Patchstack vê ataques desde 25 de Novembro.
data: 2026-12-01
nivel: CRÍTICO
tema: ciberseguranca
ilustracao: cadeia
caixa: O QUE FAZER
acao: Quem gere sites com o WP Rocket deve actualizá-lo para a versão 3.24.2 ou mais recente e procurar ficheiros PHP estranhos nas pastas do site, porque a actualização não apaga o que os hackers já lá deixaram.
fontes:
  - nome: "The Hacker News: Hackers Target Critical WP Rocket Flaw Allowing Unauthenticated Remote Code Execution"
    url: https://thehackernews.com/2026/12/hackers-target-critical-wp-rocket-flaw.html
---
Hackers estão a tentar aproveitar uma falha grave no WP Rocket, um complemento (plugin) que torna mais rápidos os sites feitos em WordPress. Segundo o próprio WP Rocket, o programa é usado em mais de 5,5 milhões de sites. A empresa de segurança Patchstack registou a primeira tentativa de ataque a 25 de Novembro e, logo no dia seguinte, bloqueou dezenas de milhares de tentativas, contou a The Hacker News a 1 de Dezembro.

## O que se passa

A falha tem o código CVE-2026-125812 e a nota 9,8 em 10, o que a coloca entre as mais graves. Foi descrita por Dave Jong, investigador da Patchstack. O problema está numa função que recolhe dados enviados pelos navegadores de quem visita o site: o programa não verifica bem os endereços que recebe. Um atacante, sem precisar de senha, pode levar o site a descarregar um ficheiro de um servidor seu e guardá-lo como código, que depois corre no site. É como deixar um estranho pôr um programa seu dentro da loja e pô-lo a funcionar.

## Quem está em risco

Só estão expostos os sites que activaram uma de duas opções: o carregamento tardio de imagens de fundo (LazyLoad de CSS) ou a opção de guardar os tipos de letra no próprio site. Ambas vêm desligadas de origem. A Wordfence, outra empresa de segurança, diz ter bloqueado 135 ataques nas 24 horas anteriores ao seu aviso, sinal de que os hackers procuram sites vulneráveis de forma automática.

## O estado actual

A correcção existe desde 19 de Novembro, na versão 3.24.2. Mas actualizar só trava novos ataques: não apaga ficheiros que os hackers já tenham deixado. Os especialistas aconselham procurar ficheiros com nomes do tipo "wp-media-*.php" nas pastas wp-content, wp-content/uploads e wp-content/wp-rocket-config, e rever os registos do servidor.

## E em Angola?

Muitas empresas, escolas e pequenos negócios angolanos têm sites em WordPress. Quem paga a alguém para gerir o site deve pedir-lhe que confirme a versão do WP Rocket. Quem só visita sites não precisa de fazer nada.
