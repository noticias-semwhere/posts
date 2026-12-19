---
titulo: Teste de segurança da Microsoft deixou a nuvem Azure em baixo
resumo: Uma verificação de segurança interna activou um erro antigo e desligou servidores de armazenamento do Azure a 13 e 14 de Dezembro. A reposição completa levou cerca de 18 horas e meia.
data: 2026-12-19
nivel: INFO
tema: tecnologia
ilustracao: cloud
caixa: PORQUE IMPORTA
acao: Muitos sites, apps e empresas funcionam sobre o Azure. A Microsoft garante que não houve ataque e que os dados dos clientes não se perderam.
fontes:
  - nome: "SecurityWeek: Microsoft Security Scan Triggered Major Azure Outage"
    url: https://www.securityweek.com/microsoft-security-scan-triggered-major-azure-outage/
---
A grande falha do Azure, o serviço de computação na nuvem da Microsoft, a 13 e 14 de Dezembro, não foi causada por hackers. Foi provocada pela própria Microsoft. A empresa explicou que uma verificação de segurança interna activou um erro antigo num programa dos seus servidores, o que obrigou a desligar parte do armazenamento em várias regiões do mundo. A explicação foi noticiada pela SecurityWeek a 18 de Dezembro.

## O que se passou

O erro estava escondido no Host Agent, o programa que vigia e gere a saúde dos servidores do Azure. Quando a verificação de segurança o activou, o sistema desligou sozinho os servidores de armazenamento afectados, para proteger os dados dos clientes. É como um disjuntor que salta para evitar um curto-circuito: protege a casa, mas deixa-a sem luz.

A verificação terminou cerca de uma hora depois, mas voltar a ligar os servidores levou muito mais tempo. Mais de 99,9% dos dados voltaram a estar acessíveis em cerca de 11 horas, e todo o impacto nos clientes desapareceu ao fim de cerca de 18 horas e meia.

## Quem foi afectado

Mais de duas dezenas de serviços tiveram problemas, entre eles o Key Vault (onde as empresas guardam senhas e chaves), o Kubernetes, o DevOps, as máquinas virtuais e as bases de dados. Os clientes notaram falhas ao gravar e ler ficheiros, lentidão e serviços indisponíveis. A Microsoft não disse quantos clientes foram afectados.

## O estado actual

A Microsoft diz que não encontrou sinais de ataque nem de acesso indevido, e que os dados dos clientes não estiveram em risco de se perder. Para evitar que se repita, as novas verificações de segurança passam a ser introduzidas por fases. A correcção definitiva do erro deverá estar concluída em Abril de 2027.

## Porque importa

Muitos bancos, lojas online, apps e serviços públicos, também em África, funcionam em nuvens como o Azure. Quando uma delas falha, os efeitos chegam a pessoas que nem sabem que usam a Microsoft. O caso mostra ainda que as falhas graves nem sempre vêm de ataques: um simples teste interno pode parar serviços durante horas.
