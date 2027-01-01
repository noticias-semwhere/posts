---
titulo: Hackers acedem a sistema da Datadog e obtêm chaves, diz imprensa
resumo: Segundo o The Information, hackers acederam a um sistema da Datadog e obtiveram informação sensível, incluindo chaves de acesso. A empresa diz que o problema está resolvido.
data: 2027-01-01
nivel: ALTO
tema: ciberseguranca
ilustracao: fuga-dados
caixa: O QUE FAZER
acao: Se usa a Datadog, confirme se recebeu o aviso, troque as chaves de acesso ligadas à plataforma e veja nos registos usos estranhos.
fontes:
- nome: 'Reuters: Hackers breached Datadog system, accessed partner data, The Information reports'
  url: https://www.reuters.com/technology/hackers-breached-datadog-system-accessed-partner-data-information-reports-2026-12-31/
- nome: 'Channel NewsAsia: Datadog says partner network issue resolved after leaked employee credentials'
  url: https://www.channelnewsasia.com/business/cybersecurity-firm-datadog-says-partner-network-issue-resolved-after-leaked-employee-credentials-6745171
- nome: 'Datadog: State of Cloud Security 2026'
  url: https://www.datadoghq.com/newsroom/press-releases/datadog-state-of-cloud-security-report-2026/
---

A Datadog, empresa que vende serviços de monitorização e segurança para sistemas informáticos, sofreu uma intrusão, segundo o The Information. Os atacantes acederam a um sistema da empresa e obtiveram informação sensível, incluindo chaves de acesso (chaves de API). A notícia foi replicada pela Reuters e pelo Yahoo Finance, que refere uma queda das acções da Datadog.

## O que se sabe
O The Information diz ter visto um aviso de segurança que a Datadog enviou a um parceiro. No aviso, a empresa diz que uma parte não autorizada entrou num sistema no início desta semana e conseguiu obter informação sensível. A agência Channel NewsAsia escreve que a Datadog diz ter resolvido um problema na rede de parceiros depois de credenciais de funcionários terem sido expostas.

## Porque as chaves importam
As chaves de API da Datadog servem para enviar dados para a plataforma e fazer pedidos à sua interface. Quem as obtém pode tentar usá-las enquanto não forem anuladas. Num relatório de 10 de Novembro, a própria Datadog avisava que chaves de longa duração dão mais tempo a um atacante e recomendava usar acessos temporários sempre que possível.

## O que não está confirmado
Nas fontes que lemos, a Datadog não diz quantos parceiros foram afectados, que chaves foram vistas nem se houve dados de clientes. Também não explica como as credenciais dos funcionários foram expostas. Vimos apenas resumos das notícias, não o aviso original.

## Porque importa
A Datadog é usada por muitas empresas para vigiar os seus servidores. Quando um fornecedor assim é atacado, o risco passa para os clientes e parceiros, que podem ter de trocar chaves e rever acessos.

## E em Angola?
Se a sua empresa ou um fornecedor usa a Datadog, convém confirmar se recebeu o aviso, trocar as chaves de acesso ligadas à plataforma e ver nos registos se houve utilizações estranhas nos últimos dias.
