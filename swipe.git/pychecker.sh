#!/usr/bin/env bash 

function pylintpep8()
{
    echo "pycodestyle $1"
    pycodestyle "$1"
    echo "pylint -E $1"
    #pylint -E "$1" && pylint "$1"
    # errors only
    pylint -E "$1" 
}

if [ $# -eq 0 ]; then
    while read -r P ; do
	pylintpep8 "$P"
    done < <((find . -type f -iname '*.py'))
    exit
else
    while [ -n "$1" ]; do
	pylintpep8 "$1"
	shift
    done
fi
