---
titulo: Ataque deixa serviço da HashiCorp fora do ar e atinge clientes
resumo: A HashiCorp, empresa da IBM, confirmou que o ataque ao HCP Terraform atingiu alguns clientes. O serviço está parado desde quarta-feira e ainda não tem data de regresso.
data: 2026-12-12
nivel: ALTO
tema: ciberseguranca
ilustracao: cloud
caixa: O QUE FAZER
acao: Quem usa o HCP Terraform deve ver se recebeu aviso da HashiCorp, rever os registos de actividade e preparar a troca de senhas e chaves. O utilizador comum não precisa de fazer nada.
fontes:
  - nome: "The Hacker News: HashiCorp Confirms HCP Terraform Breach Impacted Customers as Service Remains Offline"
    url: https://thehackernews.com/2026/12/hashicorp-confirms-hcp-terraform-breach.html
---
A HashiCorp, empresa da IBM que faz programas usados por muitas empresas para gerir servidores na nuvem, confirmou que o ataque ao HCP Terraform atingiu um "pequeno grupo" de clientes, já avisados directamente. A actualização do boletim de segurança é de 11 de Dezembro, e o serviço continua fora do ar desde quarta-feira.

## O que se passa

O HCP Terraform é a versão na nuvem do Terraform, uma ferramenta que as empresas usam para criar e gerir servidores de forma automática. Por isso, guarda informação sensível: ficheiros que descrevem toda a infra-estrutura, senhas de acesso a serviços na nuvem e chaves de equipas e organizações. A empresa não diz se estes dados foram vistos pelos atacantes nem quantos clientes foram atingidos.

O serviço foi suspenso para conter o ataque e está a ser reforçado. A página de incidentes indica uma paragem total, sem data de regresso, que afecta também o HCP Waypoint.

## Ligação ao ataque anterior

No fim da semana passada, hackers usaram duas contas automáticas da empresa para pôr código que rouba senhas em 12 projectos no GitHub, segundo a empresa de segurança Aikido. Esse código não chegou às versões publicadas. A HashiCorp não diz se os dois incidentes estão ligados e afirma que não há sinais de que a sua chave de assinatura tenha sido comprometida. As versões que as empresas instalam nos seus próprios servidores (Vault, Terraform, Consul, Nomad e outras) não foram afectadas.

## Porque importa

Quando uma ferramenta destas é atacada, o risco passa para os clientes: com as chaves certas, um atacante pode entrar nas contas de nuvem de várias empresas. A HashiCorp recomenda suspender actualizações automáticas, obter extensões só de canais oficiais e preparar a troca de todas as credenciais guardadas no serviço.
