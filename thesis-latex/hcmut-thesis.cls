\NeedsTeXFormat{LaTeX2e}
\ProvidesClass{hcmut-thesis}[2026/12/16 HCMUT English thesis]
\LoadClass[12pt,a4paper,oneside]{report}
\IfFileExists{fix-cm.sty}{\RequirePackage{fix-cm}}{}
\RequirePackage{fontspec}
\setmainfont{Times New Roman}
\setsansfont{Arial}
\setmonofont[Scale=MatchLowercase]{Consolas}
\RequirePackage[left=30mm,right=20mm,top=20mm,bottom=20mm,headheight=16pt,headsep=5mm,footskip=11mm]{geometry}
\RequirePackage{setspace,graphicx,booktabs,array,tabularx,longtable,amsmath,amssymb,caption,fancyhdr,titlesec}
\RequirePackage{tikz}
\usetikzlibrary{arrows.meta,positioning,calc}
\newcounter{missionpage}
\newcommand{\signedmission}{%
  \clearpage
  \phantomsection\addcontentsline{toc}{chapter}{Phase 1 project assignment}
  \setcounter{missionpage}{1}
  \loop
  \thispagestyle{empty}
  \noindent\begin{tikzpicture}[remember picture,overlay]
    \node[inner sep=0] at (current page.center)
    {\includegraphics[width=\paperwidth,height=\paperheight,keepaspectratio,page=\arabic{missionpage}]{signed-mission.pdf}};
  \end{tikzpicture}\par\clearpage
  \ifnum\value{missionpage}<\XeTeXpdfpagecount "signed-mission.pdf" \relax
  \stepcounter{missionpage}
  \repeat
}
\RequirePackage[unicode,colorlinks=true,linkcolor=ink,citecolor=sea,urlcolor=sea,bookmarksnumbered=true]{hyperref}
\definecolor{ink}{HTML}{102D54}
\definecolor{sea}{HTML}{006578}
\definecolor{mist}{HTML}{EDF4FA}
\definecolor{rust}{HTML}{98412D}
\onehalfspacing
\raggedbottom
\setlength{\parindent}{0pt}
\setlength{\parskip}{5pt plus 1pt}
\setlength{\emergencystretch}{2em}
\widowpenalty=8000
\clubpenalty=8000
\pagestyle{fancy}
\fancyhf{}
\fancyhead[L]{\small\color{ink}HCMUT\quad\textbar\quad Computer Science and Engineering}
\fancyhead[R]{\small\color{ink}Hospital network security}
\fancyfoot[C]{\thepage}
\renewcommand{\headrulewidth}{.35pt}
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
\renewcommand{\bibname}{References}
\setcounter{tocdepth}{1}
\setcounter{secnumdepth}{2}
