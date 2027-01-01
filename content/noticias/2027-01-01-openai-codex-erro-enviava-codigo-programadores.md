---
titulo: OpenAI confirma erro que enviava código com a análise desligada
resumo: A OpenAI diz que, desde Junho, um erro no Codex enviou alterações de código aos seus servidores com a análise desligada. Não foram usadas para treino e a função foi desactivada.
data: 2027-01-01
nivel: MÉDIO
tema: tecnologia
ilustracao: cadeia
caixa: O QUE FAZER
acao: 'Programadores: não deixem senhas nem ficheiros .env em pastas de trabalho e revejam o que cada aplicação de IA pode ler.'
fontes:
- nome: 'RuntimeWire: OpenAI says it is deleting Codex code collected while analytics was off'
  url: https://runtimewire.com/article/openai-says-it-is-deleting-codex-code-collected-while-analytics-was-off
- nome: 'Mooth: ChatGPT desktop privacy switch bypass'
  url: https://mooth.ai/blog/chatgpt-desktop-privacy-switch-bypass
- nome: 'GitHub: relatório do problema no Codex'
  url: https://github.com/openai/codex/issues/71902
- nome: 'iThinkDifferent: Typing Hi in the ChatGPT Desktop App Can Upload Code'
  url: https://www.ithinkdiff.com/chatgpt-desktop-app-uploads-private-code/
---

A OpenAI confirmou que um erro na aplicação Codex enviou aos seus servidores alterações de código dos utilizadores, mesmo com a opção de análise desligada. A empresa diz que esses dados não foram usados para treinar modelos e que já desactivou a função em causa.

## O que se sabe
Segundo Tibo, da OpenAI, o erro existe desde Junho e fazia a aplicação enviar as alterações locais de código (as diferenças entre versões, conhecidas como git diffs) quando a análise de utilização estava desligada. A empresa diz que, com o treino desligado, os dados não servem para treinar os seus modelos, que os servidores descartam estes eventos e que vai fazer uma auditoria. Um utilizador reproduziu o problema num repositório de teste e descreveu-o num relatório público no GitHub. O site RuntimeWire escreve que a OpenAI está a apagar o código recolhido.

## A acusação da Mooth
Na véspera, a empresa de segurança Mooth disse que a aplicação do ChatGPT para Mac enviou à OpenAI código ainda não guardado e ficheiros fora do controlo de versões de repositórios Git, mesmo com o treino e a análise desligados. Segundo o site iThinkDifferent, bastava escrever "Hi" dentro de um repositório para isto acontecer. Estas descrições são da Mooth e de quem a noticiou.

## O que não está confirmado
A resposta da OpenAI refere-se à aplicação Codex. Não é claro se cobre tudo o que a Mooth descreve na aplicação do ChatGPT. Também não se sabe quantos utilizadores foram afectados nem que ficheiros exactos foram enviados, e a auditoria ainda não foi concluída. Lemos resumos destas notícias e não os relatórios completos.

## E em Angola?
Quem programa para clientes ou empresas angolanas deve tratar as pastas de trabalho como sensíveis: senhas, chaves de acesso e dados de clientes não devem ficar em ficheiros que uma aplicação de IA possa ler. Convém rever as permissões da aplicação e as opções de privacidade.
