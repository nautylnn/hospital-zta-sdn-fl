# HCMUT graduation project, Phase 1

The English manuscript is in `main.tex`. The review copy is `main.pdf`. Start with [REVIEW_VI.md](REVIEW_VI.md) for the evidence status, pending confirmations and page guide. The case study is a hospital network. The registered Vietnamese title is in the draft assignment.

## Rebuild the report

Run the following in the directory containing this README with XeLaTeX, BibTeX, IEEEtran, TikZ, Times New Roman, Arial and Consolas available. Use a local working copy for changes. No Python or training files are required to compile.

```powershell
xelatex -halt-on-error -interaction=nonstopmode main.tex
bibtex main
xelatex -halt-on-error -interaction=nonstopmode main.tex
xelatex -halt-on-error -interaction=nonstopmode main.tex
```

Repeat XeLaTeX after a page-number change if the log requests another pass. Keep both bibliography databases. Use XeLaTeX for Vietnamese Unicode, font selection and the optional signed form. Place a scan named `signed-mission.pdf` next to `main.tex` to replace the draft assignment automatically. Verify every inserted page before distributing a signed copy. Keep private signature scans out of any public repository.

- `metadata.tex` contains the cover fields. Check names and IDs in the cover, assignment, declaration and contributions together.
- The five main chapter inputs follow Section 7 of the proposal. Historical filenames are retained. The file ch6_conclusion.tex now contains the planning notes included only by Appendix F. Files such as `zta_analysis.tex`, `sdn_analysis.tex`, `ambiguity.tex`, `verification.tex` and `dataset_extension.tex` are included at their respective discussion points.
- `appendices/` contains the source-field inventory, reproducibility record, deployment tests prospective transfer study, exploratory pilot (E) and future experiments (F).
- `graphics/` contains the university logo and 24 cited vector PDF figures. See [the figure atlas](figure-atlas.pdf) and [the evidence guide](evidence/REVIEW_EVIDENCE_VI.md). Regenerate the individual figures with `python graphics/draw_figures.py` on Windows using ReportLab 4.4.10, Arial and Consolas. The program uses frozen counts, report tables and analysis outputs. Keep the PDF figures when compiling. Run python graphics/draw_phase1.py to regenerate the five Phase 1 plates. After compilation, run python graphics/build_atlas.py with pypdf installed to refresh the atlas. Only figures in the manuscript are included.
- `analysis/pipeline_note.tex` is a manuscript input. Keep it when copying the source tree.

## Reproduce the additional checks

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

## Evidence versions

The campus repository at a870d74, the separate integration checkout at be0cea1, the internal AI report and the archived run integrated-20261214 are different evidence sources. The benchmark tables are attributed to the team report. The independent verification recomputes decisions from exported models without retraining. The new data sources in Appendices D and F are proposals.

The Phase 1 gateway source review uses 4da5cd7. Section 4.1 documents the selection of EVE-NG to replace the emulator in the initial proposal. Both campus and access topologies use EVE-NG. Runtime verification of selective access revocation remains open. See Table 5.8. The FedAvg pilot and manual response are supplementary evidence.
