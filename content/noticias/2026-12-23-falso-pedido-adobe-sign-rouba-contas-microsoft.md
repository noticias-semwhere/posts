---
titulo: Falso Adobe Sign rouba contas Microsoft
resumo: Investigadores da ZeroBEC descobriram um kit de burla que imita o Adobe Sign e leva a um falso início de sessão da Microsoft. Rouba o acesso mesmo com verificação em dois passos.
data: '2026-12-23'
nivel: ALTO
tema: ciberseguranca
ilustracao: phishing
caixa: O QUE FAZER
acao: Não abra documentos que não esperava. Entre escrevendo o endereço oficial da Microsoft no navegador.
fontes:
- nome: 'The Hacker News: New Demon Cookies Phishing Kit Enables Microsoft 365 Account Takeover Despite MFA'
  url: https://thehackernews.com/2026/12/new-demon-cookies-phishing-kit-enables.html
- nome: 'ZeroBEC: Demon Cookies, Microsoft 365 AiTM phishing kit'
  url: https://zerobec.com/blog/demon-cookies-microsoft-365-aitm-phishing-kit
---

Investigadores da empresa de segurança ZeroBEC descobriram um novo kit de burla chamado Demon Cookies, usado para tomar contas Microsoft 365 mesmo quando a verificação em dois passos está activa. A campanha foi identificada a 11 de Dezembro.

## Como funciona
A vítima recebe um falso pedido do Adobe Sign, com um PDF de um «acordo de financiamento» e um convite de calendário a lembrar um pagamento. Os dois links levam ao mesmo endereço. Aí aparece uma página falsa da Adobe, que pede o e-mail e mostra um código de nove dígitos para introduzir numa janela de «verificação».

Esse código não vem da Microsoft. É gerado no próprio navegador, guardado no armazenamento local e comparado com o valor que lá ficou. Serve apenas para a página parecer legítima. Concluído este passo, a vítima é levada para uma página de início de sessão da Microsoft 365 falsa, onde o acesso é roubado.

## O que se sabe dos criminosos
A ZeroBEC encontrou semelhanças de código com outra ferramenta, a DEBULL, e viu duas entradas na mesma conta quase seguidas, a segunda de um endereço em França. É nesse endereço que está o painel de controlo do kit, na versão 3.5.9. Encontrou mais seis painéis na Turquia, Alemanha, Países Baixos, Roménia, Espanha e Singapura. Uma nota deixada no código sugere que a IA ajudou a construir o kit.

## Outras burlas descritas
O mesmo trabalho descreve a NovaTokens, uma plataforma com 70 painéis activos que usa falsas ofertas de «créditos grátis de IA» para roubar contas Microsoft e Google. A empresa urlscan descreveu ainda um kit dirigido a cerca de 40 bancos do Reino Unido e dos EUA, usado durante chamadas telefónicas falsas, em que o burlão guia a vítima passo a passo.

## O que fazer
Não abra documentos nem convites que não esperava, mesmo que pareçam vir de uma empresa conhecida. Abra o serviço escrevendo o endereço oficial no navegador, e não pelo link da mensagem. Quem introduziu os dados numa página destas deve mudar a senha de imediato e avisar quem administra a conta.
