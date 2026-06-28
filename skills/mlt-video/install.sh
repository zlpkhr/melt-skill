#!/usr/bin/env bash
# install.sh — install runtime dependencies for the mlt-video skill.
#
# Installs:
#   - melt + libmlt (the renderer)
#   - ffmpeg (for ffprobe; clip probing)
#   - libxml2 (for xmllint; DTD validation)
#
# Detects platform and uses the appropriate package manager.
# Idempotent: skips packages already installed.

set -euo pipefail

log() { printf '[install] %s\n' "$*"; }
err() { printf '[install] error: %s\n' "$*" >&2; }

need() {
  if command -v "$1" >/dev/null 2>&1; then
    log "✓ $1 already installed ($(command -v "$1"))"
    return 0
  fi
  return 1
}

install_macos() {
  if ! command -v brew >/dev/null 2>&1; then
    err "Homebrew not found. Install from https://brew.sh and re-run."
    return 1
  fi
  need melt    || brew install mlt
  need ffprobe || brew install ffmpeg
  need xmllint || brew install libxml2
}

install_debian() {
  log "running: sudo apt update && sudo apt install -y melt libmlt-data ffmpeg libxml2-utils"
  sudo apt update
  sudo apt install -y melt libmlt-data ffmpeg libxml2-utils
}

install_fedora() {
  log "running: sudo dnf install -y mlt ffmpeg libxml2"
  sudo dnf install -y mlt ffmpeg libxml2
}

install_arch() {
  log "running: sudo pacman -Sy --needed mlt ffmpeg libxml2"
  sudo pacman -Sy --needed mlt ffmpeg libxml2
}

main() {
  local kernel
  kernel="$(uname -s)"
  case "$kernel" in
    Darwin)
      log "platform: macOS"
      install_macos
      ;;
    Linux)
      if [ -f /etc/os-release ]; then
        # shellcheck disable=SC1091
        . /etc/os-release
        case "${ID:-}" in
          debian|ubuntu|linuxmint|pop) install_debian ;;
          fedora|rhel|centos|rocky|alma) install_fedora ;;
          arch|manjaro) install_arch ;;
          *)
            err "unsupported Linux distro: $ID. Install melt + ffmpeg + libxml2 manually."
            exit 1
            ;;
        esac
      else
        err "/etc/os-release missing; can't detect distro"
        exit 1
      fi
      ;;
    *)
      err "unsupported OS: $kernel. Windows users: install Shotcut from https://shotcut.org which bundles melt.exe"
      exit 1
      ;;
  esac

  log "--- verification ---"
  if command -v melt >/dev/null 2>&1; then
    melt --version | head -1
    log "melt installed at $(command -v melt)"
  else
    err "melt did not install successfully"
    exit 1
  fi
  command -v ffprobe >/dev/null 2>&1 && ffprobe -version 2>&1 | head -1 || log "ffprobe not present (optional)"
  command -v xmllint >/dev/null 2>&1 && xmllint --version 2>&1 | head -1 || log "xmllint not present (optional)"

  log "--- quick test render ---"
  out="$(mktemp -t mlt_skill_install_test_XXXXXXXX).mp4"
  rm -f "$out"
  melt color:#1f3a5f out=29 -consumer avformat:"$out" vcodec=libx264 acodec=aac crf=23 2>&1 | tail -3
  if [ -f "$out" ] && [ "$(wc -c < "$out")" -gt 1000 ]; then
    log "✓ render succeeded: $(ls -lh "$out" | awk '{print $5}')"
    rm -f "$out"
  else
    err "render produced no output; melt install may be incomplete"
    exit 1
  fi

  log "all set. skill is ready to use."
}

main "$@"
