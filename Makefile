.PHONY: all paper notes refresh

all: paper notes

paper:
	latexmk -pdf -interaction=nonstopmode -halt-on-error -outdir=build Tree-flow.tex

notes:
	latexmk -pdf -interaction=nonstopmode -halt-on-error -outdir=build Proof-notes.tex

refresh: all
	cp build/Tree-flow.pdf build/Proof-notes.pdf .
