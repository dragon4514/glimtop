#!/usr/bin/env bash
# Glimtop installer for Debian and Ubuntu. Keep all work inside the function
# so a truncated download cannot execute a partially received installer.
main() (
  set -euo pipefail
  export LC_ALL=C
  fail() { printf 'Glimtop: %s\n' "$*" >&2; exit 1; }
  [[ $(uname -s) == Linux && -r /etc/os-release ]] || fail 'Linux with APT is required.'
  local distro
  distro=$( . /etc/os-release; printf '%s %s' "${ID:-}" "${ID_LIKE:-}" )
  case " $distro " in
    *' debian '*|*' ubuntu '*) ;;
    *) fail 'Use the Debian/Ubuntu installer only on Debian-based systems.' ;;
  esac
  for cmd in apt-get dpkg dpkg-query curl sha256sum install mktemp cmp; do
    command -v "$cmd" >/dev/null || fail "Missing command: $cmd"
  done
  local arch libc
  arch=$(dpkg --print-architecture)
  case "$arch" in
    amd64|arm64) ;;
    *) fail "Unsupported architecture: $arch (requires amd64 or arm64)." ;;
  esac
  libc=$(dpkg-query -W -f='${Version}' "libc6:$arch") || fail 'Cannot identify glibc.'
  dpkg --compare-versions "$libc" ge 2.31 || fail 'glibc 2.31 or newer is required.'
  local -a admin=()
  if (( EUID != 0 )); then
    command -v sudo >/dev/null || fail 'Run as root or install sudo.'
    admin=(sudo)
  fi
  local base=https://dragon4514.github.io/glimtop
  local key=/etc/apt/keyrings/glimtop.gpg
  local src=/etc/apt/sources.list.d/glimtop.list
  local digest=deeb15d4efd399abb7fe0a9d4945e1e58f2a3e840de704ddaa6f7c586c8fb0fe
  local tmp
  tmp=$(mktemp -d)
  trap 'rm -rf -- "$tmp"' EXIT
  printf 'Glimtop | %s | %s\n' "$distro" "$arch"
  printf 'deb [arch=%s signed-by=%s] %s/ stable main\n' "$arch" "$key" "$base" > "$tmp/source"
  if [[ -s "$src" ]] && ! cmp -s "$tmp/source" "$src" &&
     ! cmp -s <(printf 'deb [signed-by=%s] %s/ stable main\n' "$key" "$base") "$src"; then
    fail "Existing custom source left unchanged. Review $src first."
  fi
  curl -qfsSL --proto '=https' --max-time 60 --retry 2 "$base/glimtop.gpg" -o "$tmp/key"
  printf '%s  %s\n' "$digest" "$tmp/key" | sha256sum --check --status || fail 'Signing key checksum mismatch.'
  printf 'Verified Glimtop key. Configuring %s\n' "$src"
  if (( EUID != 0 )); then sudo -v; fi
  "${admin[@]}" install -d -m 0755 /etc/apt/keyrings
  "${admin[@]}" install -m 0644 "$tmp/key" "$key"
  "${admin[@]}" install -m 0644 "$tmp/source" "$src"
  local -a apt=(apt-get -o "Dir::Etc::sourcelist=$src" -o Dir::Etc::sourceparts=- -o APT::Get::List-Cleanup=0 -o Acquire::Retries=2)
  "${admin[@]}" "${apt[@]}" -o APT::Update::Error-Mode=any update </dev/null
  "${admin[@]}" "${apt[@]}" install -y --no-remove --no-install-recommends glimtop </dev/null
  dpkg-query -W -f='Installed: ${Package} ${Version}\n' glimtop
  printf 'Start with: glimtop\n'
)
main
