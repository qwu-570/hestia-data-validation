#!/bin/sh
docker build -t hestia-data-validation:test -f tests/Dockerfile .

docker run --rm \
  --env-file .env \
  -v ${PWD}/coverage:/app/coverage \
  -v ${PWD}/hestia_earth:/app/hestia_earth \
  -v ${PWD}/tests:/app/tests \
  hestia-data-validation:test "$@"
