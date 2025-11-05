#!/usr/bin/env bash

BRANCH="$1"
PRIVATE_TOKEN="$2"

GITLAB_URL="https://gitlab.com/api/v4"
PROJECT_ID="63035642"
SOURCE_BRANCH="develop"

PAYLOAD=$(jq -n --arg branch "$BRANCH" --arg ref "$SOURCE_BRANCH" '{branch: $branch, ref: $ref}')

curl --request POST \
     --header "PRIVATE-TOKEN: $PRIVATE_TOKEN" \
     --header "Content-Type: application/json" \
     --data "$PAYLOAD" \
     "$GITLAB_URL/projects/$PROJECT_ID/repository/branches"
