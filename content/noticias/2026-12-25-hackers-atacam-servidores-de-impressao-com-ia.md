---
titulo: Hackers atacam servidores de impressão com IA
resumo: A PaperCut avisa que hackers exploram falhas ainda sem correcção nos seus servidores ligados à Internet, com ataques montados por IA. A correcção chega a 28 de Dezembro.
data: '2026-12-25'
nivel: ALTO
tema: ciberseguranca
ilustracao: firewall
caixa: O QUE FAZER
acao: Quem gere o PaperCut NG/MF deve tirar o servidor da Internet e instalar a actualização assim que sair.
fontes:
- nome: 'The Hacker News: PaperCut Warns of Active Exploitation'
  url: https://thehackernews.com/2026/12/papercut-warns-of-ai-generated-attacks.html
---

A PaperCut, empresa de software de gestão de impressão, avisou que hackers estão a explorar várias falhas ainda sem correcção nos seus servidores PaperCut NG/MF ligados à Internet. A empresa descreve os ataques como feitos em vários passos e gerados com inteligência artificial. As correcções estão previstas para 28 de Dezembro.

## O que se sabe

A PaperCut diz que recebeu avisos confidenciais de grupos de informação sobre ameaças e do laboratório de investigação em segurança da Anthropic. Segundo a empresa, os investigadores da Anthropic detectaram actividade suspeita e usaram o modelo Claude para identificar possíveis ataques e reproduzi-los em laboratório. A PaperCut fala em "exploração dirigida" de servidores expostos à Internet.

As correcções saem nas versões 26.0.8 e 25.0.15, a 28 de Dezembro às 23:00 (hora UTC). Quem usa as versões 26.0.7 e 25.0.14 também terá de actualizar. Não é possível corrigir as versões 24 e anteriores: a empresa pede a essas pessoas que passem primeiro à versão 26. Outros produtos, como o PaperCut Hive e o Pocket, não são afectados.

## O que está confirmado e o que não está

A PaperCut confirma os ataques. A empresa ainda não divulgou os códigos das falhas (CVE), os detalhes técnicos, quem está por trás nem quantos servidores foram comprometidos. A PaperCut acredita que os ataques foram escolhidos para coincidir com a falta de pessoal nas férias de fim de ano. Em Setembro, a GreyNoise já tinha descrito outra campanha, com centenas de agentes de IA, contra pelo menos 440 servidores PaperCut em 48 países. Não se sabe se as duas campanhas estão ligadas.

## O que fazer

A PaperCut pede três coisas: bloquear o acesso público aos servidores, incluindo por proxies inversos, até haver correcção; procurar sinais de ataque; e preparar a actualização. Os sinais incluem contas de administrador desconhecidas, alterações inesperadas de permissões, plugins que ninguém instalou, ficheiros de registo em falta ou editados e ligações do servidor a endereços desconhecidos.

## E em Angola?

Servidores de impressão existem em escolas, bancos, empresas e serviços públicos. Quem tem um servidor PaperCut acessível pela Internet deve tratar o aviso como urgente, sobretudo agora que muitas equipas de TI estão de folga.
