---
titulo: Google Messages tinha falha de ataque sem clique
resumo: Um investigador mostrou que mensagens RCS podiam executar código no Google Messages sem o dono tocar em nada. A Google já corrigiu a entrada. Sem ataques reais conhecidos.
data: '2026-12-22'
nivel: MÉDIO
tema: ciberseguranca
ilustracao: phishing
caixa: O QUE FAZER
acao: 'Mantenha o Google Messages actualizado na Play Store: as correcções chegam pela aplicação.'
fontes:
- nome: The Hacker News
  url: https://thehackernews.com/2026/12/researcher-chains-rcs-attachment-flaw.html
- nome: Análise técnica do investigador
  url: https://towerofhanoi.it/writeups/google-messages-rcs-rce/
---

Uma falha no Google Messages podia permitir que um atacante executasse código dentro da aplicação, num telemóvel Android, através de mensagens RCS e sem que o dono tocasse em nada. O ataque foi demonstrado pelo investigador de segurança Gabriele Digregorio, e a Google já alterou a aplicação para o travar.

## O que se sabe
O RCS é o padrão de mensagens que o Google Messages usa no lugar do SMS. Por defeito, a aplicação descarrega os anexos recebidos em segundo plano, antes de o utilizador abrir a conversa. A porta de entrada era um erro na forma como o nome do ficheiro anexado era guardado: um nome começado por «../» fazia o ficheiro sair da pasta própria.

A partir daí, o atacante podia colocar ficheiros noutros locais da aplicação, incluindo cópias falsas de duas definições internas usadas para escolher os componentes que filtram o spam. Na vez seguinte em que a aplicação reiniciasse, carregava as definições falsas. Uma mensagem de um número que o telemóvel não conhece punha então o código do atacante a correr.

## O que está confirmado e o que não está
O investigador testou a cadeia num Pixel 9 Pro XL e diz que não é totalmente fiável, porque depende de condições de memória que nem sempre coincidem. A Google aceitou o relatório em Setembro e pagou um prémio. A cadeia exige ainda uma conta RCS e um envio feito directamente pelo serviço. O texto não refere ataques reais com esta técnica.

A Google corrigiu o nome do ficheiro em versões mais recentes da aplicação e passou a rejeitar dois componentes que a cadeia usava. Segundo o investigador, dois erros de fundo continuam por corrigir, mas só eram alcançados através da porta de entrada que já foi fechada. Ainda não foram atribuídos códigos CVE.

## E em Angola?
Como as correcções vêm na aplicação e não numa actualização do Android, o que conta é ter o Google Messages actualizado na Play Store. Com as actualizações automáticas ligadas, a correcção já deve estar instalada.
