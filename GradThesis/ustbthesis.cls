\NeedsTeXFormat{LaTeX2e}
\ProvidesClass{ustbthesis}[2026/12/21 v0.3 北京科技大学硕士学位论文模板]

% macOS 上按文件加载用户已安装的宋体、黑体，避免依赖旧版 STHeiti；Windows/Linux 自动回退系统字体。
\newif\ifustbMacFonts
\IfFileExists{\string~/Library/Fonts/SimSun.ttc}{%
  \IfFileExists{\string~/Library/Fonts/SimHei.ttf}{\ustbMacFontstrue}{}%
}{}
\ifustbMacFonts
  \PassOptionsToClass{fontset=none}{ctexbook}
\fi
\LoadClass[zihao=-4,a4paper,oneside]{ctexbook}
\RequirePackage{calc,etoolbox,expl3,xparse}

\RequirePackage[x11names,svgnames,table]{xcolor}
\ProvideDocumentCommand{\sanhao}{}{\fontsize{16pt}{24pt}\selectfont}
\ProvideDocumentCommand{\erhao}{}{\fontsize{22pt}{33pt}\selectfont}
\ProvideDocumentCommand{\chuhao}{}{\fontsize{42pt}{80pt}\selectfont}

% 镜像版心宽 14 cm。页码位置与 Word 原生导出对齐（bottom=2.02cm, includefoot -> 页码上缘约 778.4 bp），同时留出 19 bp 末行间距。
\RequirePackage[left=3cm,right=3cm,top=3cm,bottom=2.02cm,bindingoffset=1cm,
  headheight=13pt,headsep=27.4bp,includefoot,footskip=19bp]{geometry}
\RequirePackage{graphicx}
\RequirePackage[multidot,filenameencoding=utf8,space]{grffile}
\RequirePackage{xeCJKfntef}
\newcommand{\wideunderline}[2][2em]{%
  \underline{\makebox[\ifdim\width>#1\width\else#1\fi]{#2}}%
}

\defaultfontfeatures{Mapping=tex-text}
\renewcommand{\CJKglue}{\hskip 1pt plus 3pt minus 0.6pt}
\RequirePackage{setspace}

\setlength{\parindent}{2em}
\setlength{\parskip}{1.55bp plus .1ex minus .1ex}
\clubpenalty=10000
\widowpenalty=10000
\xeCJKsetup{CJKmath=true}
\ifustbMacFonts
  \setCJKmainfont{SimSun.ttc}[Path=\string~/Library/Fonts/,FontIndex=0,AutoFakeBold=2.5]
  \setCJKmonofont{SimSun.ttc}[Path=\string~/Library/Fonts/,FontIndex=0]
  \setCJKfamilyfont{zhsong}{SimSun.ttc}[Path=\string~/Library/Fonts/,FontIndex=0,AutoFakeBold=2.5]
  \setCJKfamilyfont{zhhei}{SimHei.ttf}[Path=\string~/Library/Fonts/,BoldFont={SimHei.ttf}]
  \providecommand{\songti}{\CJKfamily{zhsong}}
  \providecommand{\heiti}{\CJKfamily{zhhei}}
\else
  \setCJKmainfont{SimSun}[AutoFakeBold=2.5]
\fi

\IfFileExists{/System/Library/Fonts/Supplemental/Times New Roman.ttf}{%
  \setmainfont{Times New Roman.ttf}[Path=/System/Library/Fonts/Supplemental/,
    BoldFont={Times New Roman Bold.ttf},ItalicFont={Times New Roman Italic.ttf},
    BoldItalicFont={Times New Roman Bold Italic.ttf}]
}{\setmainfont{Times New Roman}}

\everydisplay{
\abovedisplayskip0.4em plus 0.1em
\abovedisplayshortskip0.2em plus 0.1em
\belowdisplayskip0.4em plus 0.1em
\belowdisplayshortskip0.2em plus 0.1em
}

\renewcommand{\theequation}{\arabic{chapter}-\arabic{equation}}

\RequirePackage{titletoc}
\RequirePackage{emptypage}

\titlecontents{chapter}[0em]{\vspace{0pt}\zihao{-4}\songti\normalfont}
    {\thecontentslabel~~}{}
    {\hspace{.5em}\titlerule*{.}\contentspage}
\titlecontents{section}[1em]{\vspace{0pt}\zihao{-4}\songti}
    {\thecontentslabel~~}{}
    {\hspace{.5em}\titlerule*{.}\contentspage}
\titlecontents{subsection}[2em]{\vspace{0pt}\zihao{-4}\songti}
    {\thecontentslabel~~}{}
    {\hspace{.5em}\titlerule*{.}\contentspage}
\titlecontents{subsubsection}[3em]{\vspace{0pt}\zihao{-4}\songti}
    {\thecontentslabel~~}{}
    {\hspace{.5em}\titlerule*{.}\contentspage}
\setcounter{secnumdepth}{2}
\setcounter{tocdepth}{2}

\RenewDocumentCommand\contentsname{}{目\hspace{1em}录}
\renewcommand\tableofcontents{%
\cleardoublepage
\pagestyle{fancy}
\linespread{\ustbBodySpread}\selectfont
\setlength{\parskip}{0pt}
    \if@twocolumn
        \@restonecoltrue\onecolumn
    \else
        \@restonecolfalse
    \fi
    \chapter*{目\quad 录}%
    \pdfbookmark[0]{目录}{ustbcontents}%
    \begingroup
    \renewcommand{\bfseries}{\relax}%
    \@starttoc{toc}%
    \endgroup
    \if@restonecol\twocolumn\fi
    \cleardoublepage
}

\RequirePackage{paralist}
\RequirePackage{enumitem}
\setlist{nolistsep}
\newlist{abbrv}{itemize}{1}
\setlist[abbrv,1]{label=,labelwidth=1in,align=parleft,itemsep=0.1\baselineskip,leftmargin=!}

%%% 减少paralist相关环境当中的缩进值。
\setlength{\pltopsep}{0.0pt}
\setlength{\plitemsep}{0.0pt}

\RequirePackage{array}
\RequirePackage{tabularx}
\RequirePackage{tabu}
\RequirePackage{booktabs}
\RequirePackage{colortbl}
\RequirePackage{makecell}
\RequirePackage{multirow}
\RequirePackage{longtable}

% 加载算法宏包（置于 caption/bicaption 之前，以便统一接管双语标题格式与按章编号）
\RequirePackage[chapter]{algorithm}
\RequirePackage{algorithmic}
\floatname{algorithm}{算法}
\renewcommand{\thealgorithm}{\thechapter-\arabic{algorithm}}
\renewcommand{\algorithmicrequire}{\textbf{输入：}}
\renewcommand{\algorithmicensure}{\textbf{输出：}}

\RequirePackage[justification=centering]{caption}
\DeclareCaptionLabelSeparator{ustbsep}{\hspace{0.6em}}
\DeclareCaptionLabelFormat{ContFmt}{#1~#2}
\captionsetup[ContinuedFloat]{labelformat=ContFmt}

\RequirePackage{bicaption}
\DeclareCaptionFont{cfont}{\heiti\bfseries\zihao{5}\linespread{1.5}}
\captionsetup{font=cfont,labelsep=ustbsep}
\captionsetup[bi-second]{font=cfont,labelsep=ustbsep,listtype+=Eng}
\captionsetup[figure][bi-second]{name=Fig.}
\captionsetup[table][bi-second]{name=Tab.}
\captionsetup[ruled]{font=cfont,labelsep=ustbsep}
\captionsetup[algorithm][bi-first]{name=算法}
\captionsetup[algorithm][bi-second]{name=Alg.,font=cfont,labelsep=ustbsep,justification=raggedright,singlelinecheck=false}

\RequirePackage{newfloat}
\DeclareFloatingEnvironment[fileext=lof2]{figureEng}[Fig.][List of Figures]
\DeclareFloatingEnvironment[fileext=lot2]{tableEng}[Tab.][List of Tables]
\DeclareFloatingEnvironment[fileext=loa2]{algorithmEng}[Alg.][List of Algorithms]

%% 表格与图片编号
\renewcommand{\thetable}{\thechapter{}-\arabic{table}}
\renewcommand{\thefigure}{\thechapter{}-\arabic{figure}}

\makeatletter
\renewcommand\listoftables{%
        \@starttoc{lot}%
}
\renewcommand\listoffigures{%
        \@starttoc{lof}%
}
\makeatother

% ==== 参考文献：无编号并自动加入目录（兼容无参与带参 \printbibliography） ====
\makeatletter
\AtBeginDocument{%
  \@ifpackageloaded{biblatex}{%
    \let\USTB@orig@printbibliography\printbibliography
    \RenewDocumentCommand{\printbibliography}{o}{%
      \IfNoValueTF{#1}{%
        \cleardoublepage
        \phantomsection
        \chapter*{参考文献}%
        \addcontentsline{toc}{chapter}{参考文献}%
        \USTB@orig@printbibliography[heading=none]%
      }{%
        \cleardoublepage
        \USTB@orig@printbibliography[#1]%
      }%
    }%
  }{}%
}
\makeatother
% ==============================================================================

\makeatletter
% 学校代码
\ProvideDocumentCommand{\UniversityCode}{m}{\gdef\ustb@UniversityCode{#1}}
\gdef\ustb@UniversityCode{10008}

% 学号
\ProvideDocumentCommand{\StudentCode}{m}{\gdef\ustb@StudentCode{#1}}
\gdef\ustb@StudentCode{}

% 学校图标文件
\ProvideDocumentCommand{\UniversityLogoFile}{m}{\gdef\ustb@UniversityLogoFile{#1}}
\gdef\ustb@UniversityLogoFile{}

% 作者名称与英文名称
\ProvideDocumentCommand{\Author}{m}{\gdef\ustb@Author{#1}}
\gdef\ustb@Author{}
\ProvideDocumentCommand{\EnglishAuthor}{m}{\gdef\ustb@EnglishAuthor{#1}}
\gdef\ustb@EnglishAuthor{}

% 标题与英文标题
\ProvideDocumentCommand{\Title}{m}{\gdef\ustb@Title{#1}}
\gdef\ustb@Title{}
\ProvideDocumentCommand{\EnglishTitle}{m}{\gdef\ustb@EnglishTitle{#1}}
\gdef\ustb@EnglishTitle{}

% 副标题与英文副标题
\ProvideDocumentCommand{\Subtitle}{m}{\gdef\ustb@Subtitle{#1}}
\gdef\ustb@Subtitle{}
\ProvideDocumentCommand{\EnglishSubtitle}{m}{\gdef\ustb@EnglishSubtitle{#1}}
\gdef\ustb@EnglishSubtitle{}

% 日期中英文
\ProvideDocumentCommand{\Date}{m}{\gdef\ustb@Date{#1}}
\gdef\ustb@Date{}
\ProvideDocumentCommand{\EnglishDate}{m}{\gdef\ustb@EnglishDate{#1}}
\gdef\ustb@EnglishDate{}

% 学院信息中英文
\ProvideDocumentCommand{\College}{m}{\gdef\ustb@College{#1}}
\gdef\ustb@College{}
\ProvideDocumentCommand{\EnglishCollege}{m}{\gdef\ustb@EnglishCollege{#1}}
\gdef\ustb@EnglishCollege{}

% 地址信息
\ProvideDocumentCommand{\Address}{m}{\gdef\ustb@Address{#1}}
\gdef\ustb@Address{}
\ProvideDocumentCommand{\EnglishAddress}{m}{\gdef\ustb@EnglishAddress{#1}}
\gdef\ustb@EnglishAddress{}

% 学校信息
\ProvideDocumentCommand{\Affiliation}{m}{\gdef\ustb@Affiliation{#1}}
\gdef\ustb@Affiliation{}
\ProvideDocumentCommand{\EnglishAffiliation}{m}{\gdef\ustb@EnglishAffiliation{#1}}
\gdef\ustb@EnglishAffiliation{}

% 邮编
\ProvideDocumentCommand{\Postcode}{m}{\gdef\ustb@Postcode{#1}}
\gdef\ustb@Postcode{100083}

% 城市
\ProvideDocumentCommand{\City}{m}{\gdef\ustb@City{#1}}
\gdef\ustb@City{北京}
\ProvideDocumentCommand{\EnglishCity}{m}{\gdef\ustb@EnglishCity{#1}}
\gdef\ustb@EnglishCity{Beijing}

% 国家
\ProvideDocumentCommand{\Country}{m}{\gdef\ustb@Country{#1}}
\gdef\ustb@Country{中国}
\ProvideDocumentCommand{\EnglishCountry}{m}{\gdef\ustb@EnglishCountry{#1}}
\gdef\ustb@EnglishCountry{P.R.CHINA}

% 专业名称中英文
\ProvideDocumentCommand{\Major}{m}{\gdef\ustb@Major{#1}}
\gdef\ustb@Major{}
\ProvideDocumentCommand{\EnglishMajor}{m}{\gdef\ustb@EnglishMajor{#1}}
\gdef\ustb@EnglishMajor{}

% 研究方向
\ProvideDocumentCommand{\Direction}{m}{\gdef\ustb@Direction{#1}}
\gdef\ustb@Direction{}
\ProvideDocumentCommand{\EnglishDirection}{m}{\gdef\ustb@EnglishDirection{#1}}
\gdef\ustb@EnglishDirection{}

% 导师信息中英文
\ProvideDocumentCommand{\Supervisor}{m}{\gdef\ustb@Supervisor{#1}}
\gdef\ustb@Supervisor{}
\ProvideDocumentCommand{\EnglishSupervisor}{m}{\gdef\ustb@EnglishSupervisor{#1}}
\gdef\ustb@EnglishSupervisor{}
\ProvideDocumentCommand{\SupervisorUnit}{m}{\gdef\ustb@SupervisorUnit{#1}}
\gdef\ustb@SupervisorUnit{北京科技大学}
\ProvideDocumentCommand{\SupervisorTitle}{m}{\gdef\ustb@SupervisorTitle{#1}}
\gdef\ustb@SupervisorTitle{}

% 学位类型中英文
\ProvideDocumentCommand{\DegreeType}{m}{\gdef\ustb@DegreeType{#1}}
\gdef\ustb@DegreeType{}
\ProvideDocumentCommand{\EnglishDegreeType}{m}{\gdef\ustb@EnglishDegreeType{#1}}
\gdef\ustb@EnglishDegreeType{}

% 中图分类号与 UDC
\ProvideDocumentCommand{\CLCNumber}{m}{\gdef\ustb@CLCNumber{#1}}
\gdef\ustb@CLCNumber{}
\ProvideDocumentCommand{\UDCNumber}{m}{\gdef\ustb@UDCNumber{#1}}
\gdef\ustb@UDCNumber{}

% 密级
\ProvideDocumentCommand{\SecurityLevel}{m}{\gdef\ustb@SecurityLevel{#1}}
\gdef\ustb@SecurityLevel{}

% 提交日期中英文
\ProvideDocumentCommand{\SubmissionDate}{m}{\gdef\ustb@SubmissionDate{#1}}
\gdef\ustb@SubmissionDate{}
\ProvideDocumentCommand{\EnglishSubmissionDate}{m}{\gdef\ustb@EnglishSubmissionDate{#1}}
\gdef\ustb@EnglishSubmissionDate{}
\ProvideDocumentCommand{\EnglishKeywords}{m}{\gdef\ustb@EnglishKeywords{#1}}
\gdef\ustb@EnglishKeywords{}
\ProvideDocumentCommand{\ChineseKeywords}{m}{\gdef\ustb@ChineseKeywords{#1}}
\gdef\ustb@ChineseKeywords{}

\RequirePackage{fancyhdr}


% 正文浮动表格与算法统一采用五号字，表格采用 1.25 行距与标准 6pt 列间距
\AtBeginDocument{%
  \AtBeginEnvironment{table}{%
    \zihao{5}%
    \renewcommand{\arraystretch}{1.25}%
    \setlength{\tabcolsep}{6pt}%
  }%
  \AtBeginEnvironment{algorithm}{%
    \zihao{5}%
  }%
}

\fancypagestyle{blank}{%
    \fancyhead{}%
    \fancyfoot{}%
    \renewcommand{\headrulewidth}{0pt}%
    \renewcommand{\footrulewidth}{0pt}%
}

\fancypagestyle{brief}{%
    \fancyhead{}%
    \fancyhead[CO]{\zihao{5}\songti\noindent 北京科技大学硕士学位论文}%
    \fancyhead[CE]{}%
    \fancyfoot{}%
}

\fancypagestyle{fancy}{%
    \fancyhead{}%
    \fancyhead[CO]{\zihao{5}\songti\noindent 北京科技大学硕士学位论文}%
    \fancyhead[CE]{\zihao{5}\songti\noindent \ustb@Title}%
    \fancyfoot{}%
    \fancyfoot[CO,CE]{\zihao{-5}\thepage}%
}

\renewcommand{\headrulewidth}{0.4pt}
% 小四正文的单倍基线距为 14.4 bp；Word 正文 15.6 × 1.3 = 20.28 bp。
\newcommand{\ustbBodySpread}{1.408333}
\linespread{\ustbBodySpread}
\newcolumntype{Y}{>{\begin{CJKfilltwosides}{2em}}l<{\end{CJKfilltwosides}}}

\ProvideDocumentCommand{\TitlePageTopHeader}{}{
    \vskip-5em
\hfill \begin{CJKfilltwosides}{6em}\bfseries 密级\end{CJKfilltwosides}：\wideunderline[6em]{\ustb@SecurityLevel}

\hfill \begin{CJKfilltwosides}{6em}\bfseries 加密论文编号\end{CJKfilltwosides}：\wideunderline[6em]{}
}
\ProvideDocumentCommand{\TitlePageHeader}{}{
\begin{center}
\hfill \TitlePageTopHeader
\vskip7.22cm
\end{center}
}
\ProvideDocumentCommand{\TitleBanner}{}{
\begin{center}
    {\zihao{-3}\songti 论文题目：}\zihao{-2}\bfseries\ustb@Title
\end{center}
\ifdefempty{\ustb@Subtitle}{}{%
  \begin{center}\zihao{-2}\bfseries ---\ustb@Subtitle\end{center}%
}
}
\ProvideDocumentCommand{\TitlePageFooter}{}{
{\setlength\parindent{22.21mm}%
\setlength{\tabcolsep}{0pt}%
\extrarowsep=_-3pt^5pt%
\linespread{1.5}\zihao{-3}%
    \begin{tabu} to 0.7\textwidth {>{\begin{CJKfilltwosides}{6em}}l<{\end{CJKfilltwosides}} p{1em} X[c]}
    学号&：& \ustb@StudentCode \\\tabucline{3}
    研究生&：& \ustb@Author \\\tabucline{3}
    专业名称&：& \ustb@Major \\\tabucline{3}
\end{tabu}
}
\par\vspace{2.75cm}\centerline{\zihao{-3} \ustb@Date}
}
\ProvideDocumentCommand{\TitlePage}{}{
% 封面与扉页不编号，避免与正文的阿拉伯数字页码共用链接目标。
\hypersetup{pageanchor=false}
\pagestyle{empty}
\TitlePageHeader \TitleBanner \vspace{1cm}
    \begin{center}\TitlePageFooter\end{center}\vfill
\cleardoublepage
}
\ProvideDocumentCommand{\EnglishTitleBanner}{}{
\begin{center}
\zihao{-2}\bfseries\ustb@EnglishTitle
\end{center}
\begin{center}
\zihao{-2}\bfseries \ifdefempty{\ustb@EnglishSubtitle}{}{---\ustb@EnglishSubtitle}
\end{center}
}

\ProvideDocumentCommand{\SecondPage}{}{
\cleardoublepage
\pagestyle{empty}
\phantom{}\vskip6pt
\noindent \begin{center}
    \zihao{-2}\bfseries\ustb@Title

    \ifdefempty{\ustb@Subtitle}{}{\bfseries ---\ustb@Subtitle}
\end{center}

\vspace{1.2cm}
\noindent\begin{center}
    \linespread{1.4}
    \zihao{-2}\bfseries\ustb@EnglishTitle

    \zihao{-2}\bfseries \ifdefempty{\ustb@EnglishSubtitle}{}{---\ustb@EnglishSubtitle}
\end{center}

\vspace{1.5cm}

\begin{center}
\setlength{\baselineskip}{26.5bp}
研究生： \ustb@Author

指导教师： \ustb@Supervisor

北京科技大学 \ustb@College

\ustb@City\ \ustb@Postcode，\ustb@Country
\end{center}

\begin{center}
\vspace{12bp}
\setlength{\baselineskip}{26.5bp}Master Degree Candidate: \ustb@EnglishAuthor

Supervisor: \ustb@EnglishSupervisor

\ustb@EnglishCollege

University of Science and Technology Beijing

\ustb@EnglishAddress

\ustb@EnglishCity\ \ustb@Postcode, \ustb@EnglishCountry
\end{center}
\vfill

\cleardoublepage
}
\ProvideDocumentCommand{\ThirdPageTopInfo}{}{
{%
\zihao{5}\songti
\setlength{\tabcolsep}{0pt}%
\extrarowsep=_-3pt^5pt%
\noindent\begin{tabu} to \textwidth {>{\begin{CJKfilltwosides}{5em}}l<{\end{CJKfilltwosides}} p{1em} X[c] >{\begin{CJKfilltwosides}{4em}}l<{\end{CJKfilltwosides}} p{1em} X[c]}
中图分类号& ：& \ustb@CLCNumber & 学校代码 &：& \ustb@UniversityCode \\
\makebox[5em]{U\hfill D\hfill C}&：& \ustb@UDCNumber & 密级 &：& \ustb@SecurityLevel \\
\end{tabu}}%
}
%% 第三扉页题目与指导小组信息
\ProvideDocumentCommand{\ThirdPageTitleInfo}{}{
\begin{raggedright}\zihao{4}
\noindent {\bfseries 论文题目：} \wideunderline[11cm]{\zihao{4}\songti\ustb@Title}\par
\ifdefempty{\ustb@Subtitle}{}{%
  \vskip0.5em
  \noindent\phantom{\zihao{4}{\bfseries 论文题目：}} \wideunderline[11cm]{\zihao{4}\songti ---\ustb@Subtitle}\par
}
\end{raggedright}
}

\ProvideDocumentCommand{\ThirdPageAuthorInfo}{}{
\centerline{\zihao{4}{\bfseries 研究生：}\wideunderline[12em]{\ustb@Author}}
}

\ProvideDocumentCommand{\ThirdPageGroupInfo}{}{
    \begin{center}\zihao{4}\setlength{\baselineskip}{40.65bp}
    \bfseries
\noindent \begin{CJKfilltwosides}{8em}指导教师：\end{CJKfilltwosides}\ 
\wideunderline[4em]{\ustb@Supervisor}\hfill
单位：\wideunderline[6.5em]{\ustb@SupervisorUnit}\hfill
职称：\wideunderline[3em]{\ustb@SupervisorTitle}

\noindent \begin{CJKfilltwosides}{8em}指导小组成员：\end{CJKfilltwosides}\ 
\wideunderline[4em]{}\hfill
单位：\wideunderline[6.5em]{}\hfill
职称：\wideunderline[3em]{}

\noindent \begin{CJKfilltwosides}{8em} \phantom{XX} \end{CJKfilltwosides}\ 
\wideunderline[4em]{}\hfill
单位：\wideunderline[6.5em]{}\hfill
职称：\wideunderline[3em]{}
\end{center}
}
\ProvideDocumentCommand{\ThirdPage}{}{
\pagestyle{empty}
\ThirdPageTopInfo

\vfill\vspace{0.65cm}

\centerline{\linespread{1}\zihao{-2}\bfseries 北京科技大学硕士学位论文}

\vfill \ThirdPageTitleInfo

\vfill\vspace{1.25cm}\ThirdPageAuthorInfo

\vfill\vspace{-0.6cm}\ThirdPageGroupInfo

\vfill\begin{raggedright}
    \noindent\zihao{4}\setlength{\baselineskip}{28bp}%
\noindent{\bfseries 论文提交日期：} \ustb@Date\par
\vskip1em
\noindent{\bfseries 学位授予单位：北\ 京\ 科\ 技\ 大\ 学}
\end{raggedright}

\vfill\vspace*{1.2cm}
\clearpage
% 第三页后插入空白页作为第4页
\thispagestyle{empty}
\mbox{}
\clearpage
\hypersetup{pageanchor=true}
}

%% 中文摘要
\ProvideDocumentEnvironment{ChineseAbstract}{}%
{\cleardoublepage
\phantomsection
\pagestyle{fancy}
\pagenumbering{Roman}\setcounter{page}{1}
\chapter*{\bfseries 摘\quad 要}\addcontentsline{toc}{chapter}{摘要}
}%
{\noindent {\bfseries\zihao{-4} 关键词：}\ustb@ChineseKeywords\par\cleardoublepage}

%% 英文摘要
\ProvideDocumentEnvironment{EnglishAbstract}{}%
{\cleardoublepage
\phantomsection
\pagestyle{fancy}
\begin{center}
\zihao{-3}\bfseries\setlength{\baselineskip}{20.28bp}\ustb@EnglishTitle\par
\vskip22bp
ABSTRACT \addcontentsline{toc}{chapter}{ABSTRACT}
\end{center}
\vskip12bp
}{%
{\raggedright\noindent {\bfseries\zihao{-4} Key Words: } \ustb@EnglishKeywords\par}
\cleardoublepage
}

%% 序言
\ProvideDocumentEnvironment{Preclude}{}%
{\cleardoublepage
\phantomsection
\vskip17pt
\chapter*{\heiti\bfseries 序}
\addcontentsline{toc}{chapter}{序}
\vskip16.5pt
}%
{}
\ProvideDocumentCommand{\TableOfContents}{}{
    \cleardoublepage \zihao{-3}
    \chapter*{目录}
\mainToc
}

%% 定理环境
\RequirePackage{amsmath}
\RequirePackage{amsthm}
\RequirePackage{placeins}
\RequirePackage[hidelinks,breaklinks]{hyperref}
\newtheorem{definition}{\hspace{2em}定义}[chapter]
\newtheorem{lemma}{\hspace{2em}引理}[chapter]
\newtheorem{theorem}{\hspace{2em}定理}[chapter]
\newtheorem{corollary}{\hspace{2em}推论}[chapter]
\newtheorem{proposition}{\hspace{2em}命题}[chapter]
\newtheorem{assumption}{\hspace{2em}假设}[chapter]
\renewcommand{\proofname}{\indent \textbf{证明}}
\newtheorem*{remark}{\hspace{2em}注}

\DeclareDocumentCommand{\originalityDeclaration}{}{
\cleardoublepage
\phantomsection
\chapter*{独创性声明}
\addcontentsline{toc}{chapter}{独创性声明}
本人声明所呈交的论文是我个人在导师指导下进行的研究工作及取得的研究成果。尽我所知，除了文中特别加以标注和致谢的地方外，论文中不包含其他人已经发表或撰写过的研究成果，也不包含为获得北京科技大学或其它教育机构的学位或证书而使用过的材料。与我一同工作的同志对本研究所做的任何贡献均已在论文中作了明确的说明并表示了谢意。

\vspace{2em}
\noindent 作\,者\,签\,名\,：\wideunderline[8em]{}\  日期：\wideunderline[4em]{}年\wideunderline[4em]{}月\wideunderline[4em]{}日

\noindent 备注：提交时须有作者亲笔签名！
}

\DeclareDocumentCommand{\authorityDeclaration}{}{
\cleardoublepage
\phantomsection
\chapter*{关于论文使用授权的说明}
\addcontentsline{toc}{chapter}{关于论文使用授权的说明}
本人完全了解北京科技大学有关保留、使用学位论文的规定，即：学校有权保留送
交论文的复印件，允许论文被查阅和借阅；学校可以公布论文的全部或部分内容，可以
采用影印、缩印或其他复制手段保存论文。

（保密的论文在解密后应遵循此规定）

\vskip3em
\noindent 签名：\wideunderline[6em]{}\ 导师签名：\wideunderline[6em]{}\ 日期：\wideunderline[6em]{}
}

%% 学位论文数据集：对齐 Word 官方模板（5 等分基础列、评阅人/主席/委员 1:2:2 列宽、对称单元格内边距）
\newcommand{\dsTwo}[2]{\multicolumn{2}{#1>{\raggedright\arraybackslash}p{\dimexpr0.4\textwidth-2\tabcolsep-1.5\arrayrulewidth\relax}|}{#2}}
\newcommand{\dsFour}[1]{\multicolumn{4}{>{\raggedright\arraybackslash}p{\dimexpr0.8\textwidth-2\tabcolsep-1.5\arrayrulewidth\relax}|}{#1}}
\newcommand{\dsFive}[1]{\multicolumn{5}{|>{\raggedright\arraybackslash}p{\dimexpr\textwidth-2\tabcolsep-2\arrayrulewidth\relax}|}{#1}}

\newenvironment{ustbdataset}{%
  \begingroup
  \zihao{5}\linespread{1.05}\selectfont\songti
  \xeCJKsetup{CJKecglue={}}%
  \setlength{\tabcolsep}{4.2pt}%
  \renewcommand{\arraystretch}{1.28}%
  \noindent\tabularx{\textwidth}{|*{5}{>{\raggedright\arraybackslash}X|}}%
}{%
  \endtabularx\par
  \endgroup
}

\ProvideDocumentCommand{\DatasetInfo}{}{
\cleardoublepage
\phantomsection
\chapter*{学位论文数据集}
\addcontentsline{toc}{chapter}{学位论文数据集}
\begin{ustbdataset}
\hline
关键词* & 密级* & 中图分类号* & UDC & 论文资助 \\\hline
\ustb@ChineseKeywords & \ustb@SecurityLevel & \ustb@CLCNumber & \ustb@UDCNumber & \\\hline
\dsTwo{|}{学位授予单位名称*} & 学位授予单位代码* & 学位类别* & 学位级别* \\\hline
\dsTwo{|}{\ustb@Affiliation} & \ustb@UniversityCode & \ustb@DegreeType & 硕士 \\\hline
\dsTwo{|}{论文题名*} & \dsTwo{}{并列题名} & 论文语种* \\\hline
\dsTwo{|}{\ustb@Title} & \dsTwo{}{} & 中文 \\\hline
作者姓名* & \dsTwo{}{\ustb@Author} & 学号* & \ustb@StudentCode \\\hline
\dsTwo{|}{培养单位名称*} & 培养单位代码* & 培养单位地址 & 邮编 \\\hline
\dsTwo{|}{\ustb@Affiliation} & \ustb@UniversityCode & \ustb@City 市\ustb@Address & \ustb@Postcode \\\hline
\dsTwo{|}{学科专业*} & 研究方向* & 学制* & 学位授予年* \\\hline
\dsTwo{|}{\ustb@Major} & \ustb@Direction & 2.5年 & \\\hline
论文提交日期* & \dsFour{\ustb@SubmissionDate} \\\hline
导师姓名* & \dsTwo{}{\ustb@Supervisor} & 职称* & \ustb@SupervisorTitle \\\hline
评阅人 & \dsTwo{}{答辩委员会主席*} & \dsTwo{}{答辩委员会成员} \\\hline
 & \dsTwo{}{} & \dsTwo{}{} \\\hline
\dsFive{%
  电子版论文提交格式\quad 文本（\hspace{1em}）\enspace 图像（\hspace{1em}）\enspace 视频（\hspace{1em}）\enspace 音频（\hspace{1em}）\enspace 多媒体（\hspace{1em}）\enspace 其他（\hspace{1em}）\par
  \vspace{0.45em}%
  推荐格式：application/msword; application/pdf%
} \\\hline
\dsTwo{|}{电子论文出版（发布）者} & \dsTwo{}{电子论文出版（发布）地} & 权限声明 \\\hline
\dsTwo{|}{} & \dsTwo{}{} & \\\hline
论文总页数* & \dsFour{} \\\hline
\multicolumn{5}{|l|}{共33项，其中带*为必填数据，为22项。} \\\hline
\end{ustbdataset}
}

\ProvideDocumentCommand{\postDeclarations}{}{
\originalityDeclaration

\authorityDeclaration
}
\makeatother

\ctexset{
    chapter/name = {},
    chapter/number = \bfseries\arabic{chapter},
    chapter/format = \heiti\bfseries\centering\zihao{-3},
    chapter/beforeskip=-3bp,
    chapter/afterskip=23bp,
    chapter/pagestyle=fancy,
    section/format = \heiti\bfseries\zihao{-3},
    section/beforeskip = 13bp,
    section/afterskip = 13bp,
    subsection/format = \heiti\bfseries\zihao{4},
    subsection/beforeskip = 13bp,
    subsection/afterskip = 13bp,
    subsubsection/format = \heiti\bfseries\zihao{4},
    subsubsection/beforeskip = 13bp,
    subsubsection/afterskip = 13bp
}

% 浮动体排版比例与间距：优先随正文排布，避免半页浮动体独立成页产生大块留白
\renewcommand{\topfraction}{0.88}
\renewcommand{\bottomfraction}{0.55}
\renewcommand{\textfraction}{0.10}
\renewcommand{\floatpagefraction}{0.82}
\setlength{\floatsep}{10bp plus 2bp minus 2bp}
\setlength{\textfloatsep}{10bp plus 2bp minus 2bp}
\setlength{\intextsep}{10bp plus 2bp minus 2bp}
