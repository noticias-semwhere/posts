---
nome: React2Shell
codigo: CVE-2025-55182
categoria: Falha · React
severidade: CRÍTICA
nota: "10,0"
data: 2026-12-02
noticia: hackers-roubam-50-mil-chaves-de-sites
resumo: "Falha no React, ferramenta muito usada para criar sites, que deixa qualquer pessoa mandar o servidor executar comandos sem senha. Tem correcção desde Dezembro de 2025, mas continua a ser atacada."
linhas:
  - rotulo: Revelada
    texto: "3 de Dezembro de 2025, pela equipa que mantém o React."
  - rotulo: Onde está
    texto: "Na parte do React que corre no servidor (React Server Components), versões 19.0 a 19.2.0, e em sites feitos com o Next.js, uma plataforma construída sobre o React."
  - rotulo: O que faz
    texto: "Permite a um atacante, sem senha nem conta, mandar o servidor do site executar comandos e ler o que lá está guardado."
  - rotulo: Alvos conhecidos
    texto: "Sites feitos com React e Next.js em todo o mundo. Na campanha React2Keys, mais de 19 mil servidores e mais de 400 organizações, como a SoftBank e a Universidade de Harvard."
  - rotulo: Ataques
    texto: "Atacada desde Dezembro de 2025. Entre 9 e 19 de Novembro de 2026, a campanha React2Keys roubou mais de 50 mil senhas e chaves, segundo a CloudSEK."
  - rotulo: Correcção
    texto: "Existe desde 3 de Dezembro de 2025, nas versões 19.0.1, 19.1.2 e 19.2.1 do React e nas versões corrigidas do Next.js."
acao: "Quem gere sites com React ou Next.js deve actualizar e trocar todas as senhas e chaves do servidor. O utilizador comum nada tem a fazer."
fontes:
  - nome: "SecurityWeek: React2Keys Campaign Steals 50,000 Credentials via React2Shell Exploitation"
    url: https://www.securityweek.com/react2keys-campaign-steals-50000-credentials-via-react2shell-exploitation/
---
A falha só afecta sites que usam a parte do React que corre no servidor; páginas que usam o React apenas no navegador não estão expostas. Na campanha React2Keys, os atacantes procuravam servidores vulneráveis e copiavam as chamadas "variáveis de ambiente", onde muitos programadores guardam senhas de bases de dados, chaves da nuvem da Amazon e da Microsoft e chaves de serviços de IA. Por isso, instalar a correcção não chega: quem esteve exposto deve trocar todas as chaves. A CloudSEK disponibilizou uma ferramenta para as organizações verificarem se foram afectadas.
