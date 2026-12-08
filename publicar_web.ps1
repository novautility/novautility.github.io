# Publica la web de NOVA en https://novautility.github.io (8-dic-2026, pedido de Diego).
# Requiere que Diego haya creado la organizacion gratuita «novautility» en GitHub
# (https://github.com/account/organizations/new?plan=free). Necesita GitHub CLI con sesion.
#   powershell -ExecutionPolicy Bypass -File publicar_web.ps1
$ErrorActionPreference = 'Continue'  # PS 5.1: con Stop, el stderr de gh/git corta el script
$gh = 'C:\Program Files\GitHub CLI\gh.exe'
$org = 'novautility'
$repo = "$org/$org.github.io"
& $gh api "orgs/$org" --jq .login | Out-Null
if ($LASTEXITCODE) { throw "Falta crear la organizacion $org en GitHub." }
& $gh repo view $repo --json name 2>$null | Out-Null
if ($LASTEXITCODE) { & $gh repo create $repo --public --description 'NOVA Utility Suite' | Out-Null }
Push-Location $PSScriptRoot
try {
    git remote remove nueva 2>$null
    git remote add nueva "https://github.com/$repo.git"
    git push -u nueva HEAD:main --force
    if ($LASTEXITCODE) { throw "No se pudo subir la web." }
    # Pages desde main (si ya estaba, GitHub responde 409 y se ignora).
    & $gh api -X POST "repos/$repo/pages" -f 'source[branch]=main' -f 'source[path]=/' 2>$null | Out-Null
    git remote set-url origin "https://github.com/$repo.git"
    git remote remove nueva
} finally { Pop-Location }
Write-Host "Listo: https://$org.github.io (puede tardar 1-2 min en aparecer)."
