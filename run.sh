#!/usr/bin/env bash

run() { echo "> $@"; echo ""; eval $@; exit $?; }

case $1 in

	build)
		run "python src/main.py ${@:2}";
		;;

	serve)
		run "cd public && python -m http.server 8888";
		;;

	test)
		run "python -m unittest discover -s tests";
		;;

	*)
		echo "Unknown command: $1";
		exit 1;
		;;

esac
