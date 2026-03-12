FROM mcr.microsoft.com/devcontainers/base:ubuntu

RUN apt-get update && export DEBIAN_FRONTEND=noninteractive \
    && apt-get install -y --no-install-recommends \
        curl \
        git \
        ca-certificates \
        build-essential \
        python3.11 \
        python3.11-venv \
        python3-pip \
        fish \
        nodejs \
        npm \
    && rm -rf /var/lib/apt/lists/*

RUN update-alternatives --install /usr/bin/python python /usr/bin/python3.11 2

RUN npm install -g yarn

RUN chsh -s /usr/bin/fish vscode

USER vscode

WORKDIR /workspace

