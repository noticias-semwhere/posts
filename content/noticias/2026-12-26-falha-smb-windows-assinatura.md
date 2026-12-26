---
titulo: Falha no Windows deixa forjar ficheiros na rede
resumo: A Microsoft avisou de uma falha ainda sem correcção na assinatura do SMB, o protocolo de partilha de ficheiros do Windows 11 e do Windows Server. Não há ataques conhecidos.
data: '2026-12-26'
nivel: MÉDIO
tema: ciberseguranca
ilustracao: portatil
caixa: O QUE FAZER
acao: Técnicos devem exigir encriptação SMB ou limitar o tráfego SMB a redes de confiança até haver correcção.
fontes:
- nome: The Hacker News
  url: https://thehackernews.com/2026/12/microsoft-warns-of-unpatched-smb-flaw.html
---

A Microsoft avisou, por volta de 23 de Dezembro, de uma falha ainda sem correcção na assinatura do SMB, o protocolo que o Windows usa para partilhar ficheiros em rede. A assinatura serve para impedir que o tráfego seja alterado pelo caminho. A falha pode anular essa protecção.

## O que se sabe

O aviso (ADV260003) abrange cinco versões do Windows 11, da 23H2 à 26H2, e o Windows Server 2022 e 2025. Um atacante que consiga interceptar uma sessão assinada com o algoritmo AES-GMAC pode forjar o tráfego e ler, alterar ou apagar os ficheiros a que o utilizador autenticado tenha acesso. Não precisa de ter conta no servidor.

O problema está na reutilização de um valor de segurança (nonce) quando a sessão é associada a uma ligação adicional através do SMB Multichannel. A falha tem o código CVE-2026-126983 e nota 7,4 em 10.

## Há ataques?

A Microsoft diz que a falha foi divulgada publicamente, mas não foi explorada, e considera a exploração pouco provável.

## O que fazer

Os administradores podem exigir a encriptação do SMB, que é a única opção suportada em sistemas que usam SMB sobre RDMA. Podem também restringir o tráfego SMB (porta TCP 445) a redes de confiança, o que dificulta a interceptação sem eliminar a falha. A Microsoft está a desenvolver uma actualização, sem data de lançamento. Os projectos Samba já publicaram correcções a 10 de Dezembro, mas essas não corrigem o Windows.
