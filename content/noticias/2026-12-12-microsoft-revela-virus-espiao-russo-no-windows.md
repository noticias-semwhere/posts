---
titulo: Microsoft revela vírus espião russo que se esconde na memória do Windows
resumo: A Microsoft descreveu o ShadowWraith, um programa espião para Windows ligado ao grupo russo Turla. Monta e corre as ordens na memória, sem deixar ficheiros no disco.
data: 2026-12-12
nivel: MÉDIO
tema: ciberseguranca
ilustracao: portatil
caixa: PORQUE IMPORTA
acao: Por não gravar ficheiros no disco, este tipo de programa escapa a muitos antivírus comuns. O Turla costuma espiar governos, embaixadas e organizações ligadas à defesa.
fontes:
  - nome: "The Hacker News: Microsoft Details ShadowWraith Windows Backdoor That Compiles and Runs C# in Memory"
    url: https://thehackernews.com/2026/12/microsoft-details-shadowwraith-windows.html
---
A Microsoft publicou uma análise do ShadowWraith, um programa espião para Windows que atribui ao Turla, um grupo de hackers ligado à Rússia. Segundo o The Hacker News, que noticiou a análise a 12 de Dezembro, o programa funciona como uma porta escondida (backdoor) que deixa os atacantes darem ordens ao computador infectado à distância.

## O que se passa

A particularidade do ShadowWraith está na forma como trabalha. Em vez de trazer todas as funções já prontas, recebe pedaços de código na linguagem C# enviados pelos operadores, monta-os e corre-os directamente na memória do computador. Assim, quase nada fica gravado no disco. Para muitos antivírus, que procuram ficheiros suspeitos, é como tentar encontrar pegadas de alguém que nunca pisou o chão.

Isto também dá flexibilidade aos atacantes: podem enviar novas funções à medida das necessidades, sem ter de reinstalar o programa.

## Quem está em risco

O Turla é um dos grupos de espionagem mais antigos e conhecidos, e costuma visar governos, embaixadas, ministérios e organizações ligadas à defesa e à diplomacia. O utilizador comum dificilmente será alvo directo. Ainda assim, técnicas como esta acabam muitas vezes copiadas por grupos criminosos.

## Porque importa

Análises públicas como a da Microsoft ajudam as equipas de segurança de todo o mundo a procurar sinais deste programa nas suas redes. Para as instituições, a lição é que não basta um antivírus: é preciso vigiar o comportamento dos computadores, e não apenas os ficheiros.
