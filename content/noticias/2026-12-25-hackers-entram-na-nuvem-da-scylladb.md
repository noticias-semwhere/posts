---
titulo: Hackers entram na nuvem da ScyllaDB
resumo: Entre 16 e 19 de Dezembro, um atacante entrou nos sistemas da ScyllaDB e leu dados de 11 clientes. A empresa confirma e diz não haver sinais de dados alterados.
data: '2026-12-25'
nivel: ALTO
tema: ciberseguranca
ilustracao: fuga-dados
caixa: O QUE FAZER
acao: Clientes devem trocar as senhas das bases de dados e rever os acessos desde 16 de Dezembro.
fontes:
- nome: 'SecurityWeek: ScyllaDB Cloud Breach Exposes Customer Data and Source Code'
  url: https://www.securityweek.com/scylladb-cloud-breach-exposes-customer-data-and-source-code/
- nome: 'ScyllaDB: Scylla Cloud security incident'
  url: https://www.scylladb.com/2026/12/19/scylla-cloud-security-incident/
---

A ScyllaDB, empresa de bases de dados na nuvem, confirmou que um atacante entrou na sua plataforma Scylla Cloud entre 16 e 19 de Dezembro. Onze clientes foram afectados e houve extracção de dados num pequeno número de sistemas.

## O que se sabe

O ataque começou com uma falha de dia zero num serviço interno de monitorização de compilações. Com ela, o atacante roubou um código de administrador do Jenkins, a ferramenta que a empresa usa para montar o software, e daí tirou as credenciais guardadas. Copiou repositórios privados no GitHub e, em 17 horas, chegou ao controlo da produção, onde estavam as senhas das bases de dados dos clientes.

A ScyllaDB descobriu o caso a 18 de Dezembro, ao ver regras de firewall estranhas na conta de um cliente. Cortou o acesso, mas o atacante voltou a 19 com credenciais que ainda não tinham sido revogadas. A empresa fez então uma segunda ronda de contenção e trocou segredos e senhas.

## O que está confirmado e o que não está

A ScyllaDB confirma o incidente, os 11 clientes e a ausência de provas de alteração de dados. Diz que só o Scylla Cloud foi afectado e que os ficheiros de instalação não foram mexidos.

## O que fazer

Os clientes devem trocar as credenciais de todas as bases de dados, rever como foram usadas desde 16 de Dezembro, retirar endereços desconhecidos das listas de acesso e apagar permissões ou utilizadores que não criaram.
