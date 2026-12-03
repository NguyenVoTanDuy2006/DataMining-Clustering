clear
mkdir -p .output
latexmk -pdf -interaction=nonstopmode -auxdir=.output -halt-on-error main.tex