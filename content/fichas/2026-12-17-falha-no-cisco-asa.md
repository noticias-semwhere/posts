---
nome: Falha no Cisco ASA
codigo: CVE-2026-131524
categoria: "Falha · Cisco ASA"
severidade: CRÍTICA
nota: "10,0"
data: 2026-12-17
noticia: hackers-atacam-firewalls-da-cisco
resumo: "Falha de nota máxima no servidor web da VPN das firewalls Cisco Secure ASA e FTD. Hackers já a usam para tomar controlo total dos equipamentos sem senha."
linhas:
  - rotulo: Revelada
    texto: "A 15 de Dezembro de 2026, pela Cisco. A falha foi detectada pela equipa de segurança da empresa durante um caso de apoio a clientes."
  - rotulo: Onde está
    texto: "No servidor web da VPN das firewalls Secure ASA (133 versões, desde a 9.16.1) e FTD (60 versões, desde a 7.0.0), quando a VPN SSL ou a VPN IKEv2 de acesso remoto estão activas."
  - rotulo: O que faz
    texto: "Permite a um atacante remoto, sem qualquer senha, executar comandos com controlo total (root) ou fazer a firewall falhar e deixar a rede sem protecção."
  - rotulo: Alvos conhecidos
    texto: "Empresas e organismos públicos que usam estas firewalls para dar acesso remoto aos funcionários. A Cisco não revelou as organizações atingidas."
  - rotulo: Ataques
    texto: "Confirmados. A Cisco soube dos ataques em Novembro de 2026 e a CISA, a agência de cibersegurança dos EUA, juntou a falha à lista de falhas exploradas."
  - rotulo: Correcção
    texto: "Disponível desde 16 de Setembro de 2026. ASA 9.20, 9.22 e 9.24 e FTD 7.4, 7.6 e 10.1 têm actualizações próprias; as outras versões exigem migração."
acao: Quem gere firewalls Cisco ASA ou FTD deve actualizar já. O utilizador comum não precisa de fazer nada.
fontes:
  - nome: "The Hacker News: Cisco Discloses Actively Exploited CVSS 10.0 VPN Flaw in ASA and FTD Firewalls"
    url: https://thehackernews.com/2026/12/cisco-discloses-actively-exploited-cvss.html
---
No mesmo dia, a Cisco publicou um aviso separado com mais quatro falhas no início de sessão da VPN SSL: a CVE-2026-131525 (nota 7,4), que permite saltar a autenticação, descoberta por investigadores da Armadin e da watchTowr, e as CVE-2026-131527, CVE-2026-131526 e CVE-2026-131529, que permitem tomar sessões de outros utilizadores. A empresa diz não ter sinais de ataques a estas quatro. Não há forma de contornar a falha principal sem actualizar, e as versões de Janeiro de 2027 ainda não foram lançadas. A falha não afecta o Secure FMC nem os produtos de firewall e gestão na nuvem.
