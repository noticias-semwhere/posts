---
titulo: Falha grave no TeamCity ameaça sistemas que criam programas
resumo: A JetBrains corrigiu uma falha grave no TeamCity, usado por empresas para montar e testar os seus programas. Um hacker podia fazer-se passar por uma máquina de confiança e alterar o que é produzido.
data: 2026-12-03
nivel: ALTO
tema: ciberseguranca
ilustracao: cadeia
caixa: O QUE FAZER
acao: Quem gere servidores TeamCity instalados na empresa deve actualizar já para uma versão corrigida. A versão na nuvem não precisa de acção e o utilizador comum não precisa de fazer nada.
fontes:
  - nome: "The Hacker News: Critical JetBrains TeamCity Flaw Lets Attackers Hijack Build Agents Without Authentication"
    url: https://thehackernews.com/2026/12/critical-jetbrains-teamcity-flaw-lets.html
---
A JetBrains, empresa que faz ferramentas para programadores, revelou na quarta-feira uma falha de segurança grave no TeamCity, um sistema que muitas empresas usam para montar, testar e publicar automaticamente os seus programas. A falha (CVE-2026-136858) tem nota 9,1 em 10 na escala de gravidade CVSS e afecta todas as versões instaladas nos servidores das próprias empresas.

## O que se passa

O TeamCity funciona com um servidor central e várias máquinas auxiliares, chamadas agentes, que fazem o trabalho de montar os programas. A falha permite que um atacante, sem senha e apenas com acesso ao servidor pela Internet, se faça passar por um desses agentes de confiança.

A partir daí, pode interceptar os trabalhos, ver segredos usados na montagem dos programas (como chaves de acesso) e alterar os ficheiros produzidos. Se esses ficheiros forem usados noutros trabalhos, o código do atacante pode acabar a correr dentro da empresa ou nos programas que ela entrega aos clientes. É o tipo de ataque a fornecedores que mais preocupa os especialistas, porque uma só intrusão pode atingir muitas pessoas.

## Estado actual

A falha foi descoberta pelo investigador Jiawei Guo e comunicada à JetBrains a 24 de Novembro. A empresa diz não ter encontrado sinais de ataques. As versões corrigidas são a 2026.1.7, a 2026.2.3 e a 2026.3; quem não puder reiniciar o servidor pode aplicar um módulo de correcção disponível para versões a partir da 2021.2. O TeamCity Cloud, a versão gerida pela própria JetBrains, não precisa de acção.

Há quatro meses, outra falha do TeamCity (CVE-2026-63077) foi usada em ataques reais, segundo a CISA, a agência de cibersegurança dos EUA, o que mostra que os hackers costumam aproveitar estas falhas depressa.

## Porque importa

Bancos, operadoras e empresas de software, também em Angola, usam ferramentas deste tipo. Quem gere o TeamCity deve actualizar já e, como protecção extra, limitar o acesso à área dos agentes apenas aos endereços das máquinas da empresa.
