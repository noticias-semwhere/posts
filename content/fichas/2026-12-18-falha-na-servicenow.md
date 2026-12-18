---
nome: Falha na ServiceNow
codigo: CVE-2026-138442
categoria: Falha · ServiceNow
severidade: CRÍTICA
nota: "9,3"
data: 2026-12-18
noticia: hackers-ja-atacam-falha-grave-da-servicenow
resumo: Falha na ServiceNow AI Platform que deixa um estranho, sem conta nem senha, sair da zona protegida e correr código. A ServiceNow confirmou ataques limitados antes da correcção.
linhas:
  - rotulo: Revelada
    texto: Em Dezembro de 2026, pela própria ServiceNow, no aviso KB3241765 e na descrição publicada no CVE.org.
  - rotulo: Onde está
    texto: Na ServiceNow AI Platform, versões Zurich, Australia e Brazil anteriores às actualizações indicadas pela empresa.
  - rotulo: O que faz
    texto: Permite fugir à "caixa fechada" (sandbox) onde correm os scripts da plataforma e executar código sem autenticação.
  - rotulo: Alvos conhecidos
    texto: Empresas e organismos que usam a plataforma para gerir serviços internos. A ServiceNow avisou directamente os clientes afectados, sem dizer quantos são.
  - rotulo: Ataques
    texto: Sim. A ServiceNow detectou exploração limitada antes da correcção, mas não revelou desde quando nem se os ataques tiveram sucesso.
  - rotulo: Correcção
    texto: Sim. Já aplicada pela ServiceNow nos serviços na nuvem; clientes e parceiros com instalação própria têm de aplicar as actualizações.
acao: Quem instala a ServiceNow nos próprios servidores deve aplicar já as actualizações. Os utilizadores comuns não precisam de fazer nada.
fontes:
  - nome: "The Hacker News: Critical ServiceNow AI Platform Bug Exploited in Attacks Allows Unauthenticated Code Execution"
    url: https://thehackernews.com/2026/12/critical-servicenow-ai-platform-bug.html
---
O mesmo aviso da ServiceNow corrige mais duas falhas: a CVE-2026-133518 (nota 6,9), um problema de controlo de acesso, e a CVE-2026-129922 (nota 8,7), que permite inserir código malicioso em páginas da plataforma (XSS). As versões corrigidas incluem, entre outras, Zurich Patch 12a W48, Australia Patch 5b W48 e Brazil Patch 2m. Para a falha principal, o atacante não precisa de conta: basta conseguir chegar à plataforma pela rede.
