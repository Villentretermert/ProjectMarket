param([switch]$StatusOnly)
$ErrorActionPreference = 'Stop'
$repoDirectory = (Resolve-Path (Join-Path $PSScriptRoot '..')).Path
$privateDirectory = Join-Path $repoDirectory '.local/local-pilot'
Push-Location $repoDirectory
try {
    if (-not (Test-Path -LiteralPath '.local/pm021/docker.env')) {
        throw 'Configure the local pilot first using docs/setup/LOCAL_DELIVERY.md.'
    }
    if (-not $StatusOnly) {
        & wsl -d Ubuntu --exec docker info --format '{{.ServerVersion}}' 2>$null | Out-Null
        if ($LASTEXITCODE -ne 0) {
            & wsl -d Ubuntu -u root --exec /usr/sbin/service docker start
            if ($LASTEXITCODE -ne 0) { throw 'Docker service could not start.' }
            # WSL service start returns before the socket is ready.
            $dockerReady = $false
            for ($attempt = 0; $attempt -lt 24; $attempt++) {
                Start-Sleep -Seconds 5
                & wsl -d Ubuntu --exec docker info --format '{{.ServerVersion}}' 2>$null | Out-Null
                if ($LASTEXITCODE -eq 0) { $dockerReady = $true; break }
            }
            if (-not $dockerReady) { throw 'Docker did not become ready within two minutes.' }
        }
        & wsl -d Ubuntu --exec docker compose --project-name marketob-pm021 --env-file .local/pm021/docker.env -f compose.yaml -f deploy/compose.local.yaml up --detach --no-build --no-recreate --pull never --wait --wait-timeout 120
        if ($LASTEXITCODE -ne 0) { throw 'Pilot readiness failed; existing volumes are preserved.' }
        New-Item -ItemType Directory -Path $privateDirectory -Force | Out-Null
        foreach ($kind in @('catalog', 'news')) {
            $module = 'marketob_bots.' + $kind
            $configuration = '.local/pm021/preview-bots2/' + $kind + '.env'
            if (-not (Test-Path -LiteralPath $configuration)) { throw "Missing private $kind configuration." }
            $active = @(Get-CimInstance Win32_Process -Filter "Name = 'python.exe'" | Where-Object {
                $_.CommandLine -like "*$module*" -and $_.CommandLine -like "*$configuration*"
            })
            if ($active.Count -eq 0) {
                $interval = if ($kind -eq 'news') { 300 } else { 2.5 }
                Start-Process -FilePath (Join-Path $repoDirectory '.venv-dev/Scripts/python.exe') -ArgumentList "-m $module --env-file $configuration --interval $interval" -WorkingDirectory $repoDirectory -WindowStyle Hidden -RedirectStandardOutput (Join-Path $privateDirectory "$kind.stdout.log") -RedirectStandardError (Join-Path $privateDirectory "$kind.stderr.log") | Out-Null
                Write-Output "$kind bot started."
            } else { Write-Output "$kind bot already running." }
        }
    }
    & wsl -d Ubuntu --exec docker ps --filter name=marketob-pm021 --format '{{.Names}} {{.Status}}'
    if ($LASTEXITCODE -ne 0) { throw 'Docker status is unavailable.' }
    $ready = Invoke-RestMethod -Uri 'http://127.0.0.1:19000/health/ready' -TimeoutSec 10
    if ($ready.database -ne 'ok') { throw 'Database is not ready.' }
    Write-Output 'MarkeTOB: http://127.0.0.1:19000/app/'
} finally { Pop-Location }
