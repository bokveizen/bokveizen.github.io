.PHONY: build check cv serve browser
build:
	python3 build.py
	python3 records.py
check: build
	python3 check.py
cv: check
	$(MAKE) -C files/CV
serve: check
	python3 -m http.server 8765 --bind 127.0.0.1
browser:
	node browser.cjs
