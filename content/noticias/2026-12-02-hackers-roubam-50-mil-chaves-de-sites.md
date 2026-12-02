---
titulo: Hackers roubam 50 mil chaves de acesso de sites com falha antiga
resumo: "Uma falha na ferramenta React, usada para criar sites, permitiu roubar mais de 50 mil senhas e chaves de serviços na nuvem e de IA. Mais de 400 organizações foram afectadas."
data: 2026-12-02
nivel: ALTO
tema: ciberseguranca
ilustracao: cadeia
caixa: O QUE FAZER
acao: "Quem gere sites feitos com React ou Next.js deve instalar a correcção e trocar todas as senhas e chaves guardadas no servidor. O utilizador comum não precisa de fazer nada."
fontes:
  - nome: "SecurityWeek: React2Keys Campaign Steals 50,000 Credentials via React2Shell Exploitation"
    url: https://www.securityweek.com/react2keys-campaign-steals-50000-credentials-via-react2shell-exploitation/
---
Hackers roubaram mais de 50 mil senhas e chaves de acesso de servidores de sites, aproveitando uma falha antiga no React, uma ferramenta muito usada para criar páginas na Internet. A campanha, baptizada React2Keys, foi descoberta pela empresa de cibersegurança CloudSEK e noticiada esta segunda-feira pela SecurityWeek. Mais de 400 organizações tiveram sistemas na nuvem, de IA ou de desenvolvimento comprometidos.

## O que se passa

A falha usada, conhecida como React2Shell (CVE-2025-55182), foi revelada em Dezembro de 2025 e tem a nota máxima de gravidade, 10 em 10. Permite a qualquer pessoa, sem senha, mandar o servidor executar comandos. Apesar de haver correcção há quase um ano, muitos sites nunca a instalaram.

Segundo a CloudSEK, os atacantes começaram a procurar servidores vulneráveis a 9 de Novembro e fizeram o roubo em massa até dia 18. A última actividade foi vista a 19 de Novembro. Mais de 19 mil servidores com Next.js, uma plataforma construída sobre o React, perderam dados sensíveis.

## O que foi roubado

Os hackers levaram chaves de serviços de inteligência artificial, acessos à nuvem da Amazon e da Microsoft, chaves de entrada remota nos servidores, acessos a bases de dados e a serviços de pagamentos e de moedas digitais. Com estas "chaves", podem entrar nos sistemas como se fossem os donos.

Entre as organizações mais afectadas estão a japonesa SoftBank e a Universidade de Harvard. Os países com mais vítimas são o Brasil, a Índia, a Alemanha, a Rússia e a França.

## Quem deve agir

Este é um problema de quem cria e gere sites. Quem usa React ou Next.js deve instalar as versões corrigidas e, sobretudo, trocar todas as senhas e chaves que estavam no servidor, porque actualizar não apaga o que já foi roubado. A CloudSEK disponibilizou uma ferramenta para verificar se uma organização foi exposta.

## E em Angola?

Empresas, startups e programadores angolanos também usam estas ferramentas. Vale a pena confirmar se os sites da empresa estão actualizados. O utilizador comum não precisa de fazer nada.
