---
titulo: Duas falhas no Linux dão controlo total a uma conta comum
resumo: Duas novas falhas na parte do Linux que trata das ligações à rede deixam um utilizador sem privilégios tomar conta da máquina. As correcções já estão no código principal.
data: 2026-12-11
nivel: MÉDIO
tema: ciberseguranca
ilustracao: portatil
caixa: O QUE FAZER
acao: Quem gere servidores ou computadores com Linux deve instalar as actualizações do núcleo assim que a sua distribuição as disponibilizar.
fontes:
  - nome: "The Hacker News: Two New Linux TCP/IP Bugs Give a Low-Privilege Account Root Without a User Namespace"
    url: https://thehackernews.com/2026/12/two-new-linux-tcpip-bugs-give-low.html
---
Foram reveladas duas novas falhas no núcleo do Linux, a parte central do sistema, que permitem a uma conta comum ganhar controlo total da máquina (o chamado acesso "root"). Segundo o The Hacker News, que noticiou o caso a 10 de Dezembro, as falhas estão no código que trata das ligações à rede (TCP/IP) e as correcções já foram incluídas nos ramos principais do Linux.

## O que se passa

Num computador ou servidor, cada conta tem limites: um utilizador comum não pode mexer nos ficheiros do sistema nem nos dados de outras pessoas. Estas falhas permitem saltar esses limites. Quem já tiver uma conta simples na máquina, ou conseguir entrar por outra via, pode passar a mandar em tudo.

Ao contrário de muitas falhas parecidas, estas não dependem de uma função do Linux chamada "user namespaces", que muitos administradores desligam por precaução. Por isso, essa protecção habitual não chega para travar o ataque.

## Quem está em risco

O Linux faz funcionar a maior parte dos servidores da Internet, muitos serviços na nuvem e uma grande quantidade de equipamentos. O risco é maior em máquinas partilhadas por vários utilizadores ou onde um atacante já tenha conseguido uma primeira entrada. Este tipo de falha costuma ser usado como segundo passo de um ataque, depois de uma invasão inicial.

## Estado actual

Não há notícia de ataques a usar estas falhas. As correcções existem no código principal do Linux, mas cada distribuição (Ubuntu, Debian, Red Hat e outras) tem de as integrar nas suas actualizações. Esta é mais uma de uma série de falhas antigas e novas encontradas no Linux nas últimas semanas. Para o utilizador comum de telemóvel ou Windows, não há nada a fazer.
