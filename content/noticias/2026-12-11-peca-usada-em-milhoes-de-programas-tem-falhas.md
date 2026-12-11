---
titulo: Componente do Python usado por milhões de programas tem falhas sem correcção
resumo: A orjson, descarregada 238 milhões de vezes por mês, tem falhas ainda sem correcção. Podem deixar correr código e alterar os dados que os programas lêem.
data: 2026-12-11
nivel: MÉDIO
tema: ciberseguranca
ilustracao: cadeia
caixa: O QUE FAZER
acao: Quem desenvolve ou gere programas em Python deve verificar se usa a orjson, acompanhar o aviso dos responsáveis e actualizar logo que haja correcção.
fontes:
  - nome: "The Hacker News: Python Library With 238 Million Monthly Downloads Has Unpatched Code Execution Flaws"
    url: https://thehackernews.com/2026/12/python-library-with-238-million-monthly.html
---
A orjson, um componente gratuito para a linguagem de programação Python, tem falhas de segurança que ainda não foram corrigidas, noticiou o The Hacker News a 10 de Dezembro. O componente é descarregado cerca de 238 milhões de vezes por mês e é usado por um grande número de programas e serviços para ler e escrever dados.

## O que se passa

A orjson serve para tratar dados no formato JSON, uma forma muito comum de os programas trocarem informação entre si, por exemplo entre uma aplicação de telemóvel e o servidor que a suporta. As falhas encontradas podem permitir a um atacante executar código e alterar os dados que os programas lêem. Na prática, um ficheiro ou mensagem preparados de propósito podem enganar o programa que os recebe.

## Quem está em risco

Estão em risco os programas e serviços feitos em Python que usam a orjson para ler dados vindos de fora. Como o componente está escondido dentro de muitas outras aplicações, há empresas que o usam sem saber. É o que se chama um risco na cadeia de fornecimento: uma peça pequena, usada por muitos, que afecta todos os que dependem dela.

## Estado actual

Segundo o The Hacker News, as falhas continuam sem correcção. Não há notícia de ataques a usá-las. Até haver uma nova versão, as equipas técnicas devem saber onde a orjson é usada nos seus sistemas e ter cuidado com dados que chegam de fontes não confiáveis.

## Porque importa

Muitas empresas e startups angolanas usam Python nos seus serviços. Saber que peças de terceiros fazem parte dos programas é cada vez mais importante, porque uma falha num componente popular pode abrir portas em milhares de sistemas ao mesmo tempo. O utilizador comum não precisa de fazer nada.
