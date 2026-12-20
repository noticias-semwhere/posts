---
titulo: IA da OpenAI ajusta ataques informáticos enquanto os executa
resumo: A OpenAI diz que o modelo GPT-6 Cyber muda um ataque a meio, conforme o que encontra no alvo. Nos testes da empresa, conseguiu tomar um servidor em todas as tentativas.
data: 2026-12-20
nivel: INFO
tema: tecnologia
ilustracao: ia
caixa: PORQUE IMPORTA
acao: Falhas que antes eram difíceis de aproveitar podem passar a ser usadas com facilidade. Instalar as correcções a tempo torna-se ainda mais importante.
fontes:
  - nome: "OpenAI: Dynamic weird machine programming"
    url: https://openai.com/index/dynamic-weird-machine-programming/
  - nome: "SecurityWeek: In Other News: Deloitte Breach Affects 390k, Google's Gemini Titanium, Record Crypto Theft"
    url: https://www.securityweek.com/in-other-news-deloitte-breach-affects-390k-googles-gemini-titanium-record-crypto-theft/
---
A OpenAI, a empresa do ChatGPT, publicou uma investigação em que um modelo de inteligência artificial adapta um ataque informático enquanto o está a executar. Segundo a empresa, o modelo "GPT-6 Cyber" observa o que se passa na memória do sistema atacado e muda o plano a meio. O trabalho foi destacado pela SecurityWeek a 18 de Dezembro.

## O que se passa

Normalmente, um ataque a uma falha de segurança usa um programa fixo, escrito com antecedência (em inglês, um "exploit"). Se o sistema atacado se comportar de forma diferente do esperado, esse programa falha. A técnica descrita pela OpenAI faz o contrário: a IA vai ajustando o ataque com base no que vê.

Nos testes feitos pela própria OpenAI contra uma falha no NGINX (CVE-2026-123007), um programa usado em muitos servidores de sites, o modelo conseguiu executar código no servidor em todas as tentativas. O ataque fixo, preparado da forma tradicional, falhou sempre. A empresa conclui que algumas falhas consideradas difíceis de aproveitar podem agora ser usadas de forma fiável.

Estes resultados são afirmações da OpenAI e não foram confirmados por investigadores independentes.

## O que muda

Até aqui, muitas empresas adiavam a correcção de certas falhas por serem "difíceis de explorar". Se a IA tornar esses ataques fáceis e repetíveis, esse argumento perde força. Ferramentas destas podem ajudar quem defende a testar os próprios sistemas, mas, se caírem nas mãos erradas, também podem acelerar o trabalho dos criminosos.

Nas últimas semanas, outras empresas anunciaram modelos semelhantes, como o Gemini Titanium da Google, o que mostra que a IA está a mudar depressa a forma como se procuram e usam falhas.

## Porque importa

Para empresas e instituições, incluindo em Angola, a mensagem é simples: o tempo entre a revelação de uma falha e o primeiro ataque está a encurtar. Manter programas e servidores actualizados deixa de ser uma tarefa que pode esperar. Para o utilizador comum, vale o mesmo princípio em ponto pequeno: aceitar as actualizações do telemóvel e do computador assim que chegam.
