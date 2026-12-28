---
nome: Falha no Vim
codigo: CVE-2026-160591
categoria: Execução código
severidade: ALTA
nota: 8,5
data: '2026-12-28'
noticia: falha-no-vim-corre-comandos-ao-abrir-texto
resumo: 'Falha no editor Vim: um ficheiro de texto preparado executa comandos ao ser aberto no terminal. Corrigida na versão 9.2.1608.'
linhas:
- rotulo: Revelada
  texto: 27 de Dezembro de 2026, pelo projecto Vim, com correcção na versão 9.2.1608
- rotulo: Onde está
  texto: Vim em terminal, em Unix e sistemas parecidos, em todas as versões anteriores à 9.2.1608
- rotulo: O que faz
  texto: Abrir um ficheiro de texto preparado executa comandos com os privilégios de quem o abre
- rotulo: Alvos
  texto: Nenhum alvo conhecido; o ataque exige que a vítima abra o ficheiro num terminal que responda à consulta do Vim
- rotulo: Ataques
  texto: Nenhum ataque público conhecido na altura da publicação
- rotulo: Correcção
  texto: Vim 9.2.1608 ou superior; a 9.2.1611 inclui as seis correcções do lote
acao: Actualize o Vim para a 9.2.1611 ou mais recente e evite abrir ficheiros de origem desconhecida.
fontes:
- nome: 'The Hacker News: Vim Flaw Can Run Commands When Users Open a Text File'
  url: https://thehackernews.com/2026/12/vim-flaw-can-run-commands-when-users.html
- nome: 'Vim: aviso de segurança GHSA-f7c2-f595-5frh'
  url: https://github.com/vim/vim/security/advisories/GHSA-f7c2-f595-5frh
---

A falha CVE-2026-160591 afecta o Vim quando corre num terminal de um sistema Unix. O modo estrito das modelines, ligado por defeito, não verificava os códigos de teclas do terminal. A nota 8,5 em 10 (alta) reflecte que basta abrir um ficheiro para correr comandos. Actualize para a versão 9.2.1611 ou superior.
