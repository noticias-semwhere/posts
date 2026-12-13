---
titulo: O que acontece quando o fornecedor da nuvem é atacado
resumo: Quem aluga servidores pela Internet também fica exposto se o fornecedor for atacado. O caso da Latitude.sh, em que hackers entraram em 20 servidores de clientes, mostra como.
data: 2026-12-13
nivel: INFO
tema: ciberseguranca
ilustracao: cloud
caixa: O QUE FAZER
acao: Se usa serviços na nuvem, troque senhas e chaves de acesso sempre que o fornecedor avisar de um ataque e reveja quem tem acesso aos seus sistemas.
fontes:
  - nome: "BleepingComputer: Bare metal host Latitude.sh breach led to customer server hacks"
    url: https://bleepingcomputer.com/news/security/bare-metal-host-latitudesh-breach-led-to-customer-server-hacks
---
Muitas empresas já não têm os seus próprios servidores: alugam-nos pela Internet a um fornecedor, naquilo a que se chama "a nuvem". É prático e barato, mas tem um risco. Se o fornecedor for atacado, os clientes podem ser atingidos também. Foi o que aconteceu este mês à Latitude.sh, uma empresa de servidores dedicados que pertence ao grupo australiano Megaport, segundo o BleepingComputer.

## O que aconteceu na Latitude.sh

O ataque deixou fora de serviço a plataforma de gestão e as máquinas virtuais (servidores criados por software) dos clientes. A investigação confirmou que o atacante chegou a uma base de dados interna com dados de clientes. Dos cerca de 13 mil servidores de clientes analisados, houve acesso não autorizado a 20 e cinco ficaram totalmente comprometidos. Outros 3 mil ainda estavam a ser verificados a 9 de Dezembro.

A Megaport avisou a bolsa australiana e o centro de cibersegurança da Austrália (ACSC). Ninguém reivindicou o ataque.

## Porque o cliente também fica exposto

O fornecedor guarda as chaves que dão acesso aos servidores dos clientes. Se um hacker as apanhar, pode entrar nos sistemas de quem confiou no serviço, mesmo que esses clientes não tenham cometido nenhum erro. É como um condomínio onde o porteiro guarda as chaves de todos os apartamentos: se roubarem o quadro das chaves, todas as casas ficam em risco.

## O que a empresa pediu

A Latitude.sh mandou os clientes mudar as senhas de administrador, verificar se foram acrescentadas chaves de acesso (SSH) sem autorização, trocar os segredos guardados nos servidores e vigiar actividade estranha. Também anulou todas as chaves e credenciais e suspendeu temporariamente o acesso à sua interface de programação e às máquinas virtuais.

## E em Angola?

Bancos, operadoras, lojas online e serviços públicos angolanos usam cada vez mais a nuvem, muitas vezes de fornecedores estrangeiros. Para estas organizações, a regra é simples: quando o fornecedor anuncia um ataque, troca-se tudo o que dá acesso aos sistemas, sem esperar pela confirmação de que se foi atingido.
