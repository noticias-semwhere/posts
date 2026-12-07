---
titulo: Hackers atacam falha do Exchange sem correcção
resumo: A Microsoft confirmou ataques a uma falha no webmail do Exchange que ainda não tem correcção definitiva. Um e-mail armadilhado basta para os hackers lerem e enviarem mensagens em nome da vítima.
data: 2026-12-07
nivel: CRÍTICO
tema: ciberseguranca
ilustracao: phishing
caixa: O QUE FAZER
acao: Quem gere servidores Exchange deve confirmar que a protecção temporária da Microsoft está activa. Quem usa o Exchange Online não precisa de fazer nada.
fontes:
  - nome: "The Hacker News: New Microsoft Exchange Zero-Day CVE-2026-145693 Under Active Attack with No Patch Available"
    url: https://thehackernews.com/2026/12/new-microsoft-exchange-zero-day-cve.html
---
A Microsoft confirmou no domingo, 6 de Dezembro, que hackers estão a aproveitar uma falha no webmail do Exchange Server, o programa de correio electrónico que muitas empresas e instituições instalam nos seus próprios servidores. A falha (CVE-2026-145693) tem nota 9,3 em 10 e ainda não tem uma correcção definitiva. Foi descoberta por Gregory Lesnewich, investigador da Proofpoint, uma empresa de segurança de e-mail.

## O que se passa

O problema está no Outlook Web Access, a versão do correio que se abre no navegador. Os hackers enviam um e-mail preparado de propósito. Quando a vítima o abre, e se estiverem reunidas certas condições, o e-mail faz correr um pequeno programa escondido dentro da sessão do webmail (um ataque do tipo cross-site scripting). Esse programa pode ler as mensagens da vítima e enviar e-mails em seu nome. O atacante nem precisa de ter uma conta no servidor.

A Microsoft não revelou quem são as vítimas, nem em que países ou sectores estão.

## Quem está em risco

Estão expostos os servidores com o Exchange Server Subscription Edition, em qualquer nível de actualização. As versões antigas, Exchange 2016 e 2019, já não recebem correcções e a Microsoft diz que devem ser consideradas vulneráveis para sempre. Quem usa o Exchange Online, o serviço de correio na nuvem da Microsoft, não é afectado.

## O estado actual

Enquanto a correcção não chega, a Microsoft voltou a activar uma protecção temporária que já tinha criado para outra falha, em Maio. Nos servidores com a actualização de Junho de 2026 ou mais recente, essa protecção é aplicada automaticamente pelo serviço de mitigação do Exchange. Quem a desligou depois de Julho tem de a voltar a ligar à mão, e os servidores sem ligação à Internet podem usar a ferramenta EOMT. A protecção tem efeitos secundários: a impressão de calendários no webmail deixa de funcionar e algumas imagens podem não aparecer.

## E em Angola?

Bancos, empresas e serviços públicos que mantêm o seu próprio servidor de correio Exchange devem confirmar hoje que a protecção está activa. Para quem apenas usa o e-mail no trabalho, o conselho é desconfiar de mensagens inesperadas e avisar a equipa de informática se algo parecer estranho.
