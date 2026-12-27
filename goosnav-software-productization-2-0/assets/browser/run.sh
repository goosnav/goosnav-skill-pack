#!/bin/sh
# A direct route on both macOS and Linux. No Terminal interaction.
set -eu
case $0 in
    */*) folder=${0%/*} ;;
    *) folder=. ;;
esac
CDPATH= cd -P -- "${folder:-/}"
if [ -s ./Open.html ]; then
    case $(uname -s) in
        Darwin) open "$PWD/Open.html" && exit 0 ;;
        Linux) xdg-open "$PWD/Open.html" && exit 0 ;;
    esac
fi
printf '%s\n' 'Extract the full download and open Open.html in your browser.' >&2
exit 1
