---
titulo: Google corrige 229 falhas de segurança no Chrome
resumo: A nova versão do Chrome para computador fecha 229 falhas, 21 delas críticas. A Google diz que ainda não há ataques conhecidos, mas pede que todos actualizem.
data: 2026-12-03
nivel: ALTO
tema: ciberseguranca
ilustracao: escudo
caixa: O QUE FAZER
acao: Abra o Chrome, vá a Ajuda > Acerca do Google Chrome, deixe a actualização terminar e reinicie o navegador. Faça o mesmo em todos os computadores que usa.
fontes:
  - nome: "SecurityWeek: Chrome 158 Update Patches 229 Vulnerabilities"
    url: https://www.securityweek.com/chrome-158-update-patches-229-vulnerabilities/
---
A Google lançou uma nova versão do Chrome para computador que corrige 229 falhas de segurança, segundo a SecurityWeek. Destas, 21 são consideradas críticas e 182 de gravidade alta. A empresa diz que não tem conhecimento de ataques que estejam a aproveitar estas falhas, mas recomenda actualizar o mais depressa possível.

## O que foi corrigido

A maior parte dos problemas, 101 no total, é de um tipo que os especialistas chamam "uso de memória depois de libertada" (use-after-free): o programa continua a usar uma parte da memória que já devia ter largado, e um site malicioso pode aproveitar isso para fazer o navegador correr código que não devia. Catorze destas falhas são críticas. Há ainda erros de leitura e escrita fora dos limites da memória, confusões de tipos de dados e outros problemas mais técnicos.

As falhas estão espalhadas por várias peças do navegador, como o V8, que executa o JavaScript dos sites, e o ANGLE e o Skia, que desenham gráficos e imagens no ecrã.

## Quem encontrou as falhas

A própria Google descobriu 107 das falhas. Investigadores da Anthropic e da OpenAI, duas empresas de inteligência artificial, comunicaram quase 80, e outros investigadores independentes as restantes 42. A Google pagou 44 mil dólares em recompensas por oito relatórios, com três prémios de 10 mil dólares cada.

O número elevado de falhas mostra uma tendência das últimas semanas: as ferramentas de IA estão a ajudar a encontrar muitos mais erros de segurança, o que obriga os fabricantes a lançar correcções maiores e mais frequentes.

## Que versões resolvem o problema

As versões corrigidas são a 158.0.8127.107 e 158.0.8127.108 para Windows e macOS, e a 158.0.8127.107 para Linux. O Chrome costuma actualizar-se sozinho, mas a correcção só fica activa depois de fechar e voltar a abrir o navegador. Quem mantém o Chrome aberto durante dias pode continuar a usar a versão antiga sem saber.

## E em Angola?

O Chrome é o navegador mais usado nos computadores em Angola, em casa, nas escolas e nas empresas. Quem gere computadores de uma empresa ou de uma escola deve confirmar que todos ficaram com a nova versão. Para o utilizador comum, basta ir a Ajuda > Acerca do Google Chrome e carregar em Reiniciar quando o botão aparecer.
