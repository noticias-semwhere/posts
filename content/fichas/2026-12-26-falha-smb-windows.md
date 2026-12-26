---
nome: Falha no SMB
codigo: CVE-2026-126983
categoria: Windows SMB
severidade: ALTA
nota: "7,4"
data: '2026-12-26'
noticia: falha-smb-windows-assinatura
resumo: A Microsoft avisou de uma falha na assinatura do SMB que pode permitir forjar tráfego e ler, alterar ou apagar ficheiros, desde que o atacante consiga interceptar a sessão.
linhas:
- rotulo: Revelada
  texto: Aviso da Microsoft por volta de 23.12.2026
- rotulo: Onde está
  texto: Windows 11 (23H2 a 26H2), Server 2022 e 2025
- rotulo: O que faz
  texto: Permite forjar tráfego SMB assinado com AES-GMAC
- rotulo: Alvos
  texto: Quem interceta a rede entre cliente e servidor
- rotulo: Ataques
  texto: Nenhum conhecido; exploração pouco provável
- rotulo: Correcção
  texto: Em desenvolvimento, sem data de lançamento
acao: Exigir encriptação SMB ou limitar a porta 445 a redes de confiança até haver correcção.
fontes:
- nome: The Hacker News
  url: https://thehackernews.com/2026/12/microsoft-warns-of-unpatched-smb-flaw.html
---

A falha CVE-2026-126983 afecta a assinatura do protocolo SMB, usado pelo Windows para partilhar ficheiros em rede. Segundo a Microsoft, um atacante que consiga interceptar uma sessão assinada com AES-GMAC pode forjar o tráfego. A empresa considera a exploração pouco provável e não há ataques conhecidos. Ainda não há correcção do Windows.
