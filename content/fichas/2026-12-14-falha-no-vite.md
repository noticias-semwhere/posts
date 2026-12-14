---
nome: Falha no Vite
codigo: CVE-2026-140097
categoria: "Falha · Vite"
severidade: CRÍTICA
nota: "9,1"
data: 2026-12-14
noticia: falha-em-ferramenta-de-programacao-ja-e-atacada
resumo: Falha crítica no servidor de testes do Vite permite ler dados e correr comandos à distância. Já é usada para instalar um programa que rouba acessos a assistentes de IA.
linhas:
  - rotulo: Revelada
    texto: Em Dezembro de 2026. Segundo a SecurityWeek, já era atacada antes de ter um código CVE público.
  - rotulo: Onde está
    texto: No servidor de testes do Vite, a ferramenta usada por programadores para criar sites e aplicações, quando fica aberto à rede.
  - rotulo: O que faz
    texto: Por um erro no tratamento de caracteres, deixa um atacante ler ficheiros sensíveis e correr comandos no computador do programador.
  - rotulo: Alvos conhecidos
    texto: Programadores e empresas com servidores de testes expostos; o programa espião procura acessos ao Claude Code, Codex, Gemini CLI, AWS, Docker e Kubernetes.
  - rotulo: Ataques
    texto: Sim. A Lupovis viu três versões do programa espião em sete horas a 12.12, em 48 endereços de 20 países; a VulnCheck relatou outra campanha.
  - rotulo: Correcção
    texto: Já existe. A CISA, agência de cibersegurança dos EUA, incluiu a falha na lista das atacadas e mandou corrigi-la até 14.12.
acao: Quem usa o Vite deve actualizar, fechar o servidor de testes à Internet e trocar chaves e senhas. O utilizador comum não precisa de agir.
fontes:
  - nome: "The Hacker News: Attackers Exploit Critical Vite Bug to Plant Backdoor Targeting Claude Code and Codex"
    url: https://thehackernews.com/2026/12/attackers-exploit-critical-vite-bug-to.html
  - nome: "SecurityWeek: Critical Vite Vulnerability Exploited Before CVE Publication"
    url: https://www.securityweek.com/critical-vite-vulnerability-exploited-before-cve-publication/
---
O ataque só funciona quando o servidor de testes do Vite é ligado com a opção que o abre à rede (--host ou server.host). Depois de entrar, o programa espião escuta num endereço escondido (/_sw_rpc), executa código enviado pelo atacante, tenta ganhar privilégios de administrador através do sudo sem senha ou do Docker e planta uma chave SSH para voltar a entrar. Os dados roubados regressam na resposta aos próprios pedidos do atacante, sem servidor de controlo separado, o que dificulta a detecção.
