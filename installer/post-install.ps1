$ErrorActionPreference = 'SilentlyContinue'

# 1. Fecha qualquer instancia antiga da interface grafica
Get-Process -Name 'netbird-ui' | Stop-Process -Force
Start-Sleep -Seconds 2

# 2. Instala o servico oficial NetBird apenas se ainda nao estiver instalado
if (-not (Test-Path 'C:\Program Files\NetBird\netbird.exe')) {
    $baseSetup = 'C:\Program Files\MAWE TI VPN P2P\netbird_installer.exe'
    if (Test-Path $baseSetup) {
        Start-Process -FilePath $baseSetup -ArgumentList '/S' -Wait -WindowStyle Hidden
        Start-Sleep -Seconds 4
    }
}

# 3. Garante que netbird-ui foi fechado e aplica nossa interface personalizada MAWE TI VPN P2P
Get-Process -Name 'netbird-ui' | Stop-Process -Force
Start-Sleep -Seconds 2
$customUi = 'C:\Program Files\MAWE TI VPN P2P\netbird-ui.exe'
if (Test-Path $customUi) {
    Copy-Item -Path $customUi -Destination 'C:\Program Files\NetBird\netbird-ui.exe' -Force
}

# 4. Remove atalhos padrao "NetBird" da Area de Trabalho
Remove-Item 'C:\Users\Public\Desktop\NetBird.lnk', "$env:USERPROFILE\Desktop\NetBird.lnk" -Force

# 5. Configura servidor proprio MAWE TI
$nbCli = 'C:\Program Files\NetBird\netbird.exe'
if (Test-Path $nbCli) {
    & $nbCli service reconfigure --management-url 'https://netbird.mawe.com.br' 2>$null
}
Start-Sleep -Seconds 1
