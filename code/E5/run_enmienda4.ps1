# E5 amendment 4, resumable (Windows PowerShell): OLMo-3.1-32B-Instruct SFT and DPO at Q4_K_M,
# llama.cpp b12651 (CUDA 12.4 build) through the llama-cpp-python 0.3.38 bindings, partial GPU offload.
# Requirements: $env:LLAMA_CPP_LIB_PATH = folder with llama.dll / ggml-base.dll (and CUDA runtime) of b12651;
# llama_cpp (0.3.38 Python package) importable; numpy, scipy.
# Models: static Q4_K_M from mradermacher (same pipeline for both stages), SHA-256 fixed in the preregistration.
$ErrorActionPreference = "Stop"
Set-Location $PSScriptRoot
$W  = if ($env:E5_WORK) { $env:E5_WORK } else { "$HOME\e5work" }
$NGL = if ($env:E5_NGL) { [int]$env:E5_NGL } else { 40 }
$TH = if ($env:E5_THREADS) { [int]$env:E5_THREADS } else { 16 }
$R = "..\..\results\E5\enmienda4"; New-Item -ItemType Directory -Force $R | Out-Null
$SHA = @{
  sft = "c0b062ef33e207fddfa5a4cce7d57db152c21f602135b8fe65174cee3651b1f3"
  dpo = "688d2d584f6e663ae7d80cad7b390f15c46d93f4a380c64f0709a0c85bf945b7"
}
foreach ($s in "sft", "dpo") {
  $M = "$W\models\olmo-$s-Q4_K_M.gguf"; $D = "$R\olmo_$s"; New-Item -ItemType Directory -Force $D | Out-Null
  if (-not (Test-Path "$D\sha_ok")) {
    $h = (Get-FileHash $M -Algorithm SHA256).Hash.ToLower()
    if ($h -ne $SHA[$s]) { throw "SHA-256 of $M is $h, expected $($SHA[$s])" }
    "$h  olmo-$s-Q4_K_M.gguf" | Add-Content "$R\olmo_sha256.txt"; New-Item "$D\sha_ok" | Out-Null
  }
  $env:E5_CACHE = "$W\acts_olmo_${s}_q4.npz"
  python e5.py extract --model $M --tmpl chatml --threads $TH --ngl $NGL
  foreach ($a in 2, 4) {
    $Da = "$R\olmo_${s}_a$a"; New-Item -ItemType Directory -Force $Da | Out-Null
    if (-not (Test-Path "$Da\done")) {
      python e5.py main --model $M --tmpl chatml --light --layer 21 --alpha $a --threads $TH --ngl $NGL --out "$Da\trials.jsonl"
      New-Item "$Da\done" | Out-Null
    }
  }
  if (-not (Test-Path "$D\locate_done")) {
    python e5.py locate --model $M --tmpl chatml --layer 21 --alphas 2 4 --threads $TH --ngl $NGL --out "$D\locate.jsonl"
    New-Item "$D\locate_done" | Out-Null
  }
}
cmd /c "python analyze2.py h4 $R > $R\summary.json"
Get-Content "$R\summary.json"; "DONE"
