# MAWE TI VPN P2P — Instalador Corporativo (Baseado em NetBird Open-Source)

Instalador Windows 64-bit personalizado com a identidade visual da **MAWE TI**, pré-configurado para o servidor próprio **`https://netbird.mawe.com.br`** e com interface desktop em **Português (BR)** nativo (`NetBird v0.84.1+`).

## O que o `Setup-MAWE-TI-VPN-P2P.exe` faz
- Instala silenciosamente o serviço WireGuard/NetBird (suporta `/VERYSILENT /NORESTART` via Tactical RMM / GPO);
- Pré-configura o servidor **`https://netbird.mawe.com.br`**;
- Remove o atalho `NetBird.lnk` padrão e cria o atalho **`MAWE TI VPN P2P`** com o ícone oficial arredondado da MAWE TI na Área de Trabalho e Menu Iniciar;
- Mantém os binários internos assinados digitalmente pela NetBird (zero falso-positivo de antivírus!).
