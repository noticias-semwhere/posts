---
nome: Falha no Android
codigo: CVE-2026-59024
categoria: Falha · Android
severidade: CRÍTICA
nota: "9,8"
data: 2026-12-03
noticia: actualizacao-do-android-trava-ataques-a-distancia
resumo: Uma falha no leitor de vídeo MPEG-2 do Android podia permitir correr código no telemóvel à distância, sem a vítima tocar em nada. A Google corrigiu-a no boletim de Dezembro e não há ataques conhecidos.
linhas:
  - rotulo: Revelada
    texto: A 1 de Dezembro de 2026, no boletim mensal de segurança do Android publicado pela Google.
  - rotulo: Onde está
    texto: No componente que descodifica vídeos no formato MPEG-2, na parte do sistema (System) do Android 17, versão QPR2.
  - rotulo: O que faz
    texto: Um erro de lógica leva o programa a escrever fora da zona de memória que lhe cabe. Isso pode permitir a um atacante correr código no telemóvel à distância, sem qualquer acção da vítima.
  - rotulo: Alvos conhecidos
    texto: Telemóveis com Android 17 QPR2, incluindo 23 modelos Pixel, do Pixel 6a ao Pixel 11 Pro Fold. Outras marcas recebem a correcção conforme o calendário de cada fabricante.
  - rotulo: Ataques
    texto: A Google diz não ter relatos de ataques. A CISA, a agência de cibersegurança dos EUA, também não registou exploração e a falha não estava no seu catálogo de falhas atacadas a 30 de Novembro.
  - rotulo: Correcção
    texto: Sim. Está incluída na correcção de segurança de 1 de Dezembro de 2026 (nível 2026-12-01 ou posterior), já distribuída aos Pixel e a chegar às outras marcas.
acao: Quem tem Android deve instalar a actualização de Dezembro logo que apareça nas Definições e confirmar que a correcção de segurança é de 1 de Dezembro de 2026 ou mais recente.
fontes:
  - nome: "The Hacker News: Google Fixes Android Video Decoder and IMS Flaws That Could Allow RCE Without User Interaction"
    url: https://thehackernews.com/2026/12/google-fixes-android-video-decoder-and.html
---
A nota 9,8 é a atribuída pela CISA segundo a escala CVSS; a Google classifica a falha como de gravidade "alta", porque avalia o efeito do ataque de outra forma. O mesmo boletim corrige a CVE-2026-59039, uma condição de corrida no IMS (a parte que trata das chamadas pela rede da operadora) que também pode permitir ataques à distância sem interacção, mas com mais dificuldade (nota 8,1), e a CVE-2026-58897, que permite contornar permissões à distância (nota 9,8 da CISA). A única falha classificada como crítica pela Google, a CVE-2026-45530, no leitor de pacotes APEX, só pode ser usada com acesso local ao aparelho. Não há forma de se proteger sem instalar a actualização; a Google recomenda manter o Google Play Protect activo.
