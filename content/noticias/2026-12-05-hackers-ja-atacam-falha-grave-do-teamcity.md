---
titulo: Hackers já atacam falha grave do TeamCity
resumo: Um dia depois de revelada pela JetBrains, a falha do TeamCity já foi usada em ataques, diz a watchTowr. Permite roubar senhas e alterar os programas criados pelas empresas.
data: 2026-12-05
nivel: ALTO
tema: ciberseguranca
ilustracao: cadeia
caixa: O QUE FAZER
acao: Quem tem o TeamCity no próprio servidor deve actualizar já para as versões 2026.1.7, 2026.2.3 ou 2026.3, ou instalar o plugin de correcção. O utilizador comum não precisa de agir.
fontes:
  - nome: "SecurityWeek: JetBrains TeamCity Vulnerability Exploited One Day After Disclosure"
    url: https://www.securityweek.com/jetbrains-teamcity-vulnerability-exploited-one-day-after-disclosure/
---
A falha grave no TeamCity, revelada pela JetBrains na quarta-feira, já está a ser usada em ataques. Quem o confirma é a watchTowr, uma empresa de segurança, que detectou tentativas de ataque cerca de um dia depois do aviso nas suas armadilhas para hackers (honeypots). Na altura do aviso, a JetBrains dizia não conhecer ataques.

## O que se passa

O TeamCity é usado por muitas empresas para montar, testar e publicar automaticamente os seus programas. A falha (CVE-2026-136858) tem nota 9,1 em 10 e permite a um atacante fazer-se passar por um dos "agentes", os computadores que fazem esse trabalho. A partir daí, pode ver senhas e chaves usadas no processo e alterar os ficheiros produzidos, o que lhe permite esconder código malicioso em programas que depois chegam a outras pessoas.

Para atacar, o hacker precisa de adivinhar o número de identificação de um agente existente. A watchTowr avisa que, se a empresa usar uma numeração comum, isso é fácil. O mesmo atacante já tinha explorado outra falha grave em equipamentos da Palo Alto Networks.

## Quem está em risco

Todas as versões do TeamCity instaladas nos servidores das próprias empresas são afectadas. A versão na nuvem, o TeamCity Cloud, já foi corrigida automaticamente. Não há números sobre quantos servidores estão expostos.

## O estado actual

A correcção está nas versões 2026.1.7, 2026.2.3 e 2026.3. Para quem não pode actualizar já, a JetBrains criou um plugin de correcção que não obriga a reiniciar o servidor, e recomenda limitar o acesso ao endereço /app/agents a computadores de confiança. A watchTowr aconselha a tratar primeiro os servidores acessíveis pela Internet.

## Porque importa

Um ataque a um sistema que cria programas pode atingir muitas mais pessoas do que a empresa que o usa, porque o código alterado segue para os clientes. Empresas de software e bancos em Angola que usem o TeamCity devem actualizar hoje.
