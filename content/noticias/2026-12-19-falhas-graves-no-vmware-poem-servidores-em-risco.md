---
titulo: Falhas graves no VMware põem servidores das empresas em risco
resumo: A Broadcom corrigiu 13 falhas no VMware, três delas críticas. As mais graves permitem sair de um computador virtual e controlar o servidor real onde ele funciona.
data: 2026-12-19
nivel: ALTO
tema: ciberseguranca
ilustracao: cloud
caixa: O QUE FAZER
acao: Quem gere servidores VMware deve instalar já as correcções da Broadcom. O utilizador comum não precisa de fazer nada.
fontes:
  - nome: "The Hacker News: Critical VMware Flaws Could Enable VM Escape and Arbitrary Code Execution on Hosts"
    url: https://thehackernews.com/2026/12/four-critical-vmware-flaws-could-enable.html
  - nome: "SecurityWeek: In Other News: Deloitte Breach Affects 390k, Google's Gemini Titanium, Record Crypto Theft"
    url: https://www.securityweek.com/in-other-news-deloitte-breach-affects-390k-googles-gemini-titanium-record-crypto-theft/
---
A Broadcom, dona do VMware, corrigiu 13 falhas de segurança nos seus programas de virtualização, três delas consideradas críticas. As mais graves permitem a um atacante sair de dentro de um computador virtual e correr programas no servidor real que o aloja, segundo o The Hacker News, que noticiou as correcções a 18 de Dezembro.

## O que se passa

O VMware é usado por muitas empresas para dividir um servidor potente em vários "computadores virtuais", cada um com o seu sistema e as suas aplicações. É como um prédio dividido em apartamentos: cada inquilino tem a sua porta. Estas falhas funcionam como uma passagem secreta que deixa quem está num apartamento entrar na casa das máquinas do prédio inteiro.

Na prática, um atacante que já controle um computador virtual pode usar a falha para chegar ao servidor principal (fuga da máquina virtual, ou "VM escape") e, a partir daí, a todos os outros computadores virtuais que lá funcionam.

## Outra falha ainda sem correcção

No mesmo período, a Broadcom alertou para outra falha crítica, ligada ao Kubernetes (CVE-2026-126533), que afecta vários produtos VMware e pode dar acesso a um grupo inteiro de servidores. Para essa ainda não há correcção, apenas medidas alternativas indicadas pela empresa, segundo a SecurityWeek.

## Porque importa

Os servidores VMware são um alvo preferido dos grupos que bloqueiam sistemas e exigem resgate (ransomware), porque um só ataque pode paralisar dezenas de sistemas de uma empresa de uma vez. Bancos, operadoras, empresas públicas e privadas, também em Angola, usam este tipo de tecnologia nos seus centros de dados.

Quem gere servidores VMware deve instalar as correcções da Broadcom o mais depressa possível e aplicar as medidas alternativas para a falha do Kubernetes. Os clientes destas empresas não precisam de fazer nada.
