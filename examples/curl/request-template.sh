#!/usr/bin/env sh
set -eu
: "${ORBISTATS_BASE_URL:?Set the verified API base URL}"
: "${ORBISTATS_API_KEY:?Set your secret key}"
: "${ORBISTATS_AUTH_HEADER_NAME:?Set the exact header name required by this endpoint}"
: "${VERIFIED_RELATIVE_PATH:?Set a route copied from the official contract}"

case "$VERIFIED_RELATIVE_PATH" in
  http://*|https://*|../*) echo "Use a relative verified route" >&2; exit 2 ;;
esac

curl --fail-with-body --silent --show-error \
  --header "${ORBISTATS_AUTH_HEADER_NAME}: ${ORBISTATS_API_KEY}" \
  "${ORBISTATS_BASE_URL%/}/${VERIFIED_RELATIVE_PATH#/}"
