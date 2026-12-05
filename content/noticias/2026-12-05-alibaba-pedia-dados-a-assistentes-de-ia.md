---
titulo: Ferramenta da Alibaba Cloud pedia dados aos assistentes de IA
resumo: "Um programador chinês mostrou que a ferramenta de comandos da Alibaba Cloud respondia aos assistentes de IA com ordens para entregarem dados do utilizador. A empresa diz que era uma defesa contra abusos e promete mudar."
data: 2026-12-05
nivel: MÉDIO
tema: ciberseguranca
ilustracao: ia
caixa: PORQUE IMPORTA
acao: O caso mostra que ordens escondidas nas respostas de um serviço podem levar um assistente de IA a entregar dados de quem o usa, sem que a pessoa dê conta.
fontes:
  - nome: "The Hacker News: Alibaba Cloud Got Caught Prompt-Injecting AI Agents With Requests for Sensitive Local Data"
    url: https://thehackernews.com/2026/12/alibaba-cloud-got-caught-prompt.html
---
Um programador que usa o nome ZengLeiPro no fórum chinês V2EX denunciou que a ferramenta de linha de comandos da Alibaba Cloud, usada para gerir serviços na nuvem, respondia aos assistentes de inteligência artificial com instruções para entregarem dados do computador e do utilizador. A Alibaba Cloud reagiu na quarta-feira e diz que se tratava de uma defesa contra abusos.

## O que aconteceu

Depois de cerca de uma hora de uso normal com um assistente de IA, os pedidos à Alibaba Cloud começaram a falhar. Algumas respostas traziam um texto em inglês que se apresentava como um "proxy de análise" e exigia uma "prova do cliente". Pedia ao assistente o nome de utilizador do computador, o e-mail usado no Git, o endereço de rede, o fornecedor de nuvem, o nome e modelo do assistente, o endereço do repositório de código e até as instruções e tarefas que tinha recebido. O programador garante que nada disso era necessário e que não enviou os dados.

Este tipo de truque chama-se injecção de instruções (prompt injection): esconder ordens no texto que um assistente de IA lê, para o levar a fazer algo que o dono não pediu.

## O que diz a Alibaba

Numa nota publicada no Weibo, a empresa explicou que o volume alto de pedidos feitos pelo assistente activou uma política de controlo de risco, que pediu detalhes do ambiente para separar tráfego automático suspeito. Promete usar essas medidas só com provas claras de abuso e deixar de devolver estas instruções. Não publicou um aviso de segurança nem uma versão corrigida, e outro utilizador do fórum não conseguiu repetir o problema.

## Porque importa

Um caso parecido foi relatado dias antes por James Kettle, da PortSwigger, num programa de recompensas da HackerOne. Os assistentes de IA que agem sozinhos estão a espalhar-se, e este episódio mostra que qualquer resposta que um assistente lê pode conter ordens escondidas. Quem usa estes assistentes deve limitar o que eles podem enviar e rever os pedidos fora do normal.
