#!/bin/bash

set -o pipefail

if [[ $# -ne 1 ]]; then
    echo "Usage: $0 <day>" >&2
    exit 1
fi

printf -v day_dir "day_%02d" $1

if [ -d "$day_dir" ]; then
    echo "Directory $day_dir already exists." >&2
    exit 1
fi

mkdir $day_dir
cp template/* $day_dir/

echo "Created $day_dir directory."
