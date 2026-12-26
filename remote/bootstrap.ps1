$ErrorActionPreference="Stop"
function Install-MA2Dependency([string]$id) {
 if(-not (Get-Command winget -ErrorAction SilentlyContinue)){throw "Install $id from its official publisher, then rerun setup"}
 winget install --exact --id $id --source winget
 if($LASTEXITCODE -ne 0){throw "Check the installation of $id"}
 $env:Path = [Environment]::GetEnvironmentVariable('Path','Machine')+';'+[Environment]::GetEnvironmentVariable('Path','User')+';'+$env:Path
}
if(!(Get-Command py.exe -ErrorAction SilentlyContinue) -or !(& py.exe -3.12 -c "print(1)" 2>$null)){ 
 $localPy=Get-Command python.exe -ErrorAction SilentlyContinue
 if(!$localPy -or $localPy.Source -like '*WindowsApps*' -or !(& $localPy.Source -c "import sys;print(1 if sys.version_info[:2]==(3,12) else '')")){Install-MA2Dependency 'Python.Python.3.12'}
}
if(!(Get-Command node.exe -ErrorAction SilentlyContinue) -or !(Get-Command npm.cmd -ErrorAction SilentlyContinue)){Install-MA2Dependency 'OpenJS.NodeJS.LTS'}
if(!(Get-Command ffmpeg.exe -ErrorAction SilentlyContinue) -or !(Get-Command ffprobe.exe -ErrorAction SilentlyContinue)){Install-MA2Dependency 'Gyan.FFmpeg'}
if(!(Test-Path "$env:ProgramFiles\Google\Chrome\Application\chrome.exe") -and !(Test-Path "$env:LOCALAPPDATA\Google\Chrome\Application\chrome.exe") -and !(Test-Path "${env:ProgramFiles(x86)}\Google\Chrome\Application\chrome.exe")){Install-MA2Dependency 'Google.Chrome'}
if(Get-Command py.exe -ErrorAction SilentlyContinue){& py.exe -3.12 -B -X utf8 "$PSScriptRoot\setup.py"}else{& python.exe -B -X utf8 "$PSScriptRoot\setup.py"}
exit $LASTEXITCODE
