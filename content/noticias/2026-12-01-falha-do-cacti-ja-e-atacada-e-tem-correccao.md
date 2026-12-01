---
titulo: Falha do Cacti já está a ser atacada, mas já há correcção
resumo: A falha 4HTTP2SHELL no Cacti, um programa que vigia as redes das empresas, já é alvo de ataques. Os responsáveis do programa lançaram a correcção, que vai entrar na versão 1.2.32.
data: 2026-12-01
nivel: ALTO
tema: ciberseguranca
ilustracao: firewall
caixa: O QUE FAZER
acao: Quem gere o Cacti deve instalar já a correcção, desligar a conta de convidado e deixar o programa acessível só a partir de redes de confiança. O utilizador comum não precisa de fazer nada.
fontes:
  - nome: "SecurityWeek: '4HTTP2SHELL' Cacti Vulnerability Exploited in Attacks"
    url: https://www.securityweek.com/4http2shell-cacti-vulnerability-exploited-in-attacks/
  - nome: "The Hacker News: Unpatched Cacti Zero-Day Enables RCE in Just Four HTTP Requests via Guest Access"
    url: https://thehackernews.com/2026/11/unpatched-cacti-zero-day-enables-rce-in.html
---
A falha do Cacti revelada na semana passada, conhecida como 4HTTP2SHELL, já está a ser usada em ataques. Segundo a SecurityWeek, as empresas de segurança Previdian e watchTowr detectaram as primeiras tentativas a 27 de Novembro, um dia depois de ter sido publicado na Internet o código que mostra como aproveitar a falha. Só a Previdian contou cerca de 1800 tentativas.

## O que se passa

O Cacti é um programa gratuito usado por muitas empresas e operadoras para vigiar o tráfego e o estado das suas redes. A falha permite a um atacante, através da conta de convidado, enganar a base de dados do programa (uma técnica chamada injecção de SQL) e acabar por executar comandos no servidor. A nota de gravidade é de 8,8 em 10. A falha foi testada na versão 1.2.31 com a conta de convidado ligada e ainda não tinha código CVE à data da notícia.

## O que mudou

Quando o noticias.semwhere falou deste caso a 27 de Novembro, não havia correcção nem ataques confirmados. Agora as duas coisas mudaram. O investigador Amdadul Bari tinha avisado os responsáveis do Cacti em privado a 19 de Novembro e, no sábado, estes anunciaram que as correcções já estão disponíveis para a versão 1.2.31, para o ramo 1.2.x e para o ramo de desenvolvimento. Vão também entrar na próxima versão, a 1.2.32.

## Quem deve agir

Os técnicos que gerem servidores com o Cacti devem instalar a correcção quanto antes. Enquanto não o fazem, a recomendação é desligar a conta de convidado, deixar o programa acessível apenas a partir de redes de confiança, rever alterações inesperadas nas contas de utilizador e dar a cada conta só as permissões de que precisa.

## Porque importa

Um programa que vigia a rede costuma ter uma visão privilegiada de tudo o que se passa dentro de uma empresa. Se for tomado por hackers, pode servir de porta de entrada para o resto dos sistemas. O utilizador comum não precisa de fazer nada, mas empresas angolanas que usem o Cacti devem confirmar se estão protegidas.
