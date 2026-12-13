---
titulo: Citrix corrige seis falhas graves no NetScaler
resumo: A Citrix publicou correcções para seis falhas críticas no NetScaler, usado por muitas empresas para o acesso remoto. Algumas podiam deixar hackers entrar sem senha ou correr programas no aparelho.
data: 2026-12-13
nivel: ALTO
tema: ciberseguranca
ilustracao: firewall
caixa: O QUE FAZER
acao: Quem gere aparelhos NetScaler deve instalar já as correcções da Citrix. O utilizador comum não precisa de fazer nada.
fontes:
  - nome: "The Hacker News: Citrix Patches Six Critical NetScaler Flaws That Could Allow RCE and Authentication Bypass"
    url: https://thehackernews.com/2026/12/citrix-patches-six-critical-netscaler.html
---
A Citrix lançou na sexta-feira correcções para seis falhas de segurança críticas no NetScaler, o equipamento que muitas empresas, bancos e organismos públicos usam para dar aos funcionários acesso remoto aos sistemas internos. A informação foi divulgada pelo The Hacker News.

## O que se passa

Segundo o The Hacker News, as falhas podem permitir duas coisas graves. A primeira é contornar a autenticação, ou seja, entrar no sistema sem uma senha válida. A segunda é a execução de código à distância (RCE, na sigla inglesa): o atacante consegue pôr o aparelho a correr programas à sua escolha, como se fosse o dono.

O NetScaler funciona como a porta de entrada da rede de uma empresa. Quem controla essa porta pode chegar a e-mails, ficheiros e sistemas internos.

## Porque é preocupante

Os aparelhos NetScaler já foram muitas vezes alvo de hackers. Nesta mesma semana, foi noticiado um programa espião que se instalava nestes equipamentos de forma difícil de remover. Quando surgem correcções para falhas críticas, os atacantes costumam estudá-las para atacar quem ainda não actualizou.

## Quem deve agir

As equipas de informática que gerem aparelhos NetScaler devem instalar as versões corrigidas o mais depressa possível e verificar se há sinais de acessos estranhos. O utilizador comum, que apenas usa o acesso remoto da empresa, não precisa de fazer nada além de seguir as indicações do seu departamento de informática.

## E em Angola?

Bancos, operadoras e empresas angolanas também usam equipamentos de acesso remoto como o NetScaler para que os funcionários trabalhem fora do escritório. Por isso, as equipas de informática locais devem confirmar se têm estes aparelhos na rede e, se tiverem, aplicar as correcções sem esperar. Uma falha deste tipo pode dar a um atacante a mesma entrada que tem um funcionário, ou até mais. Vale também a pena rever os registos de acesso das últimas semanas, para garantir que ninguém entrou antes de a correcção ser instalada.
