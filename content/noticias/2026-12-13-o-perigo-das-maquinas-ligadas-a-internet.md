---
titulo: O perigo das máquinas industriais ligadas à Internet
resumo: Hackers mudaram alarmes e definições de mais de 2000 controladores de máquinas expostos na Internet. Mais de 100 empresas de água dos EUA foram afectadas, segundo a Dragos.
data: 2026-12-13
nivel: INFO
tema: ciberseguranca
ilustracao: escudo
caixa: O QUE FAZER
acao: Empresas com bombas, válvulas ou máquinas comandadas à distância devem tirá-las da Internet e limitar quem pode alterar as suas definições. Actualizar não chega, porque o ataque não usou nenhuma falha.
fontes:
  - nome: "SecurityWeek: 10th Known ICS Malware 'Turntag' Hit Hundreds of PLCs"
    url: https://www.securityweek.com/10th-known-ics-malware-turntag-hit-hundreds-of-plcs/
---
Estações de água, fábricas e instalações de petróleo usam pequenos computadores chamados controladores (PLC) para ligar bombas, abrir válvulas e disparar alarmes. Quando estes aparelhos ficam acessíveis pela Internet sem protecção, qualquer pessoa que os encontre pode mudar o que fazem. Foi o que aconteceu num caso agora detalhado pela Dragos, uma empresa de segurança industrial.

## O que se passou

Segundo o relatório da Dragos, publicado na quarta-feira e citado pela SecurityWeek, um grupo de hackers atacou em Julho mais de 2000 controladores da Rockwell Automation ligados à Internet, em mais de duas dezenas de países. Os EUA foram o país mais atingido: mais de 100 empresas de água foram afectadas. Algumas tiveram de passar a operação manual, houve avisos para ferver a água e pelo menos uma estação ficou desligada.

Na segunda fase, os atacantes usaram um conjunto de pequenos programas a que a Dragos chamou TurnTag. Estes programas aumentavam os tempos dos alarmes, forçavam paragens, ligavam equipamentos e silenciavam avisos.

## Não houve falha nenhuma

O mais preocupante é que o ataque não aproveitou nenhuma falha de segurança. Os controladores simplesmente aceitavam ordens de quem lhes falasse pela Internet, sem pedir senha. A Dragos não atribui o ataque a nenhum país e acompanha o grupo com o nome Struvite.

## Porque importa

Em instalações sem protecções independentes, estas alterações podiam fazer transbordar tanques ou subir a pressão. A recomendação é simples: tirar estes aparelhos da Internet e limitar que equipamentos podem enviar-lhes ordens. Instalar actualizações, por si só, não resolve.

## E em Angola?

Empresas de água, energia, petróleo e indústria em Angola também usam controladores deste tipo. Muitas vezes são ligados à Internet para poderem ser vigiados à distância, sem que ninguém reveja a segurança. Os responsáveis destas instalações devem confirmar que os aparelhos não estão expostos e que só a sua equipa os pode comandar.
