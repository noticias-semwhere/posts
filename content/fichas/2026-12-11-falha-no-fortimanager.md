---
nome: Falha no FortiManager
codigo: CVE-2026-147577
categoria: Falha · FortiManager
severidade: CRÍTICA
nota: "9,6"
data: 2026-12-11
noticia: hackers-atacam-falha-grave-da-fortinet
resumo: Falha no FortiManager e no FortiAnalyzer deixa um atacante executar comandos sem senha. A Fortinet confirmou ataques e a CISA juntou-a à lista de falhas exploradas.
linhas:
  - rotulo: Revelada
    texto: A 10 de Dezembro de 2026, pela Fortinet, que confirmou ao mesmo tempo que a falha já estava a ser usada em ataques.
  - rotulo: Onde está
    texto: FortiManager, FortiManager Cloud, FortiAnalyzer e FortiAnalyzer Cloud, nas versões 7.6.8 e 8.0.1 a 8.0.2.
  - rotulo: O que faz
    texto: Falha na verificação de quem entra (autenticação). Com pedidos HTTP/HTTPS preparados, um atacante executa código ou comandos sem senha.
  - rotulo: Alvos conhecidos
    texto: Empresas e instituições que gerem os seus firewalls Fortinet a partir destes painéis centrais.
  - rotulo: Ataques
    texto: Confirmados pela Fortinet, que publicou endereços de origem. A CISA juntou a falha ao seu catálogo de falhas exploradas, com prazo até 13.12.2026.
  - rotulo: Correcção
    texto: Disponível nas versões 7.6.9 e 8.0.3 ou superiores. Alternativas temporárias limitar o acesso ao painel a endereços de confiança ou desligar o acesso HTTP/HTTPS.
acao: Equipas técnicas devem actualizar já e verificar se existe o ficheiro /tmp/a_auth_keys.bak (comando diagnose system filesystem list tmp). Utilizadores comuns não precisam de agir.
fontes:
  - nome: "The Hacker News: Critical Fortinet Flaw Allowing Unauthenticated Code Execution Under Active Exploitation"
    url: https://thehackernews.com/2026/12/critical-fortinet-flaw-allowing.html
---
No mesmo aviso, a Fortinet corrigiu outra falha grave no FortiManager e no FortiAnalyzer (CVE-2026-149137, nota 9,8), que também permite executar código sem senha através de pacotes preparados, e uma falha no FortiWeb (CVE-2026-142383, nota 9,8) que deixa contornar a autenticação e agir como administrador. Para a CVE-2026-147577, a Fortinet indica como sinal de invasão a presença do ficheiro /tmp/a_auth_keys.bak. Quem encontrar este ficheiro deve tratar o aparelho como comprometido, mudar as credenciais de administração e rever a configuração dos firewalls geridos.
