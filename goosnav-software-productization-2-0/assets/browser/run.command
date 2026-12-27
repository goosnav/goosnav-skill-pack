#!/bin/sh
set -eu
case $0 in
    */*) folder=${0%/*} ;;
    *) folder=. ;;
esac
exec /bin/sh "$folder/run.sh"
