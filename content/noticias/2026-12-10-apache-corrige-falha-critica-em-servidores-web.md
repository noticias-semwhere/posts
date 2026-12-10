---
titulo: Apache corrige falha crítica que ameaça servidores de sites
resumo: A Apache Software Foundation corrigiu uma falha grave na ligação HTTP/2 do seu servidor web. Em certos servidores, permitia que hackers corressem programas à distância.
data: 2026-12-10
nivel: ALTO
tema: ciberseguranca
ilustracao: cloud
caixa: O QUE FAZER
acao: Quem gere sites com o servidor Apache deve actualizar para a versão 2.4.72. Os visitantes dos sites não precisam de fazer nada.
fontes:
  - nome: "The Hacker News: Apache Patches Critical HTTP/2 Flaw That Could Allow RCE on Servers Using Reverse DNS Lookups"
    url: https://thehackernews.com/2026/12/apache-patches-critical-http2-flaw-that.html
---
A Apache Software Foundation, a organização que mantém o servidor web Apache, publicou uma nova versão que corrige 14 falhas de segurança. A mais grave (CVE-2026-137827) é considerada crítica e pode permitir que um atacante corra programas à distância no servidor. É a segunda falha crítica na parte do programa que trata o HTTP/2 em quatro semanas.

## O que se passa

O Apache é um dos programas mais usados no mundo para pôr sites no ar. O HTTP/2 é uma forma mais rápida de o navegador e o servidor trocarem informação. A falha está no módulo que trata essas ligações (mod_http2): um pedido preparado pode baralhar a memória do servidor, fazer cair uma parte do programa e, em alguns casos, abrir caminho para correr código à escolha do atacante.

Há uma condição importante. O problema só afecta servidores que têm o HTTP/2 ligado e que, além disso, estão configurados para procurar o nome de cada visitante a partir do seu endereço na Internet, uma opção chamada pesquisa inversa de DNS. Muitos servidores não usam esta opção, o que reduz o número de sites expostos.

## Quem está em risco

Estão afectadas as versões do Apache entre a 2.4.17 e a 2.4.71. A correcção chegou na versão 2.4.72. Até ao momento, não há notícia de ataques a esta falha.

## E em Angola?

Muitos sites angolanos, de empresas, escolas e instituições públicas, correm em servidores Apache, muitas vezes em alojamentos partilhados. Quem gere estes sites deve confirmar a versão instalada, actualizar e, se não precisar dela, desligar a pesquisa inversa de DNS. Quem usa alojamento contratado deve perguntar ao fornecedor se a actualização já foi feita. Para quem apenas visita os sites, não há nada a fazer. Manter os programas do servidor sempre actualizados continua a ser a melhor defesa contra este tipo de falhas.
