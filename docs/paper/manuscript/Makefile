LATEXMK ?= latexmk
MAIN ?= main

.PHONY: all watch clean distclean arxiv

all:
	$(LATEXMK) -pdf -interaction=nonstopmode -halt-on-error $(MAIN).tex

watch:
	$(LATEXMK) -pdf -pvc -interaction=nonstopmode $(MAIN).tex

clean:
	$(LATEXMK) -c $(MAIN).tex

distclean:
	$(LATEXMK) -C $(MAIN).tex

arxiv:
	latexpand $(MAIN).tex > $(MAIN)-arxiv.tex
	@echo "Created $(MAIN)-arxiv.tex; include $(MAIN).bbl or run bibtex."
