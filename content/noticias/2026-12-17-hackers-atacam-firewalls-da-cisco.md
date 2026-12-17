---
titulo: Hackers atacam falha de nota máxima nas firewalls da Cisco
resumo: "A Cisco confirmou que hackers já usam uma falha com nota 10 nas firewalls ASA e FTD. A falha dá controlo total do equipamento sem senha e a CISA mandou corrigir com urgência."
data: 2026-12-17
nivel: CRÍTICO
tema: ciberseguranca
ilustracao: firewall
caixa: O QUE FAZER
acao: Quem gere firewalls Cisco ASA ou FTD com VPN deve instalar já a correcção ou migrar para uma versão suportada. O utilizador comum não precisa de fazer nada.
fontes:
  - nome: "The Hacker News: Cisco Discloses Actively Exploited CVSS 10.0 VPN Flaw in ASA and FTD Firewalls"
    url: https://thehackernews.com/2026/12/cisco-discloses-actively-exploited-cvss.html
---
A Cisco revelou a 15 de Dezembro uma falha de segurança com a nota máxima de gravidade (10 em 10) nas suas firewalls Secure ASA e FTD, e confirmou que hackers já a estão a usar. A falha (CVE-2026-131524) está no servidor web da VPN destes equipamentos e permite a um atacante, sem qualquer senha, executar comandos com controlo total ou deixar a firewall fora de serviço.

## O que se passa

As firewalls são a porta de entrada da rede de uma empresa: decidem quem entra e quem fica de fora. A VPN é o "túnel" que permite aos funcionários ligarem-se à rede a partir de casa. Segundo a Cisco, a falha afecta os equipamentos que têm a VPN SSL activa, ou a VPN de acesso remoto IKEv2 com serviços de cliente. A lista oficial inclui 133 versões do ASA, desde a 9.16.1, e 60 versões do FTD, desde a 7.0.0.

A equipa de segurança da Cisco diz que soube dos ataques em Novembro, durante o tratamento de um caso de apoio a clientes. A empresa não revelou quem está por trás nem quantas organizações foram atingidas.

## Quem está em risco

Estão em risco empresas, bancos, operadoras e organismos públicos que usam estas firewalls para dar acesso remoto aos funcionários. A CISA, a agência de cibersegurança dos EUA, juntou a falha à sua lista de falhas já exploradas e deu às agências federais até sábado para a corrigir.

## O estado actual

A correcção existe desde 16 de Setembro de 2026, numa actualização de reforço da segurança. As versões 9.20, 9.22 e 9.24 do ASA e as 7.4, 7.6 e 10.1 do FTD têm actualizações próprias; as restantes obrigam a mudar para uma versão suportada. Não há forma de contornar o problema sem actualizar.

No mesmo aviso, a Cisco corrigiu mais quatro falhas no início de sessão da VPN, uma delas permite saltar a autenticação. A empresa diz não ter sinais de ataques a essas quatro.

## E em Angola?

Firewalls Cisco são comuns em bancos, operadoras e grandes empresas angolanas. As equipas técnicas devem confirmar a versão instalada e actualizar sem esperar.
