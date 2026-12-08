---
titulo: Hackers roubam chaves da HashiCorp
resumo: Hackers usaram contas automáticas da HashiCorp para levar senhas e chaves de vários projectos. A empresa pede que se parem as actualizações automáticas do Terraform e do Vault.
data: 2026-12-08
nivel: ALTO
tema: ciberseguranca
ilustracao: cadeia
caixa: O QUE FAZER
acao: Quem gere sistemas com Terraform ou Vault deve suspender as actualizações automáticas, fixar as versões em uso e descarregar só de canais oficiais, como o Terraform Registry.
fontes:
  - nome: "The Hacker News: HashiCorp Urges Users to Pause Automated Terraform and Vault Upgrades After CI Attack"
    url: https://thehackernews.com/2026/12/hashicorp-urges-users-to-pause.html
---
A HashiCorp, a empresa que faz o Terraform e o Vault, programas usados por muitas empresas para gerir servidores e guardar senhas, pediu aos clientes que parem temporariamente as actualizações automáticas. Na semana passada, hackers usaram contas automáticas da própria empresa para correr código que roubava senhas e chaves nos seus projectos. A empresa publicou um aviso de segurança a 7 de Dezembro.

## O que se passa

Segundo a empresa de segurança Aikido, o ataque durou cerca de seis horas num sábado. Duas contas automáticas (bots) enviaram alterações para 12 projectos no GitHub, incluindo o Vault, o Packer e as ligações do Terraform à Amazon, à Google e à Microsoft. Esse código lia os segredos guardados nos projectos e enviava-os para servidores externos.

A SafeDep diz que os segredos chegaram aos servidores do atacante a partir de quatro projectos. Num deles, ficaram expostas chaves usadas para assinar e publicar novas versões dos programas. A StepSecurity conta que o atacante mudou de técnica seis vezes em cerca de 80 minutos.

## Quem está em risco

A HashiCorp diz que, até agora, não encontrou versões publicadas que tenham sido alteradas. Mas como as chaves de assinatura podem ter sido vistas, não é possível excluir que alguém as use para criar versões falsas. É como perder o carimbo oficial de uma empresa: até ser trocado, alguém pode carimbar documentos falsos.

Os segredos que cada empresa guarda no seu próprio Vault não estão envolvidos, segundo os dados públicos.

## O que fazer

Quem gere sistemas com estes programas deve suspender as actualizações automáticas até a investigação terminar, fixar as versões em uso e descarregar só de canais oficiais. O utilizador comum não precisa de fazer nada.
