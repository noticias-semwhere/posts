---
titulo: Hackers usam assistente de IA contra as próprias vítimas
resumo: Um falso teste «não sou um robô» leva as vítimas a colar um comando no Windows. Depois, um assistente de IA instalado às escondidas passa a obedecer aos hackers, alerta a Microsoft.
data: 2026-12-10
nivel: ALTO
tema: ciberseguranca
ilustracao: ia
caixa: O QUE FAZER
acao: Nunca cole comandos que um site lhe peça, nem na caixa Executar nem noutra janela do Windows. Uma verificação verdadeira nunca precisa disso.
fontes:
  - nome: "The Hacker News: Hackers Turn OpenCode AI Coding Agent Into an Attack Tool Using Fake CAPTCHAs"
    url: https://thehackernews.com/2026/12/hackers-turn-opencode-ai-coding-agent.html
---
A equipa de investigação de segurança da Microsoft descobriu uma campanha que usa um falso teste de verificação para instalar um vírus no computador e, depois, pôr um assistente de inteligência artificial a trabalhar para os hackers. Os alvos são sobretudo pessoas que usam moedas digitais.

## Como funciona a burla

A vítima entra num site que mostra uma janela parecida com os testes «não sou um robô». Em vez de pedir para clicar em imagens, a janela pede para abrir a caixa Executar do Windows e colar um comando já copiado. Esta técnica tem o nome de ClickFix. Quem obedece está, sem saber, a mandar o computador descarregar e instalar o programa malicioso.

O programa instala uma extensão no navegador disfarçada de leitor de PDF. Essa extensão consegue copiar os «cookies», os pequenos ficheiros que mantêm as sessões abertas nos sites, tirar fotografias do ecrã e alterar as páginas que a vítima visita. Isto pode servir, por exemplo, para trocar o endereço de uma carteira de moedas digitais.

## O papel da IA

A novidade está no passo seguinte. O programa descarrega o OpenCode, um assistente de IA usado por programadores para escrever código, e dá-lhe instruções escolhidas pelos hackers. Assim, o assistente faz tarefas no computador da vítima como se fosse um funcionário ao serviço dos atacantes. Para garantir que não sai do computador, o programa cria uma tarefa que volta a correr o instalador a cada hora.

## O que fazer

Nenhum site legítimo pede para colar comandos no Windows para provar que é humano. Se isso acontecer, feche a página. Quem já colou um comando deve desligar o computador da Internet, mudar as senhas a partir de outro aparelho, rever as extensões do navegador e, se tiver moedas digitais, transferi-las para uma carteira nova criada num aparelho limpo. Desconfie de quem aparecer a oferecer ajuda para «recuperar» fundos: é outra burla.
