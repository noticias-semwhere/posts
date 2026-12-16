---
titulo: Hackers invadem a Trend Micro através da falha NemesIIS
resumo: "A Trend Micro, empresa japonesa de antivírus, confirmou o roubo de senhas e contactos do portal dos seus revendedores. Os hackers entraram por uma falha da Microsoft revelada a 8 de Dezembro."
data: 2026-12-16
nivel: ALTO
tema: ciberseguranca
ilustracao: conta
caixa: O QUE FAZER
acao: Os produtos e serviços da Trend Micro não foram afectados. Quem gere servidores Windows com IIS deve instalar a correcção de Dezembro da Microsoft e procurar sinais de intrusão.
fontes:
  - nome: "SecurityWeek: Trend Micro Hacked via NemesIIS Vulnerability"
    url: https://www.securityweek.com/trend-micro-hacked-via-nemesiis-vulnerability/
  - nome: "Acronis TRU: NemesIIS, 48 hours in"
    url: https://www.acronis.com/en/tru/posts/nemesiis-48-hours-in-who-is-exploiting-cve-2026-142748-and-what-they-want/
---
A Trend Micro, uma das maiores empresas de antivírus do mundo, confirmou na terça-feira, 15 de Dezembro, que foi vítima de um ataque informático. Segundo o aviso publicado no site japonês da empresa e noticiado pela SecurityWeek, os hackers aproveitaram a falha conhecida como NemesIIS para roubar nomes de utilizador e senhas do portal usado pelas empresas que revendem os seus produtos, além de nomes, e-mails e nomes de empresas.

## O que se passou

A NemesIIS é uma falha grave no ASP.NET, a tecnologia da Microsoft usada para fazer funcionar muitos sites em servidores Windows com IIS (CVE-2026-142748). Foi revelada a 8 de Dezembro e, poucas horas depois da correcção, já havia ataques. Permite a um atacante executar programas no servidor sem precisar de senha.

A Trend Micro diz que identificou mais de 50 mil equipamentos informáticos no grupo que podiam estar vulneráveis. Conseguiu travar as tentativas de ataque, mas os hackers ainda roubaram informação de um servidor. O vice-presidente executivo Akihiko Omikawa admitiu, numa conferência citada pela ITmedia, que a empresa encontrou outras intrusões nos seus sistemas.

## Quem está em risco

A empresa garante que os produtos, os serviços e os contratos dos clientes não foram afectados e que não detectou o uso indevido dos dados roubados. Já mudou todas as senhas expostas, está a avisar cada pessoa afectada e informou as autoridades. Não revelou quantas pessoas foram atingidas, se há parceiros fora do Japão afectados nem como guardava as senhas.

Para o utilizador comum que tem um antivírus da Trend Micro no computador, não há, para já, nada a fazer. O risco maior está nos e-mails falsos: com nomes e contactos roubados, os criminosos podem enviar mensagens a fingir ser a empresa.

## Porque importa

O caso mostra a dimensão da campanha. Segundo a empresa de segurança Huntress, pelo menos 3722 servidores em cerca de 3354 organizações foram atingidos pela NemesIIS, com programas que dão acesso remoto, que mineram moedas digitais e que bloqueiam sistemas para pedir resgate. Se até uma empresa de segurança foi apanhada, qualquer organização que tenha servidores Windows com IIS deve confirmar que instalou a correcção e verificar se não ficou com portas abertas deixadas pelos hackers.
