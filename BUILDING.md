# Building the paper and proof notes

To edit the paper in Overleaf, upload `Tree-flow.tex` and the `figures/` directory, keeping the directory name. The notes compile separately from `Proof-notes.tex` alone. The bibliography is in `Tree-flow.tex`.

## Local build

Run `make` in the repository root with TeX Live, Latin Modern and `latexmk` installed. The PDFs go in `build/`. Use `make paper` or `make notes` to build just one. After checking both outputs, `make refresh` copies them to the top level of the repository.

If you prefer to run LaTeX directly, run `pdflatex -halt-on-error Tree-flow.tex` twice from the repository root. For the notes, substitute `Proof-notes.tex`. This writes to the PDFs in the repository root.

The paper uses the five PDFs in `figures/`. You only need Ipe to change the drawings.

## Figures

The Ipe drawings have separate layers for the tree or grid, paths, nodes and labels. All the labels are editable LaTeX objects.

| Figure | Files under `figures/` | Purpose |
| --- | --- | --- |
| 1 | `private.ipe`, `private.pdf` | The two extra edges shared by the copies of request $i$ |
| 2 | `star.ipe`, `star.pdf` | The colors blocked by $e$ and $f$ |
| 3 | `halves.ipe`, `halves.pdf` | The first edges $f,g$ of the two halves of $P$ |
| 4 | `example.ipe`, `example.pdf` | Changing a tentative color on $Q$ to make room for $P$ |
| 5 | `table.ipe`, `table.pdf` | The same six paths, with the two places for red circled in column $w$ |

After editing a drawing in Ipe, run the following to refresh the PDFs from the current Ipe files.

```sh
python3 draw.py --export
```

To recreate all the drawings and PDFs from the generator, run

```sh
python3 draw.py
```

The second command overwrites the Ipe sources. To rebuild only Figure 5, use `python3 draw.py table`. The option `--ipe` generates only Ipe files. You can pass one or more figure names with either option.

The generator uses Python 3.9 or later, Ipe’s `ipetoipe` and pdfLaTeX. It finds `ipetoipe` on the executable search path or inside the standard macOS Ipe application. You can set `IPETOIPE` to the full path of the executable. Ipe’s warning about the absence of Ipe markup in an exported PDF is expected. The markup is stored separately in the corresponding `.ipe` file.

## arXiv source

Only `Tree-flow.tex` and the five PDFs under `figures/` are needed. Keep the relative paths unchanged.
