---
nome: Falha no FortiWeb
codigo: CVE-2026-142383
categoria: Falha · FortiWeb
severidade: CRÍTICA
nota: "9,8"
data: 2026-12-18
noticia: hackers-deixam-acessos-escondidos-na-fortinet
resumo: "Falha no FortiWeb, a firewall de sites da Fortinet, que deixa entrar como administrador sem senha. Já está a ser usada para criar contas escondidas que sobrevivem à actualização."
linhas:
  - rotulo: Revelada
    texto: "Divulgada pela Fortinet com a correcção, na semana anterior a 17 de Dezembro de 2026."
  - rotulo: Onde está
    texto: "Na interface de gestão do FortiWeb, versões 7.2.12, 7.4.10 a 7.4.13, 7.6.5 a 7.6.9 e 8.0.2 a 8.0.5."
  - rotulo: O que faz
    texto: "Falha de travessia de caminhos (path traversal): permite a um atacante remoto, sem senha, contornar a autenticação e dar ordens como administrador."
  - rotulo: Alvos conhecidos
    texto: "Empresas e instituições que protegem sites e aplicações com o FortiWeb, sobretudo com o painel de gestão exposto à Internet."
  - rotulo: Ataques
    texto: "Vistos pela Lava Security desde 15 de Dezembro: contas de administrador escondidas, roubo da configuração e de senhas. A CISA juntou-a ao catálogo de falhas exploradas (KEV) a 16 de Dezembro."
  - rotulo: Correcção
    texto: "Sim: versões 7.2.13, 7.4.14, 7.6.10 e 8.0.6 ou mais recentes. A actualização não remove contas já criadas pelos atacantes."
acao: "Quem gere FortiWeb deve actualizar, rever e apagar contas de administrador desconhecidas, retirar a gestão da Internet e trocar senhas e chaves se houver sinais de invasão."
fontes:
  - nome: "The Hacker News: Hackers Exploit Critical FortiWeb Flaw to Plant Admin Backdoors that Survive Patching"
    url: https://thehackernews.com/2026/12/hackers-exploit-critical-fortiweb-flaw.html
  - nome: "SecurityWeek: Recently Patched FortiWeb Vulnerability Comes Under Attack"
    url: https://www.securityweek.com/recently-patched-fortiweb-vulnerability-comes-under-attack/
---

Segundo os investigadores Michael Katchinskiy e Shaul Rachmani, da Lava Security, os atacantes criam as contas num dia e voltam no dia seguinte para, em menos de duas horas, copiar a configuração, recuperar senhas guardadas e chegar a aplicações internas protegidas pelo FortiWeb. A agência dos EUA deu às entidades federais até 19 de Dezembro para corrigir. No mesmo período, a CISA pôs no catálogo a falha CVE-2026-131524 das firewalls Cisco ASA e FTD, com o mesmo prazo.
