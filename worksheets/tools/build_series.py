#!/usr/bin/env python3
"""Build the C worksheet series (2 A4 pages each, student sheet + answer key).

Every exercise is compiled with gcc (-Wall -Wextra, ASan + UBSan) and run; the
real program output is what goes into the answer key.  Only printf may be
called (plus the stdio file functions in the files sheet).  Exercises are
dropped from the end of the longest part until the sheet fits on 2 pages.

Usage:  python3 tools/build_series.py [slug ...]      (from worksheets/)
"""
import importlib.util, pathlib, re, subprocess, sys, tempfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
TOPICS = ROOT / "tools" / "topics"

C_KEYWORDS = {"if", "while", "for", "switch", "return", "sizeof", "main"}
BASE_ALLOWED = {"printf"}

PREAMBLE = r"""\documentclass[11pt,a4paper]{article}

\usepackage[a4paper, top=1.5cm, bottom=1.6cm, left=1.7cm, right=1.7cm]{geometry}
\usepackage{xcolor}
\usepackage{array}
\usepackage{booktabs}
\usepackage{colortbl}
\usepackage{longtable}
\usepackage{listings}
\usepackage{enumitem}
\usepackage[most]{tcolorbox}
\usepackage{fancyhdr}
\usepackage{tikz}
\usetikzlibrary{positioning, arrows.meta}

% ---------- answers switch -------------------------------------------
\newif\ifanswers
\ifdefined\showanswers \answerstrue \else \answersfalse \fi

% ---------- colours (light, print friendly) ---------------------------
\definecolor{brandTeal}{HTML}{5CC8E6}
\colorlet{tealDeep}{brandTeal!55!black}
\colorlet{tealTint}{brandTeal!12}
\definecolor{codeGrey}{HTML}{F4F6F8}
\definecolor{cmtRed}{HTML}{D32F2F}
\definecolor{kwBlue}{HTML}{1565C0}
\definecolor{strGreen}{HTML}{2E7D32}
\definecolor{trueGreen}{HTML}{E3F4E8}
\definecolor{falseRed}{HTML}{FBE7E7}

% ---------- code style -------------------------------------------------
\lstdefinestyle{csheet}{
  language=C, basicstyle=\ttfamily\small, columns=fullflexible,
  keepspaces=true, upquote=true,
  keywordstyle=\color{kwBlue}\bfseries, stringstyle=\color{strGreen},
  commentstyle=\color{cmtRed}\itshape, showstringspaces=false,
  morekeywords={FILE, NULL, EOF}}
\lstset{style=csheet}
\lstnewenvironment{ccode}{\lstset{style=csheet, backgroundcolor=\color{codeGrey},
  frame=single, rulecolor=\color{brandTeal}, framesep=3pt, xleftmargin=4pt,
  xrightmargin=4pt, aboveskip=3pt, belowskip=2pt}}{}

% ---------- page style -------------------------------------------------
\pagestyle{fancy}
\fancyhf{}
\renewcommand{\headrulewidth}{0pt}
\fancyfoot[L]{\small\color{gray}Programming in C -- @FOOT@}
\fancyfoot[R]{\small\color{gray}Teacher: Dr Benabderrezak \quad|\quad Page \thepage/2}
\setlength{\parindent}{0pt}

\newcommand{\sect}[1]{\par\medskip
  {\large\bfseries\color{tealDeep}#1}\par\vspace{1pt}
  {\color{brandTeal}\rule{\linewidth}{0.8pt}}\par\smallskip}
\newcommand{\hd}{\rowcolor{tealTint}}
\newcommand{\T}{\cellcolor{trueGreen}}
\newcommand{\F}{\cellcolor{falseRed}}
\newenvironment{tightlist}{\begin{itemize}[leftmargin=1.4em, itemsep=1pt, topsep=2pt]}{\end{itemize}}

% exercise rows: number | code | output
\newcounter{ex}
\newcommand{\ans}[1]{\ifanswers{\color{cmtRed}\bfseries\ttfamily #1}\fi}
\newcommand{\gap}{\rule[-1.3ex]{0pt}{4.4ex}}   % room to write
\newcommand{\smallgap}{\rule{0pt}{2.8ex}}           % tall code rows already give room
\newcommand{\exgroup}[1]{%
  \multicolumn{3}{|l|}{\cellcolor{tealTint}\rule{0pt}{2.6ex}%
    \bfseries\color{tealDeep}#1}\\*}
"""

HEADER = r"""
\begin{document}

\begin{tcolorbox}[colback=tealTint, colframe=brandTeal, boxrule=0.6pt,
                  arc=2pt, left=8pt, right=8pt, top=5pt, bottom=5pt]
  {\LARGE\bfseries\color{tealDeep} @TITLE@}
  \ifanswers\hfill{\large\bfseries\color{cmtRed}ANSWER KEY}\fi\\[3pt]
  {\small Teacher: \textbf{Dr Benabderrezak} \quad Level: Beginner \hfill
   Name: \rule{3.6cm}{0.4pt}\enspace Group: \rule{1.6cm}{0.4pt}}
\end{tcolorbox}
"""


def load(path):
    spec = importlib.util.spec_from_file_location(path.stem, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def split(code):
    """'globals\\n---\\nbody' -> (globals, body)."""
    if "\n---\n" in code:
        glob, body = code.split("\n---\n", 1)
        return glob, body
    return "", code


def strip_literals(code):
    code = re.sub(r'"(\\.|[^"\\])*"', '""', code)
    return re.sub(r"'(\\.|[^'\\])*'", "''", code)


def run_exercise(topic, code, workdir):
    glob, body = split(code)
    body_ind = "\n".join("    " + l for l in body.splitlines())
    src = (f"#include <stdio.h>\n{topic.PRELUDE}\n{glob}\n"
           f"int main(void)\n{{\n{body_ind}\n    return 0;\n}}\n")
    cfile = workdir / "ex.c"
    cfile.write_text(src)
    comp = subprocess.run(
        ["gcc", "-std=c11", "-Wall", "-Wextra", "-g",
         "-fsanitize=address,undefined", "-fno-sanitize-recover=all",
         str(cfile), "-o", str(workdir / "ex")],
        capture_output=True, text=True)
    if comp.returncode != 0:
        raise SystemExit(f"[{topic.SLUG}] compile error:\n{code}\n{comp.stderr}")
    warnings = [l for l in comp.stderr.splitlines() if "warning:" in l]
    for f in workdir.glob("*.txt"):
        f.unlink()
    res = subprocess.run([str(workdir / "ex")], capture_output=True, text=True,
                         cwd=workdir, timeout=10)
    if res.returncode != 0 or res.stderr.strip():
        raise SystemExit(f"[{topic.SLUG}] runtime error:\n{code}\n{res.stderr}")
    # function-call check: only printf (+ topic extras) or functions defined here
    flat = strip_literals(topic.PRELUDE + "\n" + code)
    defined = set(re.findall(r"\b([A-Za-z_]\w*)\s*\([^;{]*\)\s*\{", flat))
    defined |= set(re.findall(r"#define\s+([A-Za-z_]\w*)", flat))
    called = set(re.findall(r"\b([A-Za-z_]\w*)\s*\(", flat))
    allowed = BASE_ALLOWED | set(getattr(topic, "ALLOW", ())) | C_KEYWORDS | defined
    bad = called - allowed
    if bad:
        raise SystemExit(f"[{topic.SLUG}] pre-built function(s) {bad} in:\n{code}")
    short = {n for n in re.findall(r"\b([A-Za-z_])\b", strip_literals(code))}
    if short:
        print(f"  ! one-letter identifier {short} in: {code.splitlines()[0]}")
    for w in warnings:
        print(f"  ~ gcc: {w.split('warning:')[1].strip()}  [{code.splitlines()[-1]}]")
    return res.stdout


def tex_out(text):
    rep = {"\\": r"\textbackslash{}", "{": r"\{", "}": r"\}", "%": r"\%",
           "$": r"\$", "#": r"\#", "&": r"\&", "_": r"\_",
           "^": r"\textasciicircum{}", "~": r"\textasciitilde{}",
           "'": r"\textquotesingle{}", "`": r"\textasciigrave{}", " ": r"\ "}
    lines = ["".join(rep.get(ch, ch) for ch in l.rstrip())
             for l in text.rstrip("\n").split("\n")]
    if len(lines) == 1:
        return lines[0]
    return r"\begin{tabular}[t]{@{}l@{}}" + r"\\ ".join(lines) + r"\end{tabular}"


SEEN = set()


def once(msg):
    if msg not in SEEN:
        SEEN.add(msg)
        print(msg)


MAXLEN = 60


def wrap(line):
    """Display only: put the body of a long for/while/if line on the next line."""
    if len(line) <= MAXLEN:
        return [line]
    indent = len(line) - len(line.lstrip(" "))
    stripped = line.lstrip(" ")
    for kw in ("for (", "while (", "if (", "else if ("):
        if stripped.startswith(kw):
            depth = 0
            for pos in range(len(kw) - 1, len(stripped)):
                depth += {"(": 1, ")": -1}.get(stripped[pos], 0)
                if depth == 0:
                    head, rest = stripped[:pos + 1], stripped[pos + 1:].strip()
                    if rest and rest != "{":
                        return [" " * indent + head] + wrap(" " * (indent + 2) + rest)
                    break
    return [line]


def code_cell(code, hint):
    glob, body = split(code)
    lines = (glob.splitlines() if glob else []) + body.splitlines()
    lines = [piece for l in lines for piece in wrap(l)]
    for l in lines:
        if "`" in l:
            raise SystemExit(f"backtick in code line: {l}")
        if len(l) > MAXLEN + 2:
            once(f"  ! long code line ({len(l)}): {l}")
    cells = []
    for l in lines:
        indent = len(l) - len(l.lstrip(" "))
        pad = r"\hspace*{%.1fem}" % (indent * 0.5) if indent else ""
        cells.append(pad + r"\lstinline`" + l.lstrip(" ") + "`")
    first = cells[0]
    if hint:
        first += r"\hfill{\small\color{cmtRed}\itshape " + hint + "}"
    strut = r"\gap" if len(cells) <= 2 else r"\smallgap"
    return strut + r"\newline ".join([first] + cells[1:])


def render(topic, parts, outputs):
    out_w = getattr(topic, "OUT_WIDTH", 3.6)
    code_w = 15.65 - out_w
    tex = ["% " + "=" * 69,
           f"%  Worksheet: {topic.FOOT} -- beginner level (generated by",
           "%  tools/build_series.py; outputs checked by compiling every snippet)",
           f"%  Compile:  tectonic {topic.SLUG}.tex   /   tectonic {topic.SLUG}_solution.tex",
           "% " + "=" * 69,
           PREAMBLE.replace("@FOOT@", topic.FOOT),
           HEADER.replace("@TITLE@", topic.TITLE),
           re.sub(r"(?<!arraybackslash\})(?<!\{)\|p\{", r"|>{\\raggedright\\arraybackslash}p{",
                  topic.SECTIONS.strip()), "",
           r"\sect{%s}" % topic.PRACTICE_TITLE,
           topic.INTRO.strip(), "",
           r"\renewcommand{\arraystretch}{1.15}",
           r"\begin{longtable}{|>{\centering\arraybackslash}p{0.6cm}|p{%.1fcm}|"
           r">{\centering\arraybackslash}p{%.1fcm}|}" % (code_w, out_w),
           r"  \hline",
           r"  \hd\textbf{\#} & \textbf{Code C} & \textbf{Output}\\ \hline",
           r"  \endfirsthead",
           r"  \hline",
           r"  \hd\textbf{\#} & \textbf{Code C} & \textbf{Output}\\ \hline",
           r"  \endhead",
           r"  \hline",
           r"  \endfoot"]
    for title, exercises in parts:
        tex.append(r"  \exgroup{%s}" % title)
        for ex in exercises:
            code, hint = ex if isinstance(ex, tuple) else (ex, None)
            tex.append(r"  \stepcounter{ex}\theex & %s" % code_cell(code, hint))
            tex.append(r"      & \ans{%s}\\ \hline" % tex_out(outputs[code]))
    tex += [r"\end{longtable}", "", r"\end{document}", ""]
    return "\n".join(tex)


def pages(texfile):
    r = subprocess.run(["tectonic", "--keep-logs", texfile.name], cwd=texfile.parent,
                       capture_output=True, text=True)
    if r.returncode != 0:
        raise SystemExit(f"tectonic failed on {texfile}:\n{r.stdout}\n{r.stderr}")
    over = sorted({l.split("Overfull")[1].strip() for l in r.stderr.splitlines() if "Overfull" in l})
    info = subprocess.run(["pdfinfo", str(texfile.with_suffix(".pdf"))],
                          capture_output=True, text=True).stdout
    log = texfile.with_suffix(".log")
    if log.exists():
        log.unlink()
    return int(re.search(r"Pages:\s+(\d+)", info).group(1)), over


def build(path):
    topic = load(path)
    print(f"== {topic.SLUG}")
    # a code string starting with "~" is optional: dropped first if space is short
    optional = set()
    parts_in = []
    for pi, (title, exercises) in enumerate(topic.PARTS):
        clean = []
        for ei, ex in enumerate(exercises):
            code, hint = ex if isinstance(ex, tuple) else (ex, None)
            if code.startswith("~"):
                optional.add((pi, ei))
                code = code[1:]
            clean.append((code, hint) if hint else code)
        parts_in.append((title, clean))
    topic.PARTS = parts_in
    outdir = ROOT / topic.DIR
    outdir.mkdir(exist_ok=True)
    outputs = {}
    with tempfile.TemporaryDirectory() as tmp:
        for _, exercises in topic.PARTS:
            for ex in exercises:
                code = ex[0] if isinstance(ex, tuple) else ex
                outputs[code] = run_exercise(topic, code, pathlib.Path(tmp))
    # keep[(part, index)] says whether an exercise is on the sheet
    keep = {(pi, ei): True for pi, (_, ex) in enumerate(topic.PARTS) for ei in range(len(ex))}
    texfile = outdir / f"{topic.SLUG}.tex"

    def current():
        return [(t, [e for ei, e in enumerate(ex) if keep[(pi, ei)]])
                for pi, (t, ex) in enumerate(topic.PARTS)]

    def fits():
        texfile.write_text(render(topic, current(), outputs))
        n, over = pages(texfile)
        return n <= 2, n, over

    ok, n, over = fits()
    dropped = []
    for key in sorted(optional, reverse=True):
        if ok:
            break
        keep[key] = False
        dropped.append(key)
        ok, n, over = fits()
    while not ok:
        sizes = [(sum(keep[(pi, ei)] for ei in range(len(ex))), pi)
                 for pi, (_, ex) in enumerate(topic.PARTS)]
        _, pi = max(sizes)
        ei = max(e for (p_, e), k in keep.items() if p_ == pi and k)
        keep[(pi, ei)] = False
        dropped.append((pi, ei))
        ok, n, over = fits()
    for key in sorted(dropped, key=lambda k: len(str(topic.PARTS[k[0]][1][k[1]]))):
        keep[key] = True
        ok, n2, over2 = fits()
        if ok:
            n, over = n2, over2
        else:
            keep[key] = False
    parts = current()
    texfile.write_text(render(topic, parts, outputs))
    n, over = pages(texfile)
    left = [topic.PARTS[pi][1][ei] for (pi, ei), k in keep.items() if not k]
    for ex in left:
        print(f"  - left out: {(ex[0] if isinstance(ex, tuple) else ex).splitlines()[0]}")
    sol = outdir / f"{topic.SLUG}_solution.tex"
    sol.write_text("% Answer key: same sheet with the outputs filled in red.\n"
                   f"\\def\\showanswers{{}}\n\\input{{{topic.SLUG}.tex}}\n")
    ns, _ = pages(sol)
    for o in over:
        print("  ~ Overfull " + o)
    total = sum(len(e) for _, e in parts)
    print(f"  ok: {total} exercises, {n} pages (solution {ns})")
    if n != 2 or ns != 2:
        print("  !! page count is not 2")


if __name__ == "__main__":
    wanted = set(sys.argv[1:])
    for p in sorted(TOPICS.glob("[0-9][0-9]_*.py")):
        if not wanted or p.stem.split("_", 1)[1] in wanted or p.stem in wanted:
            build(p)
