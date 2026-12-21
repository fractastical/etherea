# Build the paper. Needs Python 3 with matplotlib, and TeX Live with latexmk.
.PHONY: all data pdf founders clean

all: pdf

data:
	python3 analysis.py

pdf: data
	latexmk -pdf -interaction=nonstopmode -halt-on-error paper.tex

founders:
	latexmk -pdf -interaction=nonstopmode -halt-on-error founders.tex

clean:
	latexmk -C paper.tex
	latexmk -C founders.tex
	rm -f paper.bbl founders.bbl
