---
titulo: Hackers atacam filtros de e-mail da Cisco com mensagens armadilhadas
resumo: A Cisco confirmou que hackers já estão a usar uma falha nos aparelhos que filtram o e-mail das empresas. Um único e-mail preparado basta para tomarem o controlo total do aparelho.
data: 2026-12-10
nivel: CRÍTICO
tema: ciberseguranca
ilustracao: phishing
caixa: O QUE FAZER
acao: Quem gere aparelhos Cisco Secure Email Gateway deve instalar já as actualizações publicadas pela Cisco. O utilizador comum não precisa de fazer nada.
fontes:
  - nome: "The Hacker News: Hackers Exploit Cisco Secure Email Gateway Flaw That Can Grant Full Root Access"
    url: https://thehackernews.com/2026/12/hackers-exploit-cisco-secure-email.html
  - nome: "SecurityWeek: Cisco Warns of Another Exploited Secure Email Gateway Vulnerability"
    url: https://www.securityweek.com/cisco-warns-of-another-exploited-secure-email-gateway-vulnerability/
---
A Cisco avisou esta quinta-feira que hackers já estão a atacar uma falha no Secure Email Gateway, o aparelho que muitas empresas usam para filtrar o correio electrónico antes de ele chegar às caixas dos funcionários. Segundo a empresa, um atacante pode tomar o controlo total do aparelho sem precisar de qualquer senha. A falha tem o código CVE-2026-131530.

## O que se passa

O problema está no filtro que separa o lixo electrónico (spam) das mensagens normais, dentro do sistema AsyncOS. Esse filtro não verifica bem os cabeçalhos dos e-mails, a parte invisível que diz quem enviou a mensagem e por onde ela passou. Um hacker pode esconder instruções nesses cabeçalhos. Quando o aparelho lê o e-mail, executa essas instruções com os poderes máximos do sistema.

É como um porteiro que, ao ler o envelope de uma carta, obedece sem pensar a uma ordem escrita no remetente. Basta enviar uma mensagem preparada para a empresa e o filtro faz o resto.

A Cisco deu à falha uma nota de 6,5 em 10 na escala de gravidade, mas a própria classificação do aviso considera-a crítica, porque já está a ser usada em ataques reais. Segundo a SecurityWeek, é mais uma falha atacada neste tipo de aparelho em poucos meses.

## Quem está em risco

O risco é para empresas e instituições que usam estes aparelhos da Cisco para proteger o e-mail, incluindo bancos, operadoras e organismos públicos. Quem controla o filtro de e-mail pode ler mensagens internas, desviar correspondência ou usar o aparelho como porta de entrada para o resto da rede.

## E em Angola?

Empresas e instituições angolanas que usem estes aparelhos estão igualmente expostas. As equipas de informática devem confirmar se têm o Secure Email Gateway e instalar as correcções. Para quem apenas usa o e-mail no dia-a-dia, não há nada a fazer. Ainda assim, convém desconfiar de mensagens internas estranhas, como pedidos urgentes de pagamento ou de senhas, que podem surgir depois de uma intrusão deste tipo.
