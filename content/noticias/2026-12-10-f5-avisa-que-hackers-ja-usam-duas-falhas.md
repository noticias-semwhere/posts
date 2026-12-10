---
titulo: F5 avisa que hackers já usam duas falhas nos seus produtos
resumo: A F5, fabricante de equipamentos de rede usados por grandes empresas, diz que duas falhas já estão a ser atacadas. Uma delas, no BIG-IP, permite correr programas à distância.
data: 2026-12-10
nivel: ALTO
tema: ciberseguranca
ilustracao: firewall
caixa: O QUE FAZER
acao: Quem gere equipamentos F5 deve aplicar já as correcções indicadas pela empresa. O utilizador comum não precisa de fazer nada.
fontes:
  - nome: "The Hacker News: F5 Warns of Two Actively Exploited Flaws, Including Critical BIG-IP RCE Vulnerability"
    url: https://thehackernews.com/2026/12/f5-warns-of-two-actively-exploited.html
---
A F5, empresa norte-americana que fabrica equipamentos que distribuem e protegem o tráfego de grandes redes, alertou esta quinta-feira que hackers já estão a usar duas falhas de segurança nos seus produtos. Uma delas é considerada crítica e afecta o BIG-IP, um dos equipamentos mais usados por grandes empresas para gerir o acesso a sites e aplicações.

## O que se passa

A falha mais grave, no BIG-IP, permite que um atacante corra programas no equipamento à distância. Na prática, quem a aproveita pode controlar uma peça que fica à entrada da rede da empresa, por onde passam os acessos dos clientes e dos funcionários.

A segunda falha (CVE-2026-144435) afecta o F5 AI Guardrails e o AI Red Team, produtos da F5 ligados à segurança de sistemas de inteligência artificial. Tem uma nota de 8,5 em 10 na versão mais recente da escala de gravidade. Só pode ser usada quando uma opção que vem desligada de origem foi activada, e exige uma conta de administrador. Nesse caso, o atacante consegue fazer pedidos a serviços internos da rede que não deviam estar ao seu alcance. A correcção está na versão 10.160.5.1.

## Quem está em risco

Os equipamentos BIG-IP são comuns em bancos, operadoras de telecomunicações, governos e grandes empresas. Como ficam na fronteira entre a Internet e a rede interna, são alvos muito procurados. No passado, falhas neste tipo de equipamento serviram para roubar dados e instalar programas de espionagem.

## Porque importa

Quando um fabricante confirma que uma falha já está a ser atacada, o tempo para corrigir é curto. As equipas técnicas devem actualizar os equipamentos, rever os registos de acesso à procura de sinais de intrusão e limitar o acesso às páginas de gestão. Para o cidadão comum não há nada a fazer, mas estes ataques podem, mais tarde, afectar serviços que usa todos os dias, como a banca online.
