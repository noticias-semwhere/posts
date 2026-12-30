---
titulo: "Apache invadida através de uma demonstração"
resumo: "Um intruso entrou em sistemas internos da Apache Software Foundation por um site de demonstração do programa Syncope. A Apache diz que o código dos seus projectos não foi afectado."
data: 2026-12-30
nivel: ALTO
tema: ciberseguranca
ilustracao: cadeia
caixa: "O QUE FAZER"
acao: "Quem usa o Apache Syncope deve instalar a versão 4.1.5 ou 4.2.0 e remover o conector CMD."
fontes:
  - nome: "The Hacker News: Apache Software Foundation Breached via Public Syncope Demo, Exposing Backups and Credentials"
    url: https://thehackernews.com/2026/12/apache-software-foundation-breached-via.html
  - nome: "Apache Infrastructure: Security notice"
    url: https://infra.apache.org/blog/security-notice-2026.html
---

A Apache Software Foundation, que mantém programas de código aberto muito usados, confirmou que um intruso entrou em alguns dos seus sistemas internos, em cópias de segurança e nas credenciais lá guardadas. A intrusão foi detectada a 8 de Dezembro.

## Como entrou

A porta de entrada foi um site público de demonstração do Apache Syncope, o programa de gestão de identidades da própria fundação. A demonstração dava aos visitantes uma conta de administrador para testes. Nas versões afectadas, um conector incluído por defeito permite a um administrador executar comandos no servidor. A falha tem o código CVE-2026-149407 e nota 7,2 em 10, que parte do princípio de que o atacante já é administrador, como acontecia na demonstração.

## O que a fundação fez e diz

A Apache desligou a demonstração, fechou os caminhos do intruso, trocou as credenciais expostas e avisou quem precisa de agir. Diz não acreditar que o código dos projectos tenha sido afectado.

O aviso não diz se houve dados copiados, se as credenciais expostas foram usadas noutros sítios, nem quem está por trás do acesso.

## Quem deve agir

Os ramos 3.0.x, 4.0.x e 4.1.x do Syncope estão afectados. A correcção está nas versões 4.1.5 e 4.2.0, lançadas a 18 de Dezembro. Mesmo depois de actualizar, confirme que o ficheiro do conector CMD não está na pasta de módulos, apagá-lo se estiver e reiniciar o servidor do Syncope.
