---
titulo: Zapier confirma acesso indevido a registos de clientes
resumo: A Zapier revela que alguém usou a conta de um funcionário para consultar registos de clientes e configurações entre 30 de Março e 27 de Julho de 2026. Chaves de acesso podem estar expostas.
data: '2027-01-02'
nivel: ALTO
tema: ciberseguranca
ilustracao: cloud
caixa: O QUE FAZER
acao: Quem usa a Zapier deve trocar as chaves de API e os códigos de acesso ligados às suas automações.
fontes:
- nome: 'The Hacker News: Zapier Breach Exposes Customer Records and May Have Compromised API Keys and Access Tokens'
  url: https://thehackernews.com/2027/01/zapier-breach-exposes-customer-records.html
---

A Zapier, plataforma que liga aplicações entre si e automatiza tarefas, revelou um incidente de segurança com registos de clientes e dados de configuração. A empresa diz que alguém sem autorização usou a conta de um funcionário para entrar no Looker, a sua ferramenta de análise de dados, e aproveitou as permissões dessa conta para consultar registos de clientes e configurações das automações.

## O que se sabe

O acesso decorreu entre 30 de Março e 27 de Julho de 2026. A Zapier não explicou como a conta foi comprometida. A empresa diz que desactivou o acesso, anulou as sessões associadas e reforçou a autenticação, passando a exigir início de sessão único e confirmação em dois passos. Também publicou uma ferramenta para ajudar os clientes a identificar e trocar credenciais possivelmente expostas.

## O que não se sabe

Não se sabe quantos utilizadores foram afectados. A Zapier diz que a exposição das credenciais depende da configuração de cada cliente. Devem considerar-se possivelmente expostas as chaves de API e outros códigos de acesso guardados nas automações. Lemos a notícia através da The Hacker News, em resumo.

## Porque importa

Uma automação guarda, muitas vezes, chaves que dão acesso a outras contas e serviços. Se essas chaves foram vistas, o risco não fica só na Zapier. Quem usa a plataforma deve rever as automações e trocar as chaves.
