---
titulo: Apache corrige 39 falhas no Traffic Server, duas com nota máxima
resumo: O Traffic Server, programa que acelera e encaminha o tráfego de grandes sites, recebeu correcções para 39 falhas. Ainda não há ataques conhecidos.
data: 2026-12-20
nivel: MÉDIO
tema: ciberseguranca
ilustracao: cloud
caixa: O QUE FAZER
acao: Quem gere servidores com o Apache Traffic Server deve instalar a nova versão o quanto antes. O utilizador comum não precisa de fazer nada.
fontes:
  - nome: "The Hacker News: Apache Traffic Server Patches 39 Vulnerabilities, Including Two CVSS 3.1 Flaws Scoring 10.0"
    url: https://thehackernews.com/2026/12/apache-traffic-server-patches-39.html
---
A Apache Software Foundation, a organização que mantém alguns dos programas mais usados na Internet, lançou correcções para 39 falhas de segurança no Apache Traffic Server. Segundo o The Hacker News, que noticiou o caso a 18 de Dezembro, duas dessas falhas têm a nota máxima de gravidade, 10 em 10. Até agora não há ataques conhecidos.

## O que é o Traffic Server

O Traffic Server é um programa que fica entre os visitantes e os servidores de um site. Guarda cópias das páginas para as servir mais depressa e encaminha os pedidos para o sítio certo. É usado por empresas com muito tráfego, fornecedores de Internet e redes de distribuição de conteúdos.

## O que se passa

As duas falhas mais graves são do tipo "contrabando de pedidos" (request smuggling, em inglês). Em palavras simples, um atacante consegue esconder um pedido dentro de outro, de forma que o Traffic Server e o servidor por trás dele interpretem a mesma mensagem de maneira diferente. Isto pode permitir contornar controlos de segurança, aceder a partes do site que deviam estar protegidas ou baralhar as respostas enviadas a outros visitantes.

As restantes 37 falhas têm gravidades diversas. A Apache pede que todos os utilizadores actualizem para as versões corrigidas.

## Quem deve agir

Esta é uma notícia sobretudo para técnicos: administradores de sistemas, operadoras de telecomunicações, bancos e empresas que usem o Traffic Server à frente dos seus sites. Devem instalar a actualização e verificar se os outros servidores da cadeia estão também em dia. Para o utilizador comum, não há nada a fazer: a correcção depende de quem gere os sites.

## Porque importa

Programas que ficam "à porta" dos sites são muito apetecíveis para os hackers, porque por eles passa todo o tráfego. Mesmo sem ataques conhecidos, falhas com nota máxima costumam atrair tentativas pouco depois de serem reveladas, sobretudo agora que ferramentas de inteligência artificial ajudam a transformar avisos em ataques em poucas horas.
