---
titulo: ZeroTier pede aos clientes que criem as redes de novo
resumo: A ZeroTier diz que hackers entraram nos seus sistemas entre 18 e 22 de Dezembro. Não há provas de uso das chaves dos clientes, mas a empresa recomenda refazer as redes.
data: 2027-01-01
nivel: ALTO
tema: ciberseguranca
ilustracao: vpn
caixa: O QUE FAZER
acao: Criar as redes de novo, migrar os aparelhos, refazer a autenticação em dois passos e rever administradores e aparelhos desconhecidos.
fontes:
- nome: 'The Hacker News: ZeroTier Discloses Breach Linked to Suspected Zero-Day'
  url: https://thehackernews.com/2026/12/zerotier-discloses-breach-linked-to.html
- nome: 'ZeroTier: aviso de estado do incidente'
  url: https://status.zerotier.com/posts/details/PEAUZTB
---

A ZeroTier, empresa que permite ligar computadores e telemóveis numa rede privada pela Internet, revelou que hackers entraram nos seus sistemas entre 18 e 22 de Dezembro. A porta de entrada terá sido uma falha até então desconhecida (dia zero) na plataforma mais antiga, a Legacy Central.

## O que se sabe
A empresa diz que o ataque atingiu a sua rede interna, bases de dados e alguns dados de facturação, e possivelmente repositórios de código. Já trocou todas as credenciais e chaves de segurança, corrigiu a falha, pôs servidores novos e reforçou a vigilância. Não revelou que falha foi usada.

## O risco principal
Os atacantes podem ter tido acesso às chaves dos controladores alojados pela ZeroTier. Com elas, poderiam mudar as configurações das redes dos clientes, por exemplo acrescentando aparelhos não autorizados. A empresa diz que não pode confirmar se as chaves foram acedidas e que não tem provas de que isso tenha acontecido.

## O que não foi afectado
A ZeroTier diz que não foram atingidos os servidores de raiz por si alojados, os controladores geridos pelos próprios clientes, o programa ZeroTier One, o produto Quantum nem o tráfego cifrado que passa pelas redes.

## O que fazer
Por precaução, a empresa pede aos clientes que criem as redes de novo e migrem os aparelhos, refaçam a autenticação em dois passos e vigiem contas, administradores e aparelhos desconhecidos. Está a contactar directamente os clientes cujos dados possam ter sido atingidos, mas não disse quantos são.
