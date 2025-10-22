# Simple server check script
# Usage: Open PowerShell in repo root and run: .\backend\scripts\check_servers.ps1
$ErrorActionPreference = 'Stop'

function Try-Invoke {
    param($uri, $headers = $null)
    try {
        if ($headers) {
            $r = Invoke-WebRequest $uri -UseBasicParsing -TimeoutSec 10 -Headers $headers
        } else {
            $r = Invoke-WebRequest $uri -UseBasicParsing -TimeoutSec 5
        }
        return @{ ok = $true; status = $r.StatusCode; headers = $r.Headers; content = $r.Content }
    } catch {
        return @{ ok = $false; error = $_.Exception.Message }
    }
}

Write-Output "== Server checks (frontend: http://localhost:5500, backend: http://127.0.0.1:8000) =="

$f = Try-Invoke 'http://localhost:5500/index.html'
if ($f.ok) { Write-Output "Frontend index: $($f.status)" } else { Write-Output "Frontend index error: $($f.error)" }

$a = Try-Invoke 'http://127.0.0.1:8000/api/products/' @{ Origin = 'http://localhost:5500' }
if ($a.ok) {
    Write-Output "API: $($a.status)"
    $cors = $a.headers['access-control-allow-origin']
    Write-Output "CORS Access-Control-Allow-Origin: $cors"
    try {
        $json = $a.content | ConvertFrom-Json
        # Handle paginated DRF responses which return { count, next, previous, results: [...] }
        if ($json -and $json.psobject.properties.name -contains 'results') {
            $items = $json.results
        } else {
            $items = $json
        }

        if ($null -eq $items -or $items.Count -eq 0) { Write-Output 'API returned no products' }
        else { $items | Select-Object -First 5 | ForEach-Object { Write-Output ("$($_.id) $($_.name) -> $($_.image)") } }
        if ($items -and $items.Count -gt 0) { $first = $items[0].image } else { $first = $null }
    } catch { Write-Output "Failed to parse API JSON: $($_.Exception.Message)"; $first = $null }
} else {
    Write-Output "API error: $($a.error)"
    exit 1
}

if ($first) {
    if ($first -notmatch '^https?://') { $imgurl = "http://localhost:5500/$first" } else { $imgurl = $first }
    $img = Try-Invoke $imgurl
    if ($img.ok) { Write-Output "First image fetch OK: $($img.status) -> $imgurl" }
    else { Write-Output "First image fetch error: $($img.error) -> $imgurl" }
} else { Write-Output 'No image URL available from first product' }

Write-Output "== End checks =="