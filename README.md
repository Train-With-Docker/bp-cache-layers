# Docker Best Practices - Cache & Layers

Optimize a Dockerfile for better cache efficiency and fewer layers.

## The Challenge

The provided `Dockerfile.original` has several issues:

- **Too many layers**: ~12 separate RUN instructions instead of combined commands
- **Poor instruction ordering**: `COPY . .` before `pip install` breaks cache on every code change
- **Ghost layers**: `apt-get install` and `rm -rf` in separate RUN commands (cleanup doesn't reduce image size)
- **No `.dockerignore`**: Tests, docs, and unnecessary files are included in the image
- **Full base image**: Uses `python:3.13` instead of a slim variant

## Getting Started

Build the original (unoptimized) image:

```bash
docker build -f Dockerfile.original -t cache-demo:original .
```

Inspect the layers:

```bash
docker history cache-demo:original
```

## Goal

Create an optimized `Dockerfile` that:

1. Reduces layers from ~12 to ~6
2. Orders instructions for maximum cache efficiency
3. Combines related RUN commands
4. Uses a slim base image
5. Adds a proper `.dockerignore`

Build and compare:

```bash
docker build -t cache-demo:optimized .
docker history cache-demo:optimized
docker images cache-demo
```
