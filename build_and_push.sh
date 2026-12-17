#!/usr/bin/env bash
set -euo pipefail

DOCKER_USER="4techcameroun"
IMAGE_NAME="data-apps"
TAG="MRV1"
IMAGE="${DOCKER_USER}/${IMAGE_NAME}:${TAG}"

echo "Building ${IMAGE} ..."
docker build -t "${IMAGE}" .

echo "Logging in to Docker Hub if needed ..."
docker login

echo "Pushing ${IMAGE} ..."
docker push "${IMAGE}"

echo "Finished. Published image: ${IMAGE}"
