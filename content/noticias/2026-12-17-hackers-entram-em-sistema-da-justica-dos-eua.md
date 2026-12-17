---
titulo: Hackers entram em sistema do Departamento de Justiça dos EUA
resumo: O Departamento de Justiça dos EUA confirmou um ataque a um sistema antigo, que já estava a ser desligado. Segundo a Gambit Security, os hackers usaram a falha NemesIIS, corrigida pela Microsoft a 8 de Dezembro.
data: 2026-12-17
nivel: ALTO
tema: ciberseguranca
ilustracao: cloud
caixa: PORQUE IMPORTA
acao: Mostra que os servidores que ainda não receberam a correcção de Dezembro da Microsoft continuam a ser invadidos, mesmo dentro de governos com grandes equipas de segurança.
fontes:
  - nome: "SecurityWeek: US Justice Department Reportedly Hacked via NemesIIS Vulnerability"
    url: https://www.securityweek.com/us-justice-department-reportedly-hacked-via-nemesiis-vulnerability/
---
O Departamento de Justiça dos Estados Unidos confirmou na quarta-feira, 16 de Dezembro, que foi alvo de um ataque informático. Segundo o departamento, o ataque atingiu "um sistema antigo que estava a ser desactivado" e que já foi desligado. O caso foi revelado pela revista Forbes, com base numa investigação da empresa israelita de segurança Gambit Security, e depois confirmado por fontes ouvidas pela Reuters e pela CNBC.

## O que se passa

O sistema atacado era uma plataforma de comunicação em situações de crise, alojada na nuvem da Amazon para governos (AWS GovCloud), usada para contactar e localizar funcionários durante emergências. Segundo a Gambit, os hackers entraram através da falha NemesIIS (CVE-2026-142748), uma falha grave nos servidores web da Microsoft que permite executar comandos sem senha. A Microsoft corrigiu-a a 8 de Dezembro, mas os ataques começaram poucas horas depois.

A Gambit diz que os atacantes sondaram mais de 3200 pontos de acesso do departamento, copiaram cópias de segurança de oito bases de dados e usaram as permissões do servidor invadido na nuvem. Também obtiveram 34 relatórios semanais sobre falhas na nuvem e usaram inteligência artificial para procurar outros alvos.

## O que ainda não se sabe

O Departamento de Justiça não explicou como os hackers entraram nem confirmou se houve roubo de dados. Diz que não houve falhas importantes nos seus serviços e que a investigação continua. Segundo a Gambit, os dados incluem números de telefone e mensagens de texto. Uma fonte da Forbes fala em dados de agentes federais. Não se sabe quem está por trás do ataque.

## Porque importa

A falha NemesIIS já foi usada para invadir milhares de servidores em todo o mundo, incluindo a empresa de antivírus Trend Micro. O caso mostra como uma falha conhecida e já corrigida continua perigosa enquanto houver servidores sem a actualização. Para as empresas e instituições angolanas que usam servidores Windows com IIS, a lição é simples: instalar a correcção de Dezembro, verificar se houve intrusões e trocar as chaves e senhas guardadas nesses servidores.
