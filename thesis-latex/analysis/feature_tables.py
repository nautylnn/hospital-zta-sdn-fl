"""Render the supplied Phase1_AI_Report.md appendix as an editable TeX inventory."""
from pathlib import Path
import sys,re
s=Path(sys.argv[1]).read_text(encoding="utf-8-sig").split("## Appendix A:")[-1]
rows=[r.split("|") for r in s.splitlines() if r.startswith("| **")]
assert len(rows)==24
names=[
("Target","Labels"),("Exclude","Identity and order"),("Exclude","Content and text"),("Exclude","Constants"),
("Exclude","Redundant exports"),("Retain","Transport flags and length"),("Port","Service context"),
("Offline","Protocol numerics"),("Offline","Categorical fields"),
("Target","Label"),("Exclude","Constants"),("Exclude","Duplicate exports"),("Retain","Volume and size"),
("Retain","Arrival intervals"),("Retain","Flag counters"),("Port","Destination"),
("Offline","Parser state"),("Target","Labels"),("Exclude","Identity"),("Exclude","Sparse or specific"),
("Retain","Direction and volume"),("Port","Destination"),("Retain","State and protocol"),("Offline","Service fields")]
intro=r"""
\chapter{Feature audit and extraction checks}\label{app:audit}
The inventory below reorganizes Appendix A of the team's AI report \cite{phase}. Counts refer to raw input columns. Derived indicators and expanded categories are described separately. A slash in a grouped CIC name represents the alternatives given by that export. The names are an audit aid. A training program should use the exact column manifest from its fitted pipeline.

\point{Target} Labels are used to define outcomes only. \textbf{Exclude} removes a group before modeling. \textbf{Offline} identifies candidates for the cleaned full representation, subject to training-fold filters. \textbf{Port} is retained only when testing the role of service ports or using the full representation. \textbf{Retain} marks a group that contributes to the restricted port-free input.
"""
notes=[
r"""The eight transport fields contribute to the eleven-field port-free representation together with three protocol indicators. Two service fields bring the restricted width to thirteen. The full width after transformation is 46. Treating every categorical input as one numeric column would give a different total.

\point{Extraction check.} Compare derived protocol flags with decoded transport headers before discarding checksums. After canonicalizing text, tabulate the original string forms by class on a training sample. A difference in missing-value notation must not survive as a class indicator.""",
r"""The retained transport groups contribute $26+14+7=47$ fields. The destination port raises the restricted count to 48. Twelve offline fields and two derived missingness indicators give the reported full width of 62. Missingness indicators are derived values and are excluded from the count of 79 raw fields.

\point{Extraction check.} For a known connection, recompute the inter-arrival mean from ordered timestamps and compare it with the forward and backward series separately. Inspect zero duration before forming rates. Duplicate exports and constant flags should be checked again if the exporter version changes.""",
r"""Seven directional quantities and fifteen encoded columns from protocol and connection state produce 22 port-free inputs. The destination port brings the total to 23. The network export contains 44 raw fields and the cleaned offline representation contains 46 transformed fields.

\point{Extraction check.} Distinguish payload bytes from IP-level bytes by comparing a short connection with a known packet count. A sample with empty payload can still have positive IP byte counts. The integration contract uses the latter. Its six or ten fields cannot be substituted directly for this benchmark's 22-field representation."""]
out=[intro]
for k,(title,lo,hi,total) in enumerate([('Edge-IIoTset',0,9,63),('CICIDS2017',9,17,79),(r'TON\_IoT',17,24,44)]):
    out.append(r'\section{'+title+r'}'+'\n'+r"""\begingroup\singlespacing
\setlength{\tabcolsep}{4pt}\renewcommand{\arraystretch}{1.18}
\begin{longtable}{@{}L{3.2cm}rL{11.2cm}@{}}
\caption{"""+title+r""" raw fields grouped by modeling decision}\\
\toprule\textbf{Disposition}&\textbf{N}&\textbf{Raw fields or grouped export names}\\\midrule\endfirsthead
\toprule\textbf{Disposition}&\textbf{N}&\textbf{Raw fields or grouped export names}\\\midrule\endhead
\bottomrule\endfoot""")
    n=0
    for j in range(lo,hi):
        row=rows[j]
        num=int(row[2].strip().split()[0])
        n+=num
        clean=row[3].strip().split(" plus ")[0].split(" — ")[0].replace(chr(96),"")
        disp,family=names[j]
        clean=clean.replace("_",r"\_").replace("/",r"/\allowbreak{}").replace(".",r".\allowbreak{}")
        out.append(r"\textbf{"+disp+r"}\newline "+family+" & "+str(num)+" & "+clean+r"\\[4pt]")
    assert n==total
    out.append(r"""\midrule\textbf{Total}&\textbf{"""+str(n)+r"""}&Raw columns before recoding.\\
\end{longtable}\endgroup""")
    out.append(notes[k])
out.append(r'''
\section{Acceptance of a new feature export}
Two checks should precede an attempt to reuse a model with a new parser. First, construct a named record with unequal counters in the two directions. Reverse the endpoints and confirm that the directed field pairs exchange positions consistently. Counters for aggregate duration should remain invariant under this check, given the same flow boundaries.

Second, preserve an explicit missing-value mask while preparing the audit. A missing duration, a zero duration measured at limited resolution and a record with no packets are distinct source conditions. The integration model can map several of them to the same transformed input. Once that happens the classifier cannot recover their original semantics.

\point{Required record.} Save the exporter version, time unit, direction rule, timeout values, byte definition and the exact ordered list of output columns. Include one representative example of each accepted condition and the expected rejection reason for incomplete observations. A matching column count alone is insufficient to approve a schema.
''')
path=Path(__file__).resolve().parents[1]/'appendices'/'audit.tex'
path.parent.mkdir(exist_ok=True)
path.write_text('\n'.join(out)+'\n',encoding='utf8')
