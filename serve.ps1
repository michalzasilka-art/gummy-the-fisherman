# serve.ps1: a tiny local web server for this folder (used by "Start game (Windows).bat" when Python is not installed)
param([int]$Port = 8090, [string]$Start = "/")
$root = $PSScriptRoot
$types = @{ ".html"="text/html"; ".js"="text/javascript"; ".mjs"="text/javascript"; ".css"="text/css"; ".json"="application/json"; ".png"="image/png"; ".jpg"="image/jpeg"; ".jpeg"="image/jpeg"; ".webp"="image/webp"; ".gif"="image/gif"; ".svg"="image/svg+xml"; ".glb"="model/gltf-binary"; ".gltf"="model/gltf+json"; ".bin"="application/octet-stream"; ".mp4"="video/mp4"; ".webm"="video/webm"; ".mp3"="audio/mpeg"; ".ogg"="audio/ogg"; ".wav"="audio/wav"; ".woff2"="font/woff2"; ".ico"="image/x-icon"; ".wasm"="application/wasm" }
$l = New-Object System.Net.HttpListener; $l.Prefixes.Add("http://localhost:$Port/"); $l.Start()
Start-Process "http://localhost:$Port$Start"
Write-Host "Playing at http://localhost:$Port$Start  (close this window to stop)"
while ($l.IsListening) {
  $c = $l.GetContext(); $p = [Uri]::UnescapeDataString($c.Request.Url.AbsolutePath)
  if ($p.EndsWith("/")) { $p += "index.html" }
  $f = Join-Path $root ($p.TrimStart("/") -replace "/", "\")
  if (Test-Path $f -PathType Leaf) { $b = [IO.File]::ReadAllBytes($f); $e = [IO.Path]::GetExtension($f).ToLower(); $c.Response.ContentType = $(if ($types[$e]) { $types[$e] } else { "application/octet-stream" }); $c.Response.ContentLength64 = $b.Length; $c.Response.OutputStream.Write($b, 0, $b.Length) }
  else { $c.Response.StatusCode = 404 }
  $c.Response.Close()
}
