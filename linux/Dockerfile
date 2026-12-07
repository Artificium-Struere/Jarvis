# JARVIS's Debian box (epic E7).
#
# This is the recipe. GitHub Actions builds it, exports the filesystem as
# jarvis-box.tar.gz and publishes it as a GitHub Release. On Kev's PC,
# linux/box.py imports that file as a sealed WSL2 distro named "jarvis".
#
# Build locally:   docker build -t jarvis-box linux/
FROM debian:trixie

ARG BOX_VERSION=dev
ENV DEBIAN_FRONTEND=noninteractive LANG=C.UTF-8

COPY provision.sh /tmp/provision.sh
RUN bash /tmp/provision.sh "$BOX_VERSION" && rm /tmp/provision.sh

COPY rootfs/etc/ /etc/
COPY --chown=jarvis:jarvis rootfs/home/jarvis/ /home/jarvis/

# Claude Code is installed as the jarvis user, never as root: bypass
# permissions refuses to run as root, and the box keeps it that way.
USER jarvis
WORKDIR /home/jarvis
RUN bash -o pipefail -c "curl -fsSL https://claude.ai/install.sh | bash" \
 && /home/jarvis/.local/bin/claude --version

USER root
RUN chown -R jarvis:jarvis /home/jarvis
