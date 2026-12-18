\NeedsTeXFormat{LaTeX2e}
\ProvidesClass{hcmut-thesis}[2026/12/16 HCMUT English thesis]
\LoadClass[12pt,a4paper,oneside]{report}
\IfFileExists{fix-cm.sty}{\RequirePackage{fix-cm}}{}
\RequirePackage{fontspec}
\setmainfont{Times New Roman}
\setsansfont{Times New Roman}
\setmonofont{Times New Roman}
\RequirePackage[left=30mm,right=20mm,top=20mm,bottom=20mm,headheight=16pt,headsep=5mm,footskip=11mm]{geometry}
\RequirePackage{setspace,graphicx,booktabs,array,tabularx,longtable,amsmath,amssymb,caption,titlesec}
\RequirePackage{tikz}
\RequirePackage{cite}
\renewcommand{\citepunct}{],\ [}
\renewcommand{\citedash}{]--[}
\usetikzlibrary{arrows.meta,positioning,calc}
\RequirePackage[unicode,hidelinks,bookmarksnumbered=true]{hyperref}
\definecolor{ink}{gray}{0}
\definecolor{sea}{gray}{0}
\definecolor{mist}{gray}{.95}
\definecolor{rust}{gray}{0}
\onehalfspacing
\raggedbottom
\setlength{\parindent}{0pt}
\setlength{\parskip}{5pt plus 1pt}
\setlength{\emergencystretch}{2em}
\widowpenalty=8000
\clubpenalty=8000
\pagestyle{plain}
\titleformat{\chapter}[display]{\color{ink}\bfseries\raggedright\linespread{1.05}\selectfont}{\large\color{sea}\MakeUppercase{\@chapapp}\enspace\thechapter}{5pt}{\huge}[\vspace{4pt}\titlerule]
\titlespacing*{\chapter}{0pt}{0pt}{17pt}
\titleformat{\section}{\color{ink}\bfseries\Large}{\thesection}{.7em}{}
\titleformat{\subsection}{\color{sea}\bfseries\large}{\thesubsection}{.7em}{}
\titlespacing*{\section}{0pt}{14pt plus 2pt}{5pt}
\titlespacing*{\subsection}{0pt}{10pt}{3pt}
\captionsetup{font={normalsize,stretch=1.05},labelfont={bf,color=ink},skip=7pt}
\newcolumntype{Y}{>{\raggedright\arraybackslash}X}
\newcolumntype{L}[1]{>{\raggedright\arraybackslash}p{#1}}
\newcommand{\front}[1]{\chapter*{#1}\phantomsection\addcontentsline{toc}{chapter}{#1}}



\newcommand{\src}[1]{\textit{#1}}
\newcommand{\pname}[1]{\texttt{\detokenize{#1}}}
\newcommand{\point}[1]{\textbf{\color{ink}#1}\enspace}
\newcommand{\figstart}{\begin{figure}[!htbp]\centering\singlespacing\begin{tikzpicture}[x=1cm,y=1cm,box/.style={draw=ink,rounded corners=2pt,fill=mist,text=ink,minimum height=1.3cm,text width=4.2cm,align=center,inner sep=4pt},emphbox/.style={box,fill=sea!9,draw=sea},arr/.style={-{Stealth[length=2mm]},thick,draw=sea}]}
\newcommand{\figend}[2]{\end{tikzpicture}\caption{#1}\label{#2}\end{figure}}
\newcommand{\evidencebox}[2]{%
  \begin{center}
  \begin{tikzpicture}
    \node[draw=ink,dashed,line width=0.8pt,rounded corners=3pt,fill=mist,
          text width=0.92\linewidth,inner sep=10pt,align=center] {%
      {\bfseries\color{ink}[PLACEHOLDER: INSERT VERIFICATION SCREENSHOT]}\\[4pt]
      {\small\bfseries #1}\\[4pt]
      {\footnotesize\normalfont #2}%
    };
  \end{tikzpicture}
  \end{center}
}
\renewcommand{\bibname}{References}
\setcounter{tocdepth}{2}
\setcounter{secnumdepth}{2}
