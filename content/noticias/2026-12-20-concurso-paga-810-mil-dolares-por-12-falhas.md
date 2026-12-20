---
titulo: Concurso de hackers paga 810 mil dólares por 12 falhas na nuvem
resumo: No concurso ZeroDay.Cloud da Wiz, investigadores mostraram 12 falhas desconhecidas em programas usados na nuvem. O vencedor levou 300 mil dólares.
data: 2026-12-20
nivel: INFO
tema: ciberseguranca
ilustracao: cloud
caixa: PORQUE IMPORTA
acao: Pagar a quem encontra falhas ajuda a corrigi-las antes de chegarem às mãos de criminosos, e os programas testados são a base de muitos serviços usados todos os dias.
fontes:
  - nome: "Wiz: ZeroDay.Cloud 2026 hacking competition results"
    url: https://www.wiz.io/blog/zeroday-cloud-2026-hacking-competition-results
  - nome: "SecurityWeek: In Other News: Deloitte Breach Affects 390k, Google's Gemini Titanium, Record Crypto Theft"
    url: https://www.securityweek.com/in-other-news-deloitte-breach-affects-390k-googles-gemini-titanium-record-crypto-theft/
---
Investigadores de segurança receberam 810 mil dólares por mostrarem 12 falhas até então desconhecidas em programas usados na nuvem, durante o concurso ZeroDay.Cloud. A competição foi organizada pela Wiz, uma empresa de segurança na nuvem, na conferência Black Hat Europe, com apoio da AWS (Amazon), da Google Cloud e da Microsoft. Os resultados foram destacados pela SecurityWeek a 18 de Dezembro.

## O que se passa

Neste tipo de concurso, especialistas em segurança, muitas vezes chamados "hackers éticos", tentam atacar programas reais em condições controladas. Quem consegue demonstrar uma falha nova recebe um prémio. As falhas reveladas chamam-se "dia zero" porque ninguém as conhecia, nem os próprios fabricantes.

O vencedor, Idan Avishai, recebeu 300 mil dólares. Conseguiu sair do isolamento de um contentor gVisor, uma "caixa" que serve para separar programas uns dos outros, e executar código no PostgreSQL, uma base de dados muito usada, sem precisar de qualquer senha.

## Que programas foram testados

Além do gVisor e do PostgreSQL, os alvos incluíram o Envoy, o Nvidia Container Toolkit, o LiteLLM, o núcleo do Linux, o Containerd e o Docker. São peças pouco conhecidas do público, mas fazem funcionar grande parte dos sites, aplicações e serviços de inteligência artificial que usamos todos os dias.

## Porque importa

Os concursos de falhas são uma forma de as encontrar e corrigir antes de os criminosos as descobrirem. Para as empresas que os patrocinam, pagar centenas de milhares de dólares sai muito mais barato do que um ataque real a milhões de clientes.

Para os jovens angolanos interessados em tecnologia, estes concursos e os programas de recompensas por falhas (bug bounty) mostram também uma carreira em crescimento: a segurança informática é uma das áreas mais procuradas, e muitos destes programas aceitam participantes de qualquer país.
