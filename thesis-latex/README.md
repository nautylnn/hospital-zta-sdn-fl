# HCMUT Specialized Project · Phase 1

The English [report](main.pdf) follows the six-chapter IDS/IPS outline. The [review guide](REVIEW_VI.md) maps the evidence and the [figure atlas](figure-atlas.pdf) contains the 18 numbered figures in manuscript order.

## Rebuild

Use XeLaTeX, BibTeX, IEEEtran, the cite package, TikZ and Times New Roman from this directory. The graphics and tables are included. No training run is required.

```powershell
xelatex -halt-on-error -interaction=nonstopmode main.tex
bibtex main
xelatex -halt-on-error -interaction=nonstopmode main.tex
xelatex -halt-on-error -interaction=nonstopmode main.tex
```

Repeat XeLaTeX if references change. Check the final log. The IEEE bibliography includes journal articles, conference papers and a book. Appendix B records project evidence separately. Both `references.bib` and `evidence.bib` are required.

- `metadata.tex` contains the report type, title, major, supervisor, committee and defence month. The cover and signature fields are in `frontmatter/`. The build omits the thesis assignment and uses one English abstract.
- `main.tex` fixes the reading order. Files named `ch1` through `ch6` under `chapters/` include supporting analyses. Keep `analysis/pipeline_note.tex` in the source tree.
- Appendices A and B record inputs and provenance. C and D define acceptance tests and dataset extensions. E contains the software pilot. F proposes future experiments.
- To regenerate the figures on Windows, run `python graphics/draw_figures.py` and `python graphics/draw_phase1.py` with ReportLab, Arial and Consolas. Compile the report, then run `python graphics/build_atlas.py` with pypdf. The atlas uses the final list of figures.

## Evidence versions

The hospital design and clinical gateway were reviewed at `f83e93d`. Historical design evidence at `a870d74`, the integration checkout at `be0cea1`, the archived run `integrated-20261214` and the team’s `Phase1_AI_Report.md` have separate provenance. See [evidence notes](evidence/REVIEW_EVIDENCE_VI.md). Phase 1 evaluates centralized models from the team AI report. The separate integration PoC is excluded from AI results. Federated implementation and evaluation are planned for Phase 2.

## Optional PoC and application checks

The exported model checks below are for reference only. They do not contribute to Phase 1 performance tables.

These checks need external inputs. The manuscript package contains aggregate results and analysis programs, with no raw captures, trained models, production credentials or live control access. Use the trusted, reviewed integration checkout at be0cea1. The application and scoring checks load its Python modules. The forwarding check extracts the helper's plan builders. Inspect any changed code before running it.

Use CPython 3.12 in an isolated environment with the dependencies in `analysis/requirements.txt`. In PowerShell, with the review directory as the current location, set the two paths to the archived run and integration checkout.

```powershell
$run = 'D:\HospitalLab\runs\integrated-20261214'
$implementation = 'D:\HCMUT\Year 4 Semester 1\DATN - Phase 1\Iac_Pipeline\hospital-integrated'
python -B analysis/recheck.py $run
python -B analysis/ambiguity.py $run
python -B analysis/score_profile.py $run $implementation
python -B analysis/check_portal.py $implementation
python -B analysis/check_policy.py $implementation
```

Compare standard output with each matching JSON file. A timing distribution varies between measurements. Do not overwrite the archived profile when repeating the test. The portal test uses temporary lab credentials, a temporary database and a simulated sink. No switch is configured. The policy interpreter evaluates candidate additions in isolation and does not execute a network command.

The one-time conversion utility `analysis/feature_tables.py` writes `appendices/audit.tex` from the matching internal `Phase1_AI_Report.md` appendix. It is unnecessary for building or reviewing the frozen report. Run it only in a separate copy if regenerating the inventory.
