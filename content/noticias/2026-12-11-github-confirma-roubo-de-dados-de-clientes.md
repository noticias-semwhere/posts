---
titulo: GitHub confirma que ataque de Maio levou dados de clientes
resumo: A GitHub concluiu a investigação ao ataque de Maio e diz que foram copiados cerca de 4300 projectos internos. Alguns tinham nomes e contactos profissionais de clientes empresariais.
data: 2026-12-11
nivel: MÉDIO
tema: ciberseguranca
ilustracao: cadeia
caixa: O QUE FAZER
acao: Quem recebeu o aviso da GitHub deve seguir as instruções da empresa, trocar as chaves de acesso usadas nos seus projectos e desconfiar de e-mails que peçam dados ou pagamentos.
fontes:
  - nome: "SecurityWeek: GitHub Confirms Customer Data Stolen in May Cyberattack"
    url: https://www.securityweek.com/github-confirms-customer-data-stolen-in-may-cyberattack/
  - nome: "SiliconANGLE: GitHub confirms breach of 3,800 internal repos after employee installs poisoned VS Code extension"
    url: https://siliconangle.com/2026/05/20/github-confirms-breach-3800-internal-repos-employee-installs-poisoned-vs-code-extension/
---

A GitHub, a plataforma da Microsoft onde milhões de programadores e empresas guardam o código dos seus programas, terminou a investigação ao ataque que sofreu em Maio. A empresa confirmou esta semana que os hackers copiaram cerca de 4300 projectos internos, mais 500 do que tinha anunciado no início, e que alguns guardavam informação de clientes empresariais, como noticiou a SecurityWeek.

## O que se passou

Tudo começou a 18 de Maio. Um complemento do editor de código Visual Studio Code, usado por um funcionário, recebeu uma actualização automática com um programa malicioso. Com as credenciais roubadas, o atacante chegou a senhas e chaves guardadas em 11 projectos e descarregou milhares de projectos internos. O sistema de conversas interno da empresa também foi visado. Em Maio, o grupo TeamPCP disse ser o autor do ataque e pôs os dados à venda por pelo menos 50 mil dólares.

## Que dados foram expostos

A GitHub fala em "informação limitada de clientes": registos ligados à gestão, à configuração e ao apoio de contas, alguns com nomes e contactos profissionais. Segundo a empresa, o código e os dados guardados pelos clientes nas suas próprias contas não foram afectados. A GitHub não revela quantos clientes foram atingidos, mas já avisou os que estão envolvidos.

## O estado actual

A empresa diz que travou o ataque a 23 de Maio e que não espera encontrar mais impacto. Durante cerca de oito horas suspendeu a publicação de novas versões dos seus serviços, enquanto trocava credenciais, e substituiu a chave de assinatura do GitHub Enterprise Server. Agora vai limitar os complementos que os funcionários podem instalar e reforçar o controlo das chaves de acesso.

## Porque importa

O caso mostra como um simples complemento instalado num computador de trabalho pode abrir a porta de uma grande empresa. Para quem trabalha com tecnologia em Angola, a lição é clara: instalar só complementos de confiança, rever as permissões e trocar as chaves de acesso quando há suspeitas. Os contactos expostos podem ainda ser usados em mensagens falsas que fingem vir da GitHub.
