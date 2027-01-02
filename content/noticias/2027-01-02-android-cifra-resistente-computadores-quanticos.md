---
titulo: Android ganha cifra pensada para resistir a computadores quânticos
resumo: A Google está a activar, no Android 12 ou superior, uma troca de chaves que junta uma cifra clássica e outra resistente a futuros computadores quânticos. A activação decorre até Janeiro de 2027.
data: '2027-01-02'
nivel: NOVIDADE
tema: tecnologia
ilustracao: telemovel
caixa: PORQUE IMPORTA
acao: Não precisa de fazer nada. Mantenha o telemóvel actualizado para receber a protecção.
fontes:
- nome: 'The Hacker News: Google Rolls Out Post-Quantum TLS Protection for Supported Android 12 and Newer Devices'
  url: https://thehackernews.com/2026/12/google-rolls-out-post-quantum-tls.html
---

A Google anunciou que está a tornar a rede do Android resistente a futuros computadores quânticos. Para isso, está a activar em telemóveis compatíveis, com Android 12 ou superior, uma troca de chaves híbrida chamada X25519MLKEM768 nas ligações seguras (TLS 1.3). A activação decorre até Janeiro de 2027.

## O que se sabe

A troca híbrida junta a cifra clássica X25519 a uma cifra do padrão ML-KEM-768 do instituto americano de normas NIST, pensada para resistir a computadores quânticos. Quando a ligação não consegue usar esta troca, o Android recua para cifras tradicionais, por esta ordem: P-384, X25519 e P-256.

A equipa do Android diz que a troca híbrida protege a confidencialidade das ligações e que o suporte à assinatura ML-DSA prepara a autenticação resistente a computadores quânticos.

## Porque importa

Os computadores quânticos ainda não quebram as cifras usadas hoje, mas a indústria está a preparar-se com antecedência. O utilizador não tem de fazer nada. Basta manter o telemóvel actualizado para receber a protecção. A cifra só actua nos telemóveis compatíveis e nas ligações em que o outro lado também a suporta, por isso a activação é gradual. Lemos a notícia através da The Hacker News, em resumo.
