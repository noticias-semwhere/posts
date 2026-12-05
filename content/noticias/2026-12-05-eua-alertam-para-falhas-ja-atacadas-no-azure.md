---
titulo: EUA alertam para falhas já atacadas no Azure e no PingIDM
resumo: A CISA, agência de cibersegurança dos EUA, diz que hackers já usam três falhas graves no Azure da Microsoft e no PingIDM. Empresas de energia na Noruega foram alvo.
data: 2026-12-05
nivel: CRÍTICO
tema: ciberseguranca
ilustracao: cloud
caixa: O QUE FAZER
acao: Quem gere o Azure API Management Classic ou o PingIDM deve aplicar as correcções e trocar as senhas e chaves guardadas. O utilizador comum não precisa de fazer nada.
fontes:
  - nome: "The Hacker News: CISA Warns of 3 Critical PingIDM and Azure API Management Flaws Under Active Exploitation"
    url: https://thehackernews.com/2026/12/cisa-warns-of-3-critical-pingidm-and.html
---
A CISA, a agência de cibersegurança dos Estados Unidos, juntou na sexta-feira três falhas graves à sua lista de falhas que os hackers já estão a usar. Uma está no Azure API Management, um serviço da nuvem da Microsoft que as empresas usam para ligar as suas aplicações, e as outras duas estão no PingIDM, um programa da Ping Identity que gere quem pode entrar em que sistemas. As três foram descobertas por Bruno Mendes, investigador da empresa Ethiack.

## O que se passa

A falha mais grave (CVE-2026-139934) tem nota 9,8 em 10. Permite a alguém de fora, sem conta nem senha, enviar pedidos preparados ao serviço e fazer operações de administrador, incluindo mexer nos "segredos", isto é, senhas e chaves de acesso a outros sistemas. Só afecta o nível mais antigo do serviço, chamado Classic.

As duas falhas do PingIDM (CVE-2026-80325 e CVE-2026-80326) têm nota 9,3. Exigem uma conta no sistema, mas permitem a um utilizador com poucas permissões correr comandos no servidor ou dar a si próprio poderes que não devia ter.

## Quem está em risco

Cerca de uma semana antes do aviso da CISA, a NSM, a autoridade de segurança da Noruega, revelou que a falha do Azure estava a ser usada contra empresas de energia norueguesas. Não se sabe quem está por trás dos ataques e não foram divulgadas outras vítimas.

## O estado actual

A Microsoft corrigiu o seu serviço a 19 de Novembro, mas avisa que a correcção não anula senhas e chaves que já tenham sido roubadas. Por isso, recomenda a quem tinha o serviço exposto que troque todas as credenciais guardadas e verifique se houve actividade estranha. As agências federais dos EUA têm até 7 de Dezembro para resolver o problema.

## E em Angola?

Bancos, operadoras e empresas angolanas que usam a nuvem da Microsoft devem confirmar se têm o Azure API Management no nível Classic e, se for o caso, trocar as chaves já. Para o utilizador comum, não há nada a fazer.
