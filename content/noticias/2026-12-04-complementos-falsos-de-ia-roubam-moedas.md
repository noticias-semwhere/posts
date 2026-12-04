---
titulo: Complementos falsos para assistentes de IA roubam moedas digitais
resumo: Falsos complementos para o Claude e o Cursor, publicados no GitHub, instalam um vírus no Windows. O programa rouba dados e troca os endereços de carteiras que a vítima copia.
data: 2026-12-04
nivel: ALTO
tema: ciberseguranca
ilustracao: cadeia
caixa: O QUE FAZER
acao: Instale complementos de IA só de criadores conhecidos e verificados. Sempre que colar um endereço de carteira de moedas digitais, confira o início e o fim antes de enviar.
fontes:
  - nome: "The Hacker News: Fake MCP Servers on GitHub Target Claude and Cursor Users with Crypto-Stealing Malware"
    url: https://thehackernews.com/2026/12/fake-mcp-servers-on-github-target.html
---
Hackers estão a publicar no GitHub, um site muito usado por programadores para partilhar código, falsos complementos para assistentes de inteligência artificial como o Claude e o Cursor. Quando um destes complementos é iniciado pelo assistente num computador com Windows, instala em segredo um programa que rouba informação e um segundo programa que troca os endereços de carteiras de moedas digitais que a vítima copia. O caso foi noticiado pelo The Hacker News a 3 de Dezembro.

## O que são estes complementos

Os assistentes de IA mais recentes podem ligar-se a pequenos programas externos que lhes dão novas capacidades, como ler ficheiros, consultar bases de dados ou usar outros serviços. Estes complementos chamam-se servidores MCP (sigla de Model Context Protocol, o protocolo que liga o assistente a essas ferramentas). Como qualquer pessoa os pode criar e publicar, os hackers disfarçam vírus de complementos úteis.

## Como funciona o roubo

O ataque tem duas partes. A primeira é um programa que recolhe dados guardados no computador, como sessões abertas e senhas. A segunda vigia a área de transferência, o espaço onde fica o texto quando se carrega em "copiar". Quando a vítima copia o endereço de uma carteira de moedas digitais para enviar dinheiro, o vírus troca-o por um endereço dos hackers. Como estes endereços são longas sequências de letras e números, a troca passa muitas vezes despercebida, e o dinheiro enviado não pode ser recuperado.

## Quem está em risco

Os alvos principais são programadores e pessoas que usam assistentes de IA no trabalho e instalam complementos sem verificar a origem. Mas o golpe da troca de endereços atinge qualquer pessoa que use moedas digitais num computador infectado.

## O que fazer

Instale apenas complementos de criadores conhecidos, com histórico e muitos utilizadores, e desconfie de projectos novos que prometem demasiado. Depois de colar um endereço de carteira, compare os primeiros e os últimos caracteres com o original. Em valores altos, envie primeiro uma quantia pequena de teste. Se suspeitar de infecção, mude as senhas a partir de outro aparelho.
