---
titulo: Falha no HaloPSA já está a ser atacada
resumo: Hackers exploram uma falha grave do HaloPSA, software de apoio informático, em servidores sem actualização. A Halo diz que a versão alojada por si está corrigida.
data: '2026-12-29'
nivel: ALTO
tema: ciberseguranca
ilustracao: firewall
caixa: O QUE FAZER
acao: Quem tem o HaloPSA no seu servidor deve actualizar já e procurar sinais de intrusão, mesmo depois da correcção.
fontes:
- nome: 'The Hacker News: Halo Confirms Hackers Are Exploiting Halo2Shell on Unpatched Self-Hosted HaloPSA Servers'
  url: https://thehackernews.com/2026/12/halo-confirms-hackers-are-exploiting.html
- nome: 'The Hacker News: Halo Takes Its Entire Hosted PSA Platform Offline'
  url: https://thehackernews.com/2026/12/halo-takes-its-entire-hosted-psa.html
---

A Halo, empresa que faz o HaloPSA, confirmou que há hackers a explorar uma falha grave do programa em servidores que os clientes instalaram por conta própria. O HaloPSA é usado por empresas de apoio informático para gerir pedidos de ajuda, facturação e trabalho com clientes, e os seus servidores podem guardar credenciais de acesso aos sistemas desses clientes.

## O que se sabe
A falha chama-se Halo2Shell e não tem código CVE. Permite a um atacante sem conta obter acesso de administrador e executar comandos no servidor Windows. Os detalhes foram publicados por um investigador independente, Sean Bales, e a empresa de segurança Huntress diz que pelo menos uma organização foi afectada até 28 de Dezembro. A actividade suspeita remonta a 27 de Dezembro.

## O que a Halo fez
A Halo desligou, por precaução, toda a sua plataforma alojada. Diz agora que essas instâncias estão corrigidas e sem sinais de intrusão. A correcção chegou nas versões 2.250.115 (estável) e 2.264.9 (beta).

## Quem está em risco
Só as instalações próprias sem actualização. Quem as usa deve actualizar já e procurar sinais de intrusão mesmo depois da correcção, porque esta não remove um ataque anterior. Deve também rever e mudar chaves de API e senhas, e fazer cópia de segurança da base de dados antes de actualizar.

## E em Angola?
Empresas de apoio informático em Angola que usem o HaloPSA no seu próprio servidor devem seguir estes passos hoje.
