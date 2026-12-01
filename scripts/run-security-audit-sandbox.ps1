<#
.SYNOPSIS
    Runs bounded security-audit commands inside an isolated Docker sandbox.
.DESCRIPTION
    Enforces universal execution safety controls for security-audit-gate:
    - Output directory created OUTSIDE target repo (default: ~/security-audit-skill/<repo>/run-<N>)
    - No external network (--network=none)
    - Read-only root filesystem (--read-only) and read-only target mount (/target:ro)
    - Dropped Linux capabilities (--cap-drop=ALL) and no-new-privileges
    - Low CPU, memory, and PID limits (--cpus=2 --memory=1g --pids-limit=128)
    - Clean allowlisted environment (HOME=/scratch, TMPDIR=/scratch/tmp)
    - Target-controlled processes can write ONLY inside /scratch
#>
[CmdletBinding()]
param(
    [Parameter(Mandatory = $true)]
    [string]$TargetPath,

    [string]$RepoName = "",

    [string]$OutputBase = (Join-Path $HOME "security-audit-skill"),

    [string]$AgentId = "hunter-1",

    [string]$Image = "node:24-alpine",

    [string]$Command = "ls -la /target",

    [switch]$VerifyIsolation,

    [switch]$AllowTargetInsideOutputCheckBypass
)

Set-StrictMode -Version Latest
$ErrorActionPreference = "Stop"

function Test-SafeAgentId {
    param([string]$Id)
    if ($Id -notmatch '^[a-z0-9][a-z0-9_-]{0,63}$') {
        throw "Invalid AgentId '$Id'. Must match ^[a-z0-9][a-z0-9_-]{0,63}$ (lowercase)."
    }
    if ($Id -match '^(con|prn|aux|nul|com[1-9]|lpt[1-9])$') {
        throw "Invalid AgentId '$Id'. Matches reserved Windows device name."
    }
}

function Get-NextRunDirectory {
    param([string]$RepoOutputDir)
    New-Item -ItemType Directory -Path $RepoOutputDir -Force | Out-Null
    $maxRun = 0
    Get-ChildItem -Path $RepoOutputDir -Directory -ErrorAction SilentlyContinue | ForEach-Object {
        if ($_.Name -match '^run-(\d+)$') {
            $n = [int]$Matches[1]
            if ($n -gt $maxRun) { $maxRun = $n }
        }
    }
    $next = $maxRun + 1
    $runDir = Join-Path $RepoOutputDir ("run-$next")
    New-Item -ItemType Directory -Path $runDir -Force | Out-Null
    return @{ RunNumber = $next; RunDir = $runDir }
}

# 1. Resolve and validate target & output paths
if (-not (Test-Path -LiteralPath $TargetPath -PathType Container)) {
    throw "TargetPath does not exist or is not a directory: $TargetPath"
}
$ResolvedTarget = (Resolve-Path -LiteralPath $TargetPath).Path

if ([string]::IsNullOrWhiteSpace($RepoName)) {
    $leaf = Split-Path -Path $ResolvedTarget -Leaf
    $RepoName = ($leaf.ToLowerInvariant() -replace '[^a-z0-9._-]', '-')
}
Test-SafeAgentId -Id $AgentId

$ResolvedOutputBase = [System.IO.Path]::GetFullPath($OutputBase)
$NormalizedTarget = $ResolvedTarget.TrimEnd('\', '/') + [System.IO.Path]::DirectorySeparatorChar
$NormalizedOutput = $ResolvedOutputBase.TrimEnd('\', '/') + [System.IO.Path]::DirectorySeparatorChar
if (-not $AllowTargetInsideOutputCheckBypass -and $NormalizedOutput.StartsWith($NormalizedTarget, [System.StringComparison]::OrdinalIgnoreCase)) {
    throw "OutputBase ($ResolvedOutputBase) must be outside TargetPath ($ResolvedTarget)."
}

# 2. Check Docker availability
$dockerCmd = Get-Command docker -ErrorAction SilentlyContinue
if (-not $dockerCmd) {
    throw "Docker CLI not found in PATH. Sandbox capability missing (report needs_validation)."
}
docker info --format '{{.ServerVersion}}' | Out-Null
if ($LASTEXITCODE -ne 0) {
    throw "Docker daemon is not reachable. Sandbox capability missing (report needs_validation)."
}

# 3. Create external run directory structure with strict agent isolation
$RepoOutDir = Join-Path $ResolvedOutputBase $RepoName
$RunInfo = Get-NextRunDirectory -RepoOutputDir $RepoOutDir
$RunDir = $RunInfo.RunDir
$AgentRoot = Join-Path (Join-Path $RunDir "agents") $AgentId
$ScratchDir = Join-Path $AgentRoot "scratch"
$ScratchTmpDir = Join-Path $ScratchDir "tmp"
$ArtifactsDir = Join-Path $AgentRoot "artifacts"

New-Item -ItemType Directory -Path $ScratchTmpDir -Force | Out-Null
New-Item -ItemType Directory -Path $ArtifactsDir -Force | Out-Null

# Capture git source ref (read-only metadata)
$SourceRef = "non-git"
$IsDirty = $null
if (Get-Command git -ErrorAction SilentlyContinue) {
    $gitHead = git -C $ResolvedTarget rev-parse HEAD 2>$null
    if ($LASTEXITCODE -eq 0 -and $gitHead) {
        $status = git -C $ResolvedTarget status --porcelain 2>$null
        $IsDirty = [bool]($status -and $status.Count -gt 0)
        $SourceRef = $gitHead.Trim()
    }
}

$Metadata = [ordered]@{
    run_id           = "run-$($RunInfo.RunNumber)"
    timestamp_utc    = (Get-Date).ToUniversalTime().ToString("yyyy-MM-ddTHH:mm:ssZ")
    repo             = $RepoName
    target           = $ResolvedTarget
    source_ref       = $SourceRef
    worktree_dirty   = $IsDirty
    agent_id         = $AgentId
    image            = $Image
    execution_policy = "sandboxed-source-and-local-only"
    sandbox_controls = [ordered]@{
        network     = "none"
        read_only   = $true
        target_mode = "ro"
        scratch_dir = $ScratchDir
        cap_drop    = "ALL"
        cpus        = "2"
        memory      = "1g"
        pids_limit  = 128
        env_allow   = @("HOME", "TMPDIR", "TMP", "TEMP", "PATH", "LANG")
    }
    run_status       = "in_progress"
}
$MetadataPath = Join-Path $RunDir "run-metadata.json"
$Metadata | ConvertTo-Json -Depth 5 | Set-Content -Path $MetadataPath -Encoding UTF8

# 4. Build sandbox command
$EffectiveCommand = $Command
if ($VerifyIsolation) {
    $EffectiveCommand = @'
set -u
echo "=== SANDBOX ISOLATION VERIFICATION ==="
echo "ID: $(id)"
echo "PWD: $(pwd)"
echo "ENV_KEYS:"
env | cut -d= -f1 | sort
echo "--- TEST 1: Target Read-Only (/target) ---"
if touch /target/.sandbox_ro_probe 2>/scratch/ro_err.log; then
  echo "FAIL: /target was writable!"
  exit 2
else
  echo "PASS: /target write blocked ($(cat /scratch/ro_err.log | tr '\n' ' '))"
fi
echo "--- TEST 2: Scratch Writable (/scratch) ---"
if echo "ok-$(date -u +%s)" > /scratch/sandbox_probe.txt; then
  echo "PASS: /scratch writable ($(cat /scratch/sandbox_probe.txt))"
else
  echo "FAIL: /scratch not writable!"
  exit 3
fi
echo "--- TEST 3: No Egress Network (--network=none) ---"
if nc -z -w 2 1.1.1.1 443 2>/scratch/net_err.log || wget -q -T 2 -O /dev/null https://example.com 2>>/scratch/net_err.log; then
  echo "FAIL: external network reachable!"
  exit 4
else
  echo "PASS: network egress blocked"
fi
echo "=== ALL ISOLATION CHECKS PASSED ==="
'@
}

# Normalize line endings for Linux sh and write script inside scratch (avoids Windows argv quoting issues)
$EffectiveCommand = ($EffectiveCommand -replace "`r`n", "`n") + "`n"
$CmdScriptHost = Join-Path $ScratchDir "sandbox-cmd.sh"
[System.IO.File]::WriteAllText($CmdScriptHost, $EffectiveCommand, (New-Object System.Text.UTF8Encoding($false)))

# Normalize Windows paths for Docker bind mounts
$TargetMount = "${ResolvedTarget}:/target:ro"
$ScratchMount = "${ScratchDir}:/scratch:rw"

$DockerArgs = @(
    "run", "--rm",
    "--network=none",
    "--read-only",
    "--cap-drop=ALL",
    "--security-opt=no-new-privileges:true",
    "--cpus=2",
    "--memory=1g",
    "--pids-limit=128",
    "--env", "HOME=/scratch",
    "--env", "TMPDIR=/scratch/tmp",
    "--env", "TMP=/scratch/tmp",
    "--env", "TEMP=/scratch/tmp",
    "--env", "PATH=/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin",
    "--env", "LANG=C.UTF-8",
    "-v", $TargetMount,
    "-v", $ScratchMount,
    "-w", "/target",
    $Image,
    "sh", "/scratch/sandbox-cmd.sh"
)

Write-Host "Running sandbox ($($Metadata.run_id)) -> OutputDir: $RunDir" -ForegroundColor Cyan
$prevMsys = $env:MSYS_NO_PATHCONV
$env:MSYS_NO_PATHCONV = "1"
try {
    $OutputLines = & docker @DockerArgs 2>&1
    $ExitCode = $LASTEXITCODE
} finally {
    $env:MSYS_NO_PATHCONV = $prevMsys
}

$LogPath = Join-Path $ScratchDir "sandbox-stdout.log"
$OutputLines | Out-File -FilePath $LogPath -Encoding UTF8

# Update metadata with final status (note: artifacts/ stays parent-owned; only metadata & log written by parent)
$Metadata.run_status = if ($ExitCode -eq 0) { "completed" } else { "failed" }
$Metadata.exit_code = $ExitCode
$Metadata.completed_utc = (Get-Date).ToUniversalTime().ToString("yyyy-MM-ddTHH:mm:ssZ")
$Metadata | ConvertTo-Json -Depth 5 | Set-Content -Path $MetadataPath -Encoding UTF8

$OutputLines | ForEach-Object { Write-Host $_ }
Write-Host "Sandbox finished with exit code $ExitCode. Metadata: $MetadataPath" -ForegroundColor Cyan

exit $ExitCode
