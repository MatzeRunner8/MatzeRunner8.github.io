<#
  Dunkle Bildschirmfotos für die Webseite, in Deutsch und Englisch, nach ..\..\shots\<tool>\.
  Aufruf:  tools\shots\shots.ps1 [-Only diskbenchbox,gpufanbox,timebackupbox]
  Nur Beispieldaten: keine eigenen Ordner, Namen oder Pfade des Rechners.
  RamDiskBox hat ein eigenes Skript: ..\..\..\RAMDiskBox\tools\screenshots.ps1 -Out <Ordner>. Es bindet kurz die
  RAM-Laufwerke X:, Y: und Z: ein; danach die vier dunklen Bilder nach shots\ramdiskbox kopieren.
#>
param([string[]]$Only = @('diskbenchbox', 'gpufanbox', 'timebackupbox'), [string]$Temp = $env:TEMP)
$ErrorActionPreference = 'Stop'
$site = Split-Path (Split-Path $PSScriptRoot -Parent) -Parent
$proj = Split-Path $site -Parent
$out = Join-Path $site 'shots'
$work = Join-Path $Temp ('justbox-shots-' + [guid]::NewGuid().ToString('N').Substring(0, 8))
New-Item -ItemType Directory -Force $work | Out-Null
Add-Type -AssemblyName System.Drawing
Add-Type @"
using System; using System.Runtime.InteropServices;
public class JS {
  [DllImport("user32.dll", CharSet=CharSet.Unicode)] public static extern IntPtr FindWindowW(string c, string t);
  [DllImport("user32.dll")] public static extern IntPtr SendMessageW(IntPtr h, uint m, IntPtr w, IntPtr l);
  [DllImport("user32.dll")] public static extern bool PostMessageW(IntPtr h, uint m, IntPtr w, IntPtr l);
  [DllImport("user32.dll")] public static extern bool SetWindowPos(IntPtr h, IntPtr after, int x, int y, int cx, int cy, uint f);
  [DllImport("user32.dll")] public static extern bool GetClientRect(IntPtr h, out RECT r);
  [DllImport("user32.dll")] public static extern bool PrintWindow(IntPtr h, IntPtr dc, uint f);
  [DllImport("user32.dll", CharSet=CharSet.Unicode)] public static extern int GetDlgItemTextW(IntPtr h, int id, System.Text.StringBuilder s, int n);
  [DllImport("user32.dll")] public static extern bool SetProcessDPIAware();
  [StructLayout(LayoutKind.Sequential)] public struct RECT { public int L, T, R, B; }
}
"@
[JS]::SetProcessDPIAware() | Out-Null
function OutDir($tool) { $d = Join-Path $out $tool; New-Item -ItemType Directory -Force $d | Out-Null; $d }
function ClientShot([IntPtr]$h, [string]$file) {
    $r = New-Object JS+RECT; [JS]::GetClientRect($h, [ref]$r) | Out-Null
    $bmp = New-Object Drawing.Bitmap $r.R, $r.B
    $g = [Drawing.Graphics]::FromImage($bmp); $dc = $g.GetHdc()
    [JS]::PrintWindow($h, $dc, 3) | Out-Null   # nur Inhalt, vollständig gezeichnet
    $g.ReleaseHdc($dc); $g.Dispose()
    $bmp.Save($file, [Drawing.Imaging.ImageFormat]::Png); "$file ($($bmp.Width) x $($bmp.Height))"; $bmp.Dispose()
}

if ($Only -contains 'gpufanbox') {
    $csc = & "${env:ProgramFiles(x86)}\Microsoft Visual Studio\Installer\vswhere.exe" -latest -products * -find 'MSBuild\**\Bin\Roslyn\csc.exe' | Select-Object -First 1
    $fw = "$env:WINDIR\Microsoft.NET\Framework64\v4.0.30319"
    $src = Get-ChildItem "$proj\GPUfanBox\src\*.cs" | Where-Object Name -ne 'FanController.cs' | ForEach-Object FullName
    $man = (Get-Content "$proj\GPUfanBox\src\app.manifest" -Raw) -replace 'requireAdministrator', 'asInvoker'
    [IO.File]::WriteAllText("$work\app.manifest", $man)
    & $csc /nologo /noconfig /nostdlib /platform:x64 /optimize+ /utf8output "/lib:$fw" /r:mscorlib.dll /r:System.dll /r:System.Core.dll /r:System.Drawing.dll /r:System.Windows.Forms.dll `
        /target:winexe /main:GPUfanBox.Shot "/win32manifest:$work\app.manifest" "/resource:$proj\GPUfanBox\src\kofi.png,GPUfanBox.kofi.png" "/out:$work\gpushot.exe" @src "$PSScriptRoot\GpuFanShot.cs"
    if ($LASTEXITCODE) { throw 'GPUfanBox-Aufnahmeprogramm nicht gebaut' }
    foreach ($l in 'de', 'en') { $f = Join-Path (OutDir 'gpufanbox') "main-$l.png"; Start-Process "$work\gpushot.exe" -ArgumentList $l, "`"$f`"" -Wait; $f }
}

if ($Only -contains 'diskbenchbox') {
    # Ein echter Messlauf auf C: (1 GiB, 1 Durchgang), danach dasselbe Ergebnis in beiden Sprachen
    Copy-Item "$proj\DiskBenchBox\build\bin\DiskBenchBox.exe" $work
    $env:DBB_THEME = 'dark'; $env:DBB_LANG = $null
    $ini = "[Settings]`r`nTarget=C:\`r`nSizeMiB=1024`r`nCount=1`r`nSeconds=5`r`nInterval=1`r`nTheme=dark`r`n"
    [IO.File]::WriteAllText("$work\DiskBenchBox.ini", $ini, [Text.Encoding]::Unicode)
    $env:DBB_SHOT = "$work\dbb.png"
    $p = Start-Process "$work\DiskBenchBox.exe" -WorkingDirectory $work -PassThru
    for ($i = 0; $i -lt 40; $i++) { Start-Sleep -Milliseconds 200; $p.Refresh(); if ($p.MainWindowHandle -ne 0) { break } }
    $h = $p.MainWindowHandle
    [JS]::PostMessageW($h, 0x111, [IntPtr]110, [IntPtr]0) | Out-Null   # Alle Tests
    # Der Knopf heißt während der Messung anders; fertig, sobald die Beschriftung wieder wechselt
    $name = { $b = New-Object Text.StringBuilder 100; [JS]::GetDlgItemTextW($h, 110, $b, 100) | Out-Null; $b.ToString() }
    Start-Sleep -Seconds 3; $busy = & $name
    for ($i = 0; $i -lt 100 -and (& $name) -eq $busy; $i++) { Start-Sleep -Seconds 1 }
    foreach ($l in @('de', 271), @('en', 272)) {
        [JS]::PostMessageW($h, 0x111, [IntPtr]$l[1], [IntPtr]0) | Out-Null
        Start-Sleep -Milliseconds 1200
        ClientShot $h (Join-Path (OutDir 'diskbenchbox') "main-$($l[0]).png")
    }
    $p.CloseMainWindow() | Out-Null; if (-not $p.WaitForExit(4000)) { $p.Kill() }
    $env:DBB_THEME = $null; $env:DBB_SHOT = $null
}

if ($Only -contains 'timebackupbox') {
    if ((Get-PSDrive -PSProvider FileSystem).Name -contains 'E') { throw 'E: ist belegt' }
    $now = Get-Date
    foreach ($l in 'de', 'en') {
        $store = "$work\store-$l"; $data = "$work\data-$l"; New-Item -ItemType Directory -Force $data | Out-Null
        $names = if ($l -eq 'de') { 'Dokumente', 'Bilder', 'Projekte' } else { 'Documents', 'Pictures', 'Projects' }
        $dates = @(1..6 | ForEach-Object { $now.AddHours(-$_) }) + @(2..20 | ForEach-Object { $now.AddDays(-$_) }) + @(5..12 | ForEach-Object { $now.AddDays(-7 * $_) }) + $now.AddMinutes(-9)
        foreach ($d in $dates) { New-Item -ItemType Directory -Force "$store\TimeBackupBox.backupdb\$env:COMPUTERNAME\$($d.ToString('yyyy-MM-dd-HHmmss'))\D\$($names[0])" | Out-Null }
        $last = $now.AddMinutes(-9)
        @{ Destination = 'E:\'; DestinationLabel = 'Backup (E:)'; Sources = @($names | ForEach-Object { "D:\$_" }); Frequency = 'Hourly'; StartWithWindows = $false; Notifications = $false
           LastSuccess = $last.ToString('yyyy-MM-ddTHH:mm:ss'); LastAttempt = $last.ToString('yyyy-MM-ddTHH:mm:ss') } | ConvertTo-Json | Set-Content -Encoding UTF8 "$data\settings.json"
        subst E: $store
        try {
            $env:TIMEBACKUPBOX_DATA = $data
            $p = Start-Process "$proj\TimeBackupBox\dist\TimeBackupBox.exe" -ArgumentList '--lang', $l, '--appearance', 'dark' -PassThru
            for ($i = 0; $i -lt 60; $i++) { Start-Sleep -Milliseconds 500; $p.Refresh(); if ($p.MainWindowHandle -ne 0) { break } }
            $h = $p.MainWindowHandle
            [JS]::SetWindowPos($h, [IntPtr]0, 60, 0, 1120, 1640, 0x0014) | Out-Null
            Start-Sleep -Seconds 4
            $f = Join-Path (OutDir 'timebackupbox') "main-$l.png"
            ClientShot $h "$work\tbb.png"
            # unter der Karte „Gesicherte Ordner“ abschneiden (Höhe bei 175 % Skalierung)
            $img = [Drawing.Image]::FromFile("$work\tbb.png"); $cut = $img.Clone((New-Object Drawing.Rectangle 0, 0, $img.Width, $(if ($l -eq 'de') { 1552 } else { 1488 })), $img.PixelFormat)
            $img.Dispose(); $cut.Save($f, [Drawing.Imaging.ImageFormat]::Png); $cut.Dispose()
        } finally { if ($p -and -not $p.HasExited) { $p.Kill(); $p.WaitForExit(3000) | Out-Null }; subst E: /D; $env:TIMEBACKUPBOX_DATA = $null }
    }
}
Remove-Item -Recurse -Force $work -ErrorAction SilentlyContinue
