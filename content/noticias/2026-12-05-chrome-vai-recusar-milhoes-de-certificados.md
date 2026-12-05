---
titulo: Chrome vai deixar de confiar em milhões de certificados de sites
resumo: "A partir de 15 de Março de 2027, o Chrome mostra um aviso em página inteira nos sites cujo certificado depende de uma chave antiga (P-256). Quem gere sites tem cerca de 100 dias para o trocar."
data: 2026-12-05
nivel: INFO
tema: ciberseguranca
ilustracao: escudo
caixa: O QUE FAZER
acao: Quem gere sites deve pedir um certificado novo, sem chaves P-256 na cadeia, antes de 15 de Março de 2027. Quem só navega na Internet não precisa de fazer nada.
fontes:
  - nome: "The Hacker News: Google Chrome to Distrust P-256 CA Keys in March 2027 Amid Growing Cryptography Concerns"
    url: https://thehackernews.com/2026/12/google-chrome-to-distrust-p-256-ca-keys.html
---
A Google anunciou que, a partir de 15 de Março de 2027, o navegador Chrome vai deixar de confiar nos certificados de sites que dependam de um tipo de chave de segurança chamado P-256, quando essa chave pertence à entidade que emitiu o certificado. Nesses sites, quem os visitar verá um aviso em página inteira em vez da página.

## O que é um certificado

O certificado é o que faz aparecer o cadeado ao lado do endereço de um site. Funciona como um bilhete de identidade: garante que o site é mesmo quem diz ser e que a ligação está cifrada. Esse bilhete é passado por entidades certificadoras, que o assinam com uma chave própria. É essa chave que agora está em causa.

## Porque a Google decidiu agir

A Google diz que está a acelerar a passagem para cifras resistentes aos computadores quânticos, porque a urgência aumentou. A decisão surge depois de a agência de segurança dos EUA (NSA) ter alertado para descobertas feitas por empresas de inteligência artificial sobre as cifras actuais. Segundo a Reuters, citando o Financial Times, essas descobertas vieram da OpenAI e da Anthropic. A própria Google sublinha que ainda não existe um ataque prático contra o P-256: trata-se de uma medida de prevenção.

## Quantos sites podem ser afectados

Uma análise da ctlogs.dev mostra que, em Novembro, 173,2 milhões dos 629,3 milhões de certificados novos (27,5%) foram assinados por 64 entidades com chaves P-256. Entre as maiores estão a Google Trust Services, a ZeroSSL, a SSL.com e a Sectigo. Numa pequena amostra, sites como os da Coinbase, do Signal, da Visa e da Intel passavam por uma destas chaves.

## O que muda para quem lê isto

Para o utilizador comum, nada muda por agora. Quem gere sites, incluindo empresas e instituições angolanas, deve confirmar junto do fornecedor do certificado se a cadeia usa chaves P-256 e pedir um certificado de substituição antes de Março. Caso contrário, os clientes vão encontrar um aviso assustador em vez da página, o que pode afastá-los.
