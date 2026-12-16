---
titulo: Ataque a fabricante de motores alemã infecta centenas de empresas
resumo: Hackers invadiram o serviço de actualizações de um programa de diagnóstico da Deutz e espalharam um vírus que rouba senhas. A Microsoft conta mais de mil computadores afectados em centenas de empresas.
data: 2026-12-16
nivel: ALTO
tema: ciberseguranca
ilustracao: cadeia
caixa: O QUE FAZER
acao: Quem usa o programa SerDia, da Deutz, deve travar as actualizações automáticas, isolar os computadores afectados e trocar senhas e chaves de acesso.
fontes:
  - nome: "SecurityWeek: Supply Chain Attack on Engine Manufacturer Impacts Hundreds of Organizations"
    url: https://www.securityweek.com/supply-chain-attack-on-engine-manufacturer-impacts-hundreds-of-organizations/
---
Hackers invadiram o serviço que distribui as actualizações do SerDia, um programa de diagnóstico de motores da fabricante alemã Deutz, e usaram-no para espalhar um vírus que rouba senhas. Segundo a Microsoft, mais de mil computadores em centenas de empresas foram atingidos. A empresa de segurança Field Effect foi a primeira a dar o alerta, a 4 de Dezembro.

## O que se passa

Este tipo de ataque chama-se "ataque à cadeia de fornecimento": em vez de atacar cada empresa, os criminosos atacam um fornecedor em quem todas confiam. É como envenenar a fonte de água de um bairro em vez de bater a cada porta.

A Microsoft viu as primeiras infecções a 2 de Dezembro e a distribuição em massa no dia seguinte. As actualizações falsas saíam do domínio usado para o diagnóstico (deutz-diagnose), que foi invadido; o site principal da Deutz não foi afectado. O vírus usava pequenos programas de comandos (scripts VBScript) para recolher senhas guardadas nos computadores.

A Microsoft acredita que o ataque foi automatizado com uma ferramenta ofensiva que usa agentes de inteligência artificial, possivelmente baseada no programa de código aberto Artex. O grupo responsável não foi identificado.

## Quem está em risco

O SerDia é usado por oficinas, frotas e empresas que fazem a manutenção de motores industriais e de máquinas. Quem não usa este programa não é afectado. O utilizador comum não precisa de fazer nada.

## O estado actual

À data da publicação, o ataque ainda estava em curso. A Microsoft recomenda isolar os computadores afectados, apagar o que o vírus deixou para voltar a arrancar, trocar senhas e chaves, reinstalar as máquinas comprometidas e desligar o actualizador do SerDia até a Deutz publicar instruções de recuperação confirmadas.

## Porque importa

Os ataques a fornecedores multiplicam o estrago: uma única invasão chega a centenas de clientes de uma vez. É um lembrete de que até as actualizações oficiais podem ser usadas pelos hackers quando o fornecedor é atacado.
