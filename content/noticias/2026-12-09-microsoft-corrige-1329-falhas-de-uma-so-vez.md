---
titulo: Microsoft corrige 1.329 falhas, mas a do Exchange fica para depois
resumo: A actualização de Dezembro da Microsoft trata 1.329 falhas, 811 delas no Windows. A falha do Exchange que os hackers já estão a usar continua sem correcção.
data: 2026-12-09
nivel: ALTO
tema: ciberseguranca
ilustracao: escudo
caixa: O QUE FAZER
acao: Actualize o Windows e reinicie o computador. Quem gere servidores Exchange deve manter a protecção provisória indicada pela Microsoft até sair a correcção definitiva.
fontes:
  - nome: "SecurityWeek: Microsoft's December Patches Fix 1,300 Flaws but Not the Exchange Zero-Day"
    url: https://www.securityweek.com/microsofts-december-patches-fix-1300-flaws-but-not-the-exchange-zero-day/
  - nome: "The Hacker News: New Microsoft Exchange Zero-Day CVE-2026-145693 Under Active Attack with No Patch Available"
    url: https://thehackernews.com/2026/12/new-microsoft-exchange-zero-day-cve.html
---
Na terça-feira, 8 de Dezembro, a Microsoft lançou a sua actualização mensal de segurança, com correcções para 1.329 falhas nos seus produtos. O número foi confirmado pela SecurityWeek, que nota uma ausência importante: a falha do Exchange que os hackers já estão a usar para atacar contas de e-mail continua sem correcção.

## O que foi corrigido

A maior parte das correcções é para o Windows, com 811 falhas. Seguem-se o Office, com 220, o SQL Server, com mais de 100, e as ferramentas para programadores, com 78. Há também correcções para o SharePoint, o Azure, o Defender, o .NET, o Visual Studio e o PowerShell.

Segundo a SecurityWeek, nenhuma das falhas corrigidas este mês parece ter sido usada em ataques. Duas já eram conhecidas publicamente antes da actualização. Uma está no Narrador do Windows, a função que lê o ecrã em voz alta: a partir do ecrã de bloqueio, permitia contornar o início de sessão (CVE-2026-135312). A outra está no Entra Connect, usado por empresas para gerir contas, e permitia a um atacante ganhar mais poderes do que devia. A Microsoft considera pouco provável que sejam exploradas, mas a correcção existe e convém instalá-la.

## E o Exchange?

A falha do Exchange (CVE-2026-145693) afecta o Outlook na Web, a versão do e-mail que se usa no navegador. Basta abrir uma mensagem preparada pelos hackers para que eles possam agir na sessão da vítima. A Microsoft confirmou ataques, mas ainda não tem correcção definitiva. Até lá, pede às empresas que mantenham a protecção provisória que já publicou.

## O que deve fazer

Para quem usa um computador com Windows em casa ou no trabalho, o passo é simples: abrir Definições, Windows Update, instalar o que estiver pendente e reiniciar. Sem o reinício, muitas correcções não ficam activas. Nas empresas e instituições angolanas que usam o Exchange, a equipa de informática deve confirmar que a protecção provisória está ligada e acompanhar o lançamento da correcção.

## Porque importa

Mil e trezentas falhas num só mês mostram o ritmo a que os problemas estão a ser encontrados, muitas vezes com ajuda de ferramentas de IA. Cada falha conhecida e não corrigida é uma porta que os hackers podem tentar abrir. Manter o sistema actualizado continua a ser a defesa mais barata e mais eficaz.
