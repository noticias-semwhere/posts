---
titulo: Linux tinha porta escondida há um ano
resumo: Investigadores da Google descobriram uma porta dissimulada no Anacron, um programa do Linux que agenda tarefas. Esteve escondida cerca de um ano nos pacotes do Debian e chegou ao Ubuntu.
data: '2026-12-26'
nivel: ALTO
tema: ciberseguranca
ilustracao: cadeia
caixa: O QUE FAZER
acao: Quem usa Debian ou Ubuntu deve instalar as actualizações de segurança assim que estiverem disponíveis.
fontes:
- nome: The Hacker News
  url: https://thehackernews.com/2026/12/google-uncovers-linux-backdoor-hidden.html
- nome: BleepingComputer
  url: https://www.bleepingcomputer.com/news/security/google-finds-year-old-anacron-backdoor-affecting-debian-ubuntu-kali-linux/
- nome: Linuxiac
  url: https://linuxiac.com/year-old-backdoor-discovered-in-anacron-packages-shipped-by-debian-ubuntu/
---

Investigadores da Google descobriram uma porta dissimulada (backdoor) no Anacron, um programa do Linux que agenda tarefas para serem executadas mais tarde. A alteração maliciosa entrou nos pacotes do Debian em Dezembro de 2025 e passou despercebida cerca de um ano. Permite a um atacante executar código com os máximos poderes no computador.

## O que se sabe

O caso foi divulgado por Charlie Schaezlein, investigador de segurança da Google, na lista de correio oss-security. Segundo ele, a porta dissimulada afecta as versões 2.3-46 a 2.3-53 do Anacron nos pacotes do Debian. Permite executar um pequeno programa de 4 KB, desde que corresponda a um código de verificação (hash) previamente definido, com poderes de administrador (root). O programa em si é desconhecido, mas o investigador acredita que serviria para descarregar e executar mais código.

A alteração foi introduzida num commit de 16 de Dezembro de 2025, apresentado como correcção de um problema que o próprio autor tinha comunicado quase um mês antes. Ou seja, o código malicioso veio dentro de uma correcção aparentemente legítima.

## Quem está em risco

Segundo o BleepingComputer, a falha deu a atacantes locais a possibilidade de obter acesso de administrador. Esteve em versões ainda em preparação do Debian e na versão estável Ubuntu 26.10. Um atacante local é alguém que já tem alguma forma de acesso ao computador, por exemplo através de uma conta comum. Por isso, o risco é maior em máquinas partilhadas ou onde outro ataque já tenha dado um primeiro acesso.

## O que está confirmado e o que não está

Está confirmado pelo investigador da Google que existe uma porta dissimulada com estas características nas versões indicadas. Não se sabe quem está por trás da alteração nem se a porta chegou a ser usada em ataques reais. Também não se conhece o programa que ela permitia executar.

O RuntimeWire noticiou que já foram publicadas versões corrigidas, incluindo para o Ubuntu 26.10 e para a versão em desenvolvimento do Debian.

## O que fazer

Quem usa Debian, Ubuntu ou distribuições derivadas deve instalar as actualizações de segurança assim que estiverem disponíveis para a sua versão. Os administradores devem verificar se o pacote anacron instalado está entre as versões afectadas. O caso lembra que um código malicioso pode vir escondido numa correcção que parece normal.
