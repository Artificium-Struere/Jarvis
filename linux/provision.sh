#!/usr/bin/env bash
# Runs once at image build time, as root, inside Debian.
# Installs the tools Claude Code needs to build and test abilities, and
# creates the unprivileged "jarvis" user it works as.
set -euo pipefail

BOX_VERSION="${1:-dev}"

apt-get update
apt-get install -y --no-install-recommends \
  ca-certificates curl wget git openssh-client \
  python3 python3-venv python3-pip python3-dev \
  build-essential pkg-config \
  jq ripgrep less nano unzip zip xz-utils procps file \
  sudo locales tzdata
apt-get clean
rm -rf /var/lib/apt/lists/*

# The worker. Passwordless sudo: everything inside the box is disposable,
# and the seal (see /etc/wsl.conf) is what protects Windows.
useradd --create-home --shell /bin/bash --uid 1000 jarvis
echo 'jarvis ALL=(ALL) NOPASSWD:ALL' > /etc/sudoers.d/jarvis
chmod 0440 /etc/sudoers.d/jarvis

mkdir -p /home/jarvis/work /home/jarvis/abilities
echo "$BOX_VERSION" > /etc/jarvis-box-version
