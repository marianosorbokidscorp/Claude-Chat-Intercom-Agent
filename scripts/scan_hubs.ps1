# scan_hubs.ps1
# Escanea un vault de Obsidian y detecta notas con alta cantidad de conexiones entrantes.
# Uso: .\scan_hubs.ps1 -VaultPath "C:\...\mi-vault" -TopN 10

param(
    [Parameter(Mandatory=$true)]
    [string]$VaultPath,
    [int]$TopN = 10
)

if (-not (Test-Path $VaultPath)) {
    Write-Error "El vault no existe en: $VaultPath"
    exit 1
}

$linkCounts  = @{}  # in-degree:  cuántas notas apuntan A esta nota
$outDegree   = @{}  # out-degree: cuántos links tiene esta nota hacia otras
$manualHubs  = @()  # notas marcadas con hub: true en su frontmatter

Get-ChildItem $VaultPath -Recurse -Filter "*.md" | ForEach-Object {
    $file    = $_
    $content = Get-Content $file.FullName -Raw -ErrorAction SilentlyContinue
    if (-not $content) { return }

    # Detectar marcado manual de hub en frontmatter
    if ($content -match '(?m)^hub:\s*true') {
        $manualHubs += $file.BaseName
    }

    # Contar links salientes de este archivo
    $links = [regex]::Matches($content, '\[\[([^\]|#]+)')
    $outDegree[$file.BaseName] = $links.Count

    # Sumar in-degree a cada nota destino
    foreach ($link in $links) {
        $target = $link.Groups[1].Value.Trim()
        if (-not $linkCounts.ContainsKey($target)) {
            $linkCounts[$target] = 0
        }
        $linkCounts[$target]++
    }
}

# Construir resultado ordenado
$results = $linkCounts.GetEnumerator() |
    Sort-Object Value -Descending |
    Select-Object -First $TopN |
    ForEach-Object {
        $name = $_.Key
        [PSCustomObject]@{
            Nota            = $name
            Conexiones_In   = $_.Value
            Conexiones_Out  = if ($outDegree.ContainsKey($name)) { $outDegree[$name] } else { 0 }
            Marcada_Manual  = ($manualHubs -contains $name)
            Sugerido_Por    = if ($manualHubs -contains $name) { "manual" } else { "sistema" }
        }
    }

Write-Output "`n=== CANDIDATOS A HUB NOTE (Top $TopN por conexiones entrantes) ===`n"
$results | Format-Table -AutoSize

Write-Output "`n=== NOTAS MARCADAS MANUALMENTE COMO HUB ===`n"
if ($manualHubs.Count -eq 0) {
    Write-Output "(ninguna — agregá 'hub: true' al frontmatter de una nota para marcarla)`n"
} else {
    $manualHubs | ForEach-Object { Write-Output "  - $_" }
    Write-Output ""
}

# Exportar JSON para que el setup lo consuma
$output = @{
    top_connected = $results | ForEach-Object { @{
        nota           = $_.Nota
        conexiones_in  = $_.Conexiones_In
        conexiones_out = $_.Conexiones_Out
        marcada_manual = $_.Marcada_Manual
        sugerido_por   = $_.Sugerido_Por
    }}
    manual_hubs = $manualHubs
}

$jsonPath = Join-Path $VaultPath "_system\hub_candidates.json"
$output | ConvertTo-Json -Depth 5 | Set-Content $jsonPath -Encoding UTF8
Write-Output "Resultado exportado a: $jsonPath`n"
