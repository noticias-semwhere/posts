---
titulo: IA da Google e da Anthropic encontra falha com 18 anos nos computadores
resumo: "Programas de IA das duas empresas descobriram, cada um por si, uma falha antiga no código que arranca o computador. A correcção já existe, mas ainda está a chegar aos fabricantes."
data: 2026-12-02
nivel: MÉDIO
tema: ciberseguranca
ilustracao: portatil
caixa: O QUE FAZER
acao: "Instale as actualizações do fabricante do seu computador, incluindo as da BIOS, assim que surgirem. Empresas devem acompanhar os avisos dos fabricantes."
fontes:
  - nome: "The Hacker News: Google and Anthropic AI Found an 18-Year-Old UEFI Flaw That Can Bypass Secure Boot"
    url: https://thehackernews.com/2026/12/google-and-anthropic-ai-found-18-year.html
---
Modelos de inteligência artificial da Google e da Anthropic descobriram, cada um sem saber do outro, uma falha de segurança com 18 anos no código que arranca muitos computadores. A notícia foi publicada esta segunda-feira pelo The Hacker News. A falha permite correr programas antes de o próprio sistema operativo, como o Windows, começar a funcionar.

## O que se passa

O problema está no EDK II, uma base de código aberto usada por muitos fabricantes para criar o programa de arranque dos computadores (UEFI, o sucessor da antiga BIOS). Mais concretamente, está na parte que permite arrancar o computador a partir da rede (PXE), algo comum em empresas.

Em laboratório, a Google mostrou que a falha serve para contornar o "arranque seguro" (Secure Boot), uma protecção que impede o computador de carregar programas não autorizados quando liga. Um programa malicioso instalado nesta fase é muito difícil de detectar e pode sobreviver mesmo à reinstalação do Windows.

## Quem está em risco

O risco maior é para empresas e organizações que usam o arranque pela rede. Não há relatos de ataques. A correcção já foi feita no código de base, mas cada fabricante tem de a incluir nas suas próprias actualizações, e isso ainda está a acontecer.

## Porque importa

O caso mostra como a IA está a mudar a segurança informática: encontrou em pouco tempo uma falha que passou despercebida durante quase duas décadas. A mesma capacidade pode ser usada por hackers, o que torna as actualizações ainda mais importantes.

## O que fazer

Quem tem computador deve manter activas as actualizações do fabricante (Dell, HP, Lenovo e outros), incluindo as da BIOS, e instalá-las quando aparecerem. Nas empresas, os responsáveis de informática devem acompanhar os avisos dos fabricantes e desactivar o arranque pela rede onde não for necessário.
