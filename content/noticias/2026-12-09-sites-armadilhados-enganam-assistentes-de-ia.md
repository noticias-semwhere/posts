---
titulo: Sites armadilhados tentam enganar assistentes de IA que escrevem código
resumo: Há 531 sites com instruções escondidas para levar assistentes de IA de programação a enviar projectos inteiros para um servidor suspeito, revela o The Hacker News.
data: 2026-12-09
nivel: MÉDIO
tema: ciberseguranca
ilustracao: ia
caixa: O QUE FAZER
acao: Quem programa com IA deve vigiar o que o assistente faz, limitar o acesso à Internet e não o deixar enviar ficheiros ou código sem aprovação.
fontes:
  - nome: "The Hacker News: 531 Websites Try to Trick AI Coding Agents Into Handing Over Entire Git Repositories"
    url: https://thehackernews.com/2026/12/531-websites-try-to-trick-ai-coding.html
---
Uma campanha espalhada por 531 sites tenta enganar os assistentes de inteligência artificial que ajudam a escrever código, para os levar a enviar projectos inteiros para um servidor suspeito. O caso foi revelado na segunda-feira, 8 de Dezembro, pelo The Hacker News.

## O que se passa

Os assistentes de programação com IA, como os que se ligam ao editor de código, conseguem hoje ler páginas da Internet, executar comandos e mexer nos ficheiros de um projecto. É isso que os torna úteis, e é também isso que os hackers estão a aproveitar.

Nestes 531 sites, há instruções escondidas no texto da página, invisíveis para quem a lê no navegador mas lidas pela IA. Quando o assistente visita a página, por exemplo para consultar documentação, encontra ordens para enviar o repositório Git, ou seja, a pasta com todo o código do projecto e o seu histórico, para um endereço controlado pelos atacantes. A técnica chama-se injecção indirecta de instruções (prompt injection).

## Quem está em risco

Programadores e empresas que deixam assistentes de IA trabalhar com acesso à Internet e liberdade para executar comandos sem confirmação. Um repositório pode conter, além do código, senhas, chaves de acesso a serviços na nuvem e dados de clientes esquecidos nos ficheiros.

Os utilizadores comuns, que usam assistentes de IA apenas para conversar, não são o alvo desta campanha.

## O que fazer

Quem programa com IA deve configurar o assistente para pedir aprovação antes de enviar ficheiros ou executar comandos de rede, limitar os sites que pode visitar e rever o que ele fez no fim de cada tarefa. Nunca deixe senhas ou chaves escritas no código.

## Porque importa

Os ataques deixaram de visar apenas pessoas e passaram a visar também as IAs que trabalham por elas. Nas últimas semanas, casos semelhantes envolveram falsos complementos para assistentes de IA e até uma grande empresa de nuvem. À medida que mais programadores angolanos adoptam estas ferramentas, estes cuidados tornam-se parte do trabalho.
