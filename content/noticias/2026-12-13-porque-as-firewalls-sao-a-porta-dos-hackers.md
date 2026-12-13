---
titulo: Porque as firewalls são a porta preferida dos hackers
resumo: A firewall é o porteiro da rede de uma empresa e quem a controla pode entrar em tudo. Um servidor de hackers descoberto pela SOCRadar tinha acessos a 238 firewalls FortiGate em 27 países.
data: 2026-12-13
nivel: INFO
tema: ciberseguranca
ilustracao: firewall
caixa: O QUE FAZER
acao: Quem gere FortiGate deve procurar contas de administrador desconhecidas, como forticloud-sync, rever regras automáticas e trocar senhas e certificados.
fontes:
  - nome: "BleepingComputer: Exposed ransomware server reveals 238 compromised FortiGate firewalls"
    url: https://bleepingcomputer.com/news/security/exposed-ransomware-server-reveals-238-compromised-fortigate-firewalls
---
Uma firewall é o equipamento que fica entre a rede de uma empresa e a Internet e decide o que pode entrar e sair. Funciona como o porteiro de um prédio. Se um intruso ficar com a chave do porteiro, passa a entrar e sair quando quer, sem levantar suspeitas. É por isso que os hackers gostam tanto de atacar firewalls.

## Um erro dos hackers mostrou o problema

A empresa de segurança SOCRadar encontrou um servidor de um grupo de ataques com resgate que tinha ficado aberto na Internet por engano. Lá dentro estavam sessões de administrador roubadas de 238 firewalls FortiGate, da Fortinet, em 27 países, além de dezenas de configurações exportadas, senhas de empresas e ferramentas para bloquear ficheiros. O programa de resgate usado chama-se Contracon e existe para Windows e para servidores VMware ESXi.

Não se sabe ao certo como os atacantes entraram. Os nomes das contas escondidas que criaram coincidem com duas falhas antigas do FortiOS (CVE-2024-55591 e CVE-2025-24472), mas isso não está confirmado.

## Porque é grave

Com o controlo da firewall, os hackers podem criar contas escondidas, copiar a configuração da rede e preparar o terreno para bloquear os sistemas e pedir resgate. Muitas vezes a empresa só percebe quando já é tarde.

## O que fazer

Quem gere equipamentos FortiGate deve procurar contas de administrador que não reconhece, em especial com o nome "forticloud-sync", e regras automáticas estranhas. Se houver sinais de intrusão, o conselho é reinstalar o equipamento, trocar senhas de administrador, VPN e LDAP, emitir novos certificados e limitar quem pode aceder ao painel de gestão.

## E em Angola?

O artigo não lista os 27 países afectados, por isso não se sabe se há vítimas africanas. Mas os FortiGate são muito usados por empresas e instituições em todo o mundo, incluindo em Angola. Qualquer organização que os tenha deve fazer esta verificação agora, mesmo que não note nada de anormal.
