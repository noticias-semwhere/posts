---
titulo: Falha na Ledger põe em risco bitcoins guardados em contas Taproot
resumo: A Ledger admitiu uma falha em oito apps das suas carteiras físicas que pode revelar as chaves secretas. A empresa pede que os utilizadores actualizem e mudem os fundos para contas novas.
data: 2026-12-12
nivel: CRÍTICO
tema: ciberseguranca
ilustracao: cripto
caixa: O QUE FAZER
acao: Actualize pelo Ledger Wallet e só depois passe os fundos para uma conta nova. A Ledger nunca pede as 24 palavras de recuperação, e quem oferece ajuda para recuperar fundos é quase sempre burlão.
fontes:
  - nome: "The Hacker News: Ledger Urges Affected Users to Move Funds as Signing Flaw Risks Private Keys in 8 Crypto Apps"
    url: https://thehackernews.com/2026/12/ledger-urges-affected-users-to-move.html
---
A Ledger, empresa francesa que fabrica carteiras físicas para guardar moedas digitais, admitiu na sexta-feira, 11 de Dezembro, uma falha em oito aplicações dos seus aparelhos. A falha pode permitir que alguém descubra a chave secreta de uma conta depois de esta assinar transacções suficientes. A empresa confirmou o problema cerca de 11 horas depois de um aviso público do investigador Robert Clarke, co-fundador da Satflow.

## O que se passa

Cada vez que uma carteira assina uma transferência, usa um número aleatório de uso único. Na Ledger, esses números não eram suficientemente aleatórios, por causa de uma peça do programa que a empresa usa para criar as apps. Com transacções suficientes, um atacante pode deduzir a chave secreta e esvaziar a conta. A Ledger garante que o chip de segurança do aparelho não é a causa e que as 24 palavras de recuperação não ficaram expostas.

A falha atinge a app Bitcoin, mas só em contas Taproot (endereços que começam por "bc1p") que enviaram fundos com versões anteriores à 2.6.0. Atinge também as apps Kaspa, Qtum, Acre, Babylon Vault, Core, Hashi e Solar.

## Já houve roubos?

A Ledger fala em cerca de 1 bitcoin em transacções "compatíveis com possível exploração". A empresa de análise Galaxy Research contou 25 levantamentos que encaixam no padrão, no valor de 5,67 bitcoins, e a Bitquery viu centenas de endereços Taproot esvaziados depois do aviso. Nenhum dono confirmou um roubo à empresa até agora, e parte desses movimentos pode ser de pessoas que apenas mudaram os fundos por precaução.

## O que fazer

A Ledger pede que se actualize primeiro o aparelho e as apps pelo Ledger Wallet, e só depois se mudem os fundos das contas Taproot para uma nova frase de recuperação, criada num aparelho já actualizado. Quem tem o modelo Nano S deve mudar os fundos para uma conta "bc1q". Nas outras sete apps, a recomendação é passar os fundos de endereços muito usados para uma conta nova. Confirme sempre o endereço no ecrã do próprio aparelho.

## E em Angola?

Quem guarda moedas digitais numa Ledger deve seguir apenas as instruções do site e da app oficiais. Notícias destas trazem sempre burlões que se fazem passar por apoio técnico ou por "recuperadores de fundos" e pedem as 24 palavras. A Ledger nunca as pede.
