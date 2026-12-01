---
nome: Falha no WP Rocket
codigo: CVE-2026-125812
categoria: Falha · WP Rocket
severidade: CRÍTICA
nota: "9,8"
data: 2026-12-01
noticia: hackers-atacam-falha-grave-do-wp-rocket
resumo: Falha no WP Rocket, usado em mais de 5,5 milhões de sites WordPress, deixa correr código no site sem senha. Já é atacada desde 25 de Novembro.
linhas:
  - rotulo: Revelada
    texto: Em Novembro de 2026, num relatório de Dave Jong, investigador da Patchstack, uma empresa de segurança de sites WordPress.
  - rotulo: Onde está
    texto: No WP Rocket, complemento que acelera sites WordPress, em todas as versões anteriores à 3.24.2.
  - rotulo: O que faz
    texto: Deixa um atacante sem senha levar o site a descarregar um ficheiro e guardá-lo como código PHP, que depois corre no servidor.
  - rotulo: Alvos conhecidos
    texto: Sites com o LazyLoad de imagens de fundo CSS ou a opção de alojar tipos de letra localmente activos; ambas vêm desligadas de origem.
  - rotulo: Ataques
    texto: Primeira tentativa a 25 de Novembro, segundo a Patchstack; dezenas de milhares de tentativas bloqueadas a 26 de Novembro. A Wordfence bloqueou 135 ataques num só dia.
  - rotulo: Correcção
    texto: Versão 3.24.2, lançada a 19 de Novembro de 2026. A actualização não remove ficheiros já plantados.
acao: Quem gere sites com o WP Rocket deve actualizar e procurar ficheiros wp-media-*.php nas pastas wp-content. O utilizador comum não precisa de agir.
fontes:
  - nome: "The Hacker News: Hackers Target Critical WP Rocket Flaw Allowing Unauthenticated Remote Code Execution"
    url: https://thehackernews.com/2026/12/hackers-target-critical-wp-rocket-flaw.html
---
A falha está num ponto público do site que recebe dados enviados por um script que corre nos navegadores dos visitantes ("rocket_beacon"). Como o plugin não valida bem os endereços que lhe chegam, o atacante pode fazer o site ir buscar conteúdo a um servidor controlado por ele e gravá-lo como ficheiro PHP. Sinais de ataque: pedidos "rocket_beacon" vindos de quem nunca abriu a página indicada, ligações do servidor para domínios "nip.io" ou túneis "trycloudflare.com", e ficheiros "wp-media-*.php" inesperados em wp-content, wp-content/uploads ou wp-content/wp-rocket-config.
