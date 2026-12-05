---
nome: Falha no Zimbra
codigo: CVE-2026-137843
categoria: Falha · Zimbra
severidade: ALTA
nota: "8,1"
data: 2026-12-05
noticia: mudar-a-senha-nao-expulsa-hackers-do-zimbra
resumo: "Uma falha no Zimbra permite a um intruso dar a si próprio acesso duradouro à caixa de e-mail de outra pessoa. Mudar a senha ou terminar as sessões não chega para o expulsar."
linhas:
  - rotulo: Revelada
    texto: "A 2 de Dezembro de 2026, pela empresa de segurança Rapid7, que já reportou mais de 80 falhas ao fabricante desde Abril."
  - rotulo: Onde está
    texto: "No Zimbra Collaboration Suite, programa de e-mail e calendário, nas versões 10.1.0 a 10.1.21."
  - rotulo: O que faz
    texto: "Um código malicioso corrido no webmail da vítima dá a uma conta do atacante o direito de abrir a caixa de correio dela (loginAs). O acesso continua mesmo após a troca de senha."
  - rotulo: Alvos conhecidos
    texto: "Organizações que usam servidores Zimbra, como empresas, escolas e entidades públicas. O atacante precisa de uma conta no mesmo servidor."
  - rotulo: Ataques
    texto: "Não há ataques conhecidos com esta falha, mas a Rapid7 publicou exemplos de ataque para as nove falhas que revelou."
  - rotulo: Correcção
    texto: "Só parcial: a versão 10.1.20, de Julho, fechou o caminho principal, mas um segundo caminho antigo continua aberto. A versão 10.1.22 não o corrige."
acao: Quem gere o Zimbra deve rever os direitos de acesso de cada caixa e retirar os que não foram dados de propósito. O utilizador comum não precisa de fazer nada.
fontes:
  - nome: "The Hacker News: New Unpatched Zimbra Flaw Lets Hackers Keep Mailbox Access Even After Password Resets"
    url: https://thehackernews.com/2026/12/new-unpatched-zimbra-flaw-lets-hackers.html
---
A falha faz parte de um conjunto de nove revelado pela Rapid7, cinco das quais sem correcção pública. Entre elas estão uma falha que esconde código malicioso em convites de calendário (CVE-2026-93648, nota 9,3, sem correcção), três falhas de calendário que permitem cancelar reuniões ou forjar respostas sem conta (nota 5,3) e uma falha no módulo OnlyOffice que permite correr comandos no servidor (CVE-2026-93646, nota 9,8). Em caso de suspeita de intrusão, a Rapid7 avisa que trocar a senha e terminar sessões não basta: é preciso rever a lista de acessos de cada caixa de correio.
