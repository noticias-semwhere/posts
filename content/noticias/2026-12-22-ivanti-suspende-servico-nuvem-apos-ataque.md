---
titulo: Ivanti suspende serviço na nuvem após ataque
resumo: A Ivanti desligou o seu serviço de apoio informático na nuvem depois de hackers acederem a senhas de ligação dos clientes. Algumas já foram usadas em contas Microsoft 365.
data: '2026-12-22'
nivel: ALTO
tema: ciberseguranca
ilustracao: conta
caixa: O QUE FAZER
acao: Clientes da Ivanti devem trocar as senhas das integrações e vigiar entradas suspeitas desde 17.12.
fontes:
- nome: The Hacker News, Ivanti
  url: https://thehackernews.com/2026/12/ivanti-takes-cloud-itsm-offline-after.html
- nome: The Hacker News, Microsoft e Storm-3429
  url: https://thehackernews.com/2026/12/microsoft-links-ivanti-credential-abuse.html
- nome: The Hacker News, ClickDimensions
  url: https://thehackernews.com/2026/12/clickdimensions-takes-platform-offline.html
---

A Ivanti, empresa americana de software para empresas, suspendeu o seu serviço de gestão de apoio informático na nuvem (ITSM) depois de atacantes acederem a uma base de dados com credenciais que os clientes partilham com a plataforma. A empresa anunciou a suspensão na página de estado do serviço às 03:22 (hora universal) de domingo, 21 de Dezembro, e não dá data para o regresso.

## O que se sabe
As credenciais pertencem a «integrações», as ligações que unem o serviço da Ivanti aos sistemas do cliente, como o correio electrónico e os directórios de utilizadores. Uma integração entra como aplicação, com uma chave própria. Quem tiver uma chave válida consegue entrar sem senha de utilizador e sem segundo passo de verificação.

A Ivanti confirma que algumas credenciais roubadas foram usadas contra um número limitado de clientes. A Nomios, empresa de segurança parceira da Ivanti, viu essas credenciais a serem usadas em entradas nas contas Microsoft 365 de clientes a partir das 01:38 de domingo. Depois das entradas, seguiram-se pedidos à Microsoft Graph, a porta de acesso a dados como directórios e correio.

## O que não está confirmado
A Ivanti diz que só tem conhecimento de «um punhado» de clientes possivelmente afectados e que ainda não está estabelecido se foram mesmo roubados dados. Também não se sabe como os atacantes entraram. A empresa diz que não acredita que tenha sido usada uma falha desconhecida e atribui a actividade a ferramentas automáticas, com IA, mas não publicou provas.

## Outras empresas
Segundo o The Hacker News, a Microsoft ligou o abuso de credenciais da Ivanti a uma campanha que acompanha com o nome Storm-3429, que suspeita ter apoio de IA e que visa aplicações criadas nas contas Entra ID desde 19 de Dezembro. No mesmo dia, a plataforma de marketing Click, antiga ClickDimensions, também se desligou por causa do «abuso não autorizado» de chaves de clientes.

## O que fazer
Os clientes devem listar todas as integrações, trocar as chaves e as senhas, confirmar que as antigas deixaram de funcionar e procurar entradas estranhas desde 17 de Dezembro. Devem ainda reduzir as permissões de cada aplicação ao mínimo e guardar os registos para a investigação.
