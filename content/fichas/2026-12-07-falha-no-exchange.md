---
nome: Falha no Exchange
codigo: CVE-2026-145693
categoria: Falha · Exchange
severidade: CRÍTICA
nota: "9,3"
data: 2026-12-07
noticia: hackers-atacam-falha-do-exchange-sem-correcao
resumo: Falha no webmail do Exchange Server que deixa um e-mail armadilhado ler e enviar mensagens em nome da vítima. Já está a ser atacada e ainda não tem correcção definitiva.
linhas:
  - rotulo: Revelada
    texto: A 6 de Dezembro de 2026, pela Microsoft. Foi descoberta por Gregory Lesnewich, da Proofpoint, uma empresa de segurança de e-mail.
  - rotulo: Onde está
    texto: No Outlook Web Access (o webmail) do Exchange Server Subscription Edition, em qualquer nível de actualização, e nas versões 2016 e 2019, que já não recebem correcções.
  - rotulo: O que faz
    texto: Um e-mail preparado de propósito faz correr um programa escondido na sessão do webmail (cross-site scripting), que pode ler e enviar mensagens em nome da vítima. O atacante não precisa de conta.
  - rotulo: Alvos conhecidos
    texto: Empresas e instituições com servidores Exchange próprios. A Microsoft não divulgou vítimas, sectores nem países. O Exchange Online não é afectado.
  - rotulo: Ataques
    texto: Confirmados pela Microsoft a 6 de Dezembro de 2026, sem data de início divulgada.
  - rotulo: Correcção
    texto: Ainda não existe. Há uma protecção temporária, aplicada automaticamente nos servidores com a actualização de Junho de 2026 ou mais recente.
acao: Quem gere servidores Exchange deve confirmar que a protecção temporária está activa ou aplicá-la com a ferramenta EOMT. Quem usa o Exchange Online não precisa de agir.
fontes:
  - nome: "The Hacker News: New Microsoft Exchange Zero-Day CVE-2026-145693 Under Active Attack with No Patch Available"
    url: https://thehackernews.com/2026/12/new-microsoft-exchange-zero-day-cve.html
---
A protecção temporária é a mesma que a Microsoft criou para outra falha do webmail, divulgada em Maio de 2026 (CVE-2026-42897). Quem a removeu depois da actualização de Julho tem de a voltar a ligar à mão, e nos servidores sem ligação à Internet pode ser aplicada com a ferramenta EOMT. A protecção tem efeitos secundários: a impressão de calendários no webmail deixa de funcionar, algumas imagens dentro das mensagens podem não aparecer e não protege quem usa o Internet Explorer ou o modo IE do Edge. A Microsoft promete uma correcção definitiva, mas ainda não deu data.
