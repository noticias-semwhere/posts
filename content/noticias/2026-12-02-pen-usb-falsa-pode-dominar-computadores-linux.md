---
titulo: Pen USB falsa pode dominar computadores com Linux
resumo: "Uma falha no Linux, chamada USB2Shell, deixa um aparelho USB preparado por hackers dar ordens de administrador sem pedir senha. Já foi corrigida e só agora foi revelada."
data: 2026-12-02
nivel: MÉDIO
tema: ciberseguranca
ilustracao: portatil
caixa: O QUE FAZER
acao: "Actualize o Linux para a versão mais recente e não ligue ao computador pens, cabos ou outros aparelhos USB de origem desconhecida."
fontes:
  - nome: "The Hacker News: USB2Shell Linux Kernel Flaw Lets Malicious USB Devices Gain Root Access Without Login"
    url: https://thehackernews.com/2026/12/usb2shell-linux-kernel-flaw-lets.html
---
Uma falha de segurança no núcleo do Linux, o sistema operativo usado em muitos servidores, computadores e aparelhos, permite que um dispositivo USB preparado por hackers dê ordens com poderes de administrador, mesmo sem que ninguém tenha iniciado sessão. A falha, chamada USB2Shell, foi revelada na segunda-feira pelo The Hacker News e tem o código CVE-2026-98232.

## O que se passa

Quando ligamos uma pen ou outro aparelho ao computador, o sistema operativo "conversa" com ele para perceber o que é e como o usar. A falha está nessa parte do Linux: um aparelho USB feito de propósito pode enviar informação preparada para enganar o sistema e conseguir executar comandos como administrador (o chamado "root"), o nível de acesso mais alto, que permite fazer tudo na máquina.

É como deixar que qualquer pessoa que entre pela porta das traseiras receba logo as chaves de todas as salas da casa.

## Quem está em risco

Para usar a falha, o atacante precisa de ligar fisicamente o aparelho ao computador. Por isso, o risco é maior em máquinas que ficam em locais acessíveis a outras pessoas, como escritórios, salas de aula, quiosques ou servidores mal protegidos, e para quem liga pens encontradas ou oferecidas por desconhecidos.

## O estado actual

A correcção já foi feita em Setembro, mas os detalhes só agora foram publicados. Isto quer dizer que os sistemas Linux actualizados nos últimos meses já estão protegidos. Quem usa Linux deve instalar as actualizações mais recentes do seu sistema. Quem gere computadores numa empresa ou escola deve confirmar que todas as máquinas estão actualizadas. Muitos aparelhos que usam Linux por dentro, como alguns routers ou boxes de televisão, dependem do fabricante para receber correcções, por isso vale a pena verificar se há actualizações disponíveis.

Para qualquer utilizador, a regra de sempre continua válida: não ligue ao computador pens, cabos ou outros aparelhos USB de origem desconhecida, mesmo que pareçam inofensivos.
