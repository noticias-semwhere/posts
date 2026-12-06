---
nome: Falha no Veeam
codigo: CVE-2026-58073
categoria: Falha · Veeam
severidade: CRÍTICA
nota: "9,5"
data: 2026-12-06
noticia: hackers-ja-atacam-falhas-graves-no-veeam
resumo: Uma falha no Veeam Service Provider Console deixa um atacante sem senha fingir ser um agente gerido e ficar com as suas credenciais. Já está a ser atacada, avisa o Centro Canadiano de Cibersegurança.
linhas:
  - rotulo: Revelada
    texto: Corrigida e divulgada pela Veeam em Agosto de 2026. A União Europeia juntou-a à sua lista de falhas atacadas a 23 de Novembro.
  - rotulo: Onde está
    texto: Veeam Service Provider Console, a consola usada por prestadores de serviços para gerir cópias de segurança de vários clientes, em versões anteriores à 9.3.0.35057.
  - rotulo: O que faz
    texto: Permite a um atacante, sem senha, fazer-se passar por um agente gerido pela consola e obter as credenciais desse agente.
  - rotulo: Alvos conhecidos
    texto: Empresas de informática que prestam serviços de cópias de segurança a outras empresas. O aviso não nomeia vítimas.
  - rotulo: Ataques
    texto: O Centro Canadiano de Cibersegurança confirmou a 5 de Dezembro, no aviso AV26-777, que a falha está a ser atacada. Não há pormenores sobre os atacantes.
  - rotulo: Correcção
    texto: Sim, desde Agosto de 2026, na versão 9.3.0.35057 (artigo KB4893 da Veeam).
acao: Quem gere a consola Veeam deve instalar já a versão 9.3.0.35057 e trocar as credenciais dos agentes. O utilizador comum não precisa de agir.
fontes:
  - nome: "The Hacker News: Hackers Exploit 10 Veeam and OpenEMR Vulnerabilities in Active Cyberattacks"
    url: https://thehackernews.com/2026/12/hackers-exploit-10-veeam-and-openemr.html
---
O mesmo aviso da Veeam corrigiu uma segunda falha na consola, a CVE-2026-58072 (nota 9,0), que permite gravar ficheiros no servidor de gestão e pode levar a correr programas à distância. As duas estão a ser atacadas. Para aproveitar a CVE-2026-58073, o atacante só precisa de chegar à consola pela rede, sem conta nem senha, por isso as consolas expostas à Internet são as que correm mais risco. Além de actualizar, convém limitar o acesso à consola a redes de confiança e rever os registos à procura de agentes desconhecidos.
