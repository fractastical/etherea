# Build the paper. Needs Python 3 with matplotlib, and TeX Live with latexmk.
.PHONY: all data pdf clean

all: pdf

data:
	python3 analysis.py

pdf: data
	latexmk -pdf -interaction=nonstopmode -halt-on-error paper.tex

clean:
	latexmk -C paper.tex
	rm -f paper.bbl
