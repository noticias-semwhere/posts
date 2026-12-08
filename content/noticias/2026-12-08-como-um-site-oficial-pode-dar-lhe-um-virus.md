---
titulo: Como um site oficial pode dar-lhe um vírus
resumo: Hackers invadiram o site da G.SKILL, fabricante de memórias para computadores, e trocaram os links de download por um programa malicioso. O caso mostra que nem o site oficial é sempre seguro.
data: 2026-12-08
nivel: INFO
tema: ciberseguranca
ilustracao: portatil
caixa: O QUE FAZER
acao: Se instalou há pouco um programa do site da G.SKILL, passe o antivírus, mude as senhas a partir de outro aparelho e, se possível, reinstale o Windows.
fontes:
  - nome: "BleepingComputer: G.SKILL website hacked to distribute malware in software downloads"
    url: https://bleepingcomputer.com/news/security/gskill-website-hacked-to-distribute-malware-in-software-downloads
---
O conselho mais repetido em segurança é "descarregue programas só do site oficial". Continua a ser o melhor ponto de partida, mas não é uma garantia. A BleepingComputer revelou a 4 de Dezembro que o site da G.SKILL, uma marca conhecida de memórias RAM para computadores, foi invadido e passou a entregar um vírus a quem descarregava os seus programas.

## O que aconteceu

Os atacantes alteraram os links de download do site oficial (gskill.com) para os desviarem para um endereço parecido, criado a 1 de Dezembro. Um dos ficheiros fingia ser o Trident Z Lighting Control, o programa que controla as luzes das memórias. Uma leitora reparou porque o bloqueador de anúncios uBlock Origin travou o endereço estranho, e outros clientes queixaram-se no Reddit de programas desconhecidos a arrancar com o Windows.

Quem instalava o ficheiro recebia um programa malicioso que dá aos hackers o controlo do computador à distância (backdoor). Para passar despercebido, escondia-se dentro de um programa verdadeiro e com assinatura digital. Depois arrancava sozinho com o Windows e perguntava a cada três minutos a um servidor dos atacantes que ordens devia cumprir, incluindo descarregar outros vírus.

A G.SKILL não respondeu à BleepingComputer e não se sabe quantas pessoas foram infectadas.

## Como se proteger

Este tipo de ataque é raro, mas acontece porque um site muito visitado é um alvo valioso. Alguns sinais ajudam: o endereço do download deve ser do próprio fabricante; o instalador deve ter assinatura digital da marca (no Windows, clique com o botão direito, Propriedades, Assinaturas digitais); e um programa novo que aparece a arrancar com o computador merece atenção. Sempre que possível, prefira instalar controladores pelo Windows Update ou pela loja oficial.

## E em Angola?

Muitos jogadores e técnicos de informática em Angola montam e melhoram os seus computadores com peças de marcas como a G.SKILL e descarregam os programas que as acompanham. Quem instalou recentemente um desses programas deve tratar o computador como infectado: desligá-lo da internet, passar o antivírus, mudar as senhas a partir de outro aparelho e, de preferência, reinstalar o Windows.
