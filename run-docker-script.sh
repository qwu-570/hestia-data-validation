#!/bin/sh
docker build -t hestia-data-validation:script .

docker run --rm \
  --name hestia-data-validation-script \
  --env-file .env \
  -v ${PWD}:/app \
  hestia-data-validation:script "$@"
