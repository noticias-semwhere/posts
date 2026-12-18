---
titulo: Falsa entrevista de emprego abriu a porta ao ataque à 1Password
resumo: O ataque ao gestor de senhas 1Password começou com uma falsa oferta de emprego enviada a um programador pelo LinkedIn. Os hackers levaram nomes e e-mails de clientes dos EUA, mas não os cofres de senhas.
data: 2026-12-18
nivel: ALTO
tema: ciberseguranca
ilustracao: fuga-dados
caixa: O QUE FAZER
acao: Os cofres de senhas não foram levados e não é preciso mudar nada na conta. Ignore convites ou e-mails de recuperação que não pediu e entre sempre pela app ou pelo site oficial.
fontes:
  - nome: "The Hacker News: 1Password Hack Began With a Fake Job Interview and Led to Customer Account Data Theft"
    url: https://thehackernews.com/2026/12/1password-hack-began-with-fake-job.html
---
O ataque à 1Password, um dos gestores de senhas mais usados no mundo, começou com uma falsa proposta de emprego. Segundo os relatórios técnicos publicados pela empresa, um programador recebeu a oferta pelo LinkedIn a 14 de Novembro e, como parte de um suposto teste, correu no computador pessoal um exercício de programação que trazia código malicioso. A CrowdStrike, empresa de segurança contratada para validar a investigação, não encontrou até agora nada que contrarie estas conclusões.

## Como os hackers entraram

A partir do computador do programador, o atacante chegou a uma máquina da empresa e roubou uma chave de acesso aos repositórios internos de código no GitHub. A 19 de Novembro, conseguiu publicar uma versão alterada de um serviço interno. Essa versão ficou activa durante 24 minutos, tempo suficiente para descarregar duas tabelas da base de dados de clientes. A equipa da 1Password reverteu o serviço às 14:11 (hora UTC) desse dia. O último rasto do atacante é de 26 de Novembro.

## O que foi levado

Foram afectadas apenas contas alojadas na região dos EUA. Os dados copiados incluem nomes, e-mails, idioma, identificadores de conta e outros dados técnicos da conta. A empresa garante que os cofres cifrados, onde ficam as senhas, não foram levados, e que não há sinais de acesso às chaves que os protegem. Também não houve alteração das aplicações nem das actualizações. A 1Password não revelou quantos clientes foram afectados; a notificação terminou a 1 de Dezembro.

## Porque importa

O caso mostra que as falsas entrevistas de emprego já não são só uma burla contra quem procura trabalho: são uma porta de entrada para atacar empresas inteiras. Basta que um funcionário corra um "teste" num computador que também usa para trabalhar. Quem procura emprego em tecnologia, também em Angola, deve desconfiar de recrutadores que pedem para instalar programas ou correr código fora das plataformas oficiais.

## E em Angola?

Quem usa a 1Password não precisa de mudar nada na conta, segundo a empresa. Deve, no entanto, ignorar e-mails de convite ou de recuperação de conta que não pediu, porque os hackers têm agora nomes e e-mails reais para fazer mensagens falsas mais convincentes.
