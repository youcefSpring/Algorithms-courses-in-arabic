SLUG = "files"
DIR = "12_files"
FOOT = "Files"
TITLE = r"Files in C: \texttt{FILE *}~~\texttt{fopen}~~\texttt{fclose}"
PRELUDE = ""
ALLOW = {"fopen", "fclose", "fprintf", "fscanf", "fgetc", "fputc"}
OUT_WIDTH = 3.2

SECTIONS = r"""
\sect{1. What is a file?}
A \textbf{file} keeps data on the disk, so it still exists after the program ends. In C a file is used through a
pointer of type \lstinline`FILE *`. The steps are always: \textbf{open} $\rightarrow$ \textbf{read or write} $\rightarrow$ \textbf{close}.
\begin{ccode}
FILE *file = fopen("data.txt", "w");    // open (returns NULL if it fails)
if (file == NULL) { printf("cannot open"); return 1; }
fprintf(file, "%d\n", 42);              // write
fclose(file);                           // close: always!
\end{ccode}

\sect{2. Opening modes}
\begin{center}
\renewcommand{\arraystretch}{1.3}
\begin{tabular}{|c|p{4.4cm}|p{8.4cm}|}
  \hline
  \hd\textbf{Mode} & \textbf{Meaning} & \textbf{If the file \dots}\\ \hline
  \texttt{"r"} & read              & does not exist: \texttt{fopen} returns \texttt{NULL}\\ \hline
  \texttt{"w"} & write (new file)  & exists: its old content is \textbf{erased}; otherwise it is created\\ \hline
  \texttt{"a"} & append (add at end) & exists: new data goes \textbf{after} the old data; otherwise it is created\\ \hline
\end{tabular}
\end{center}

\sect{3. The file functions used (the only ones besides \texttt{printf})}
\begin{center}
\renewcommand{\arraystretch}{1.3}
\begin{tabular}{|p{5.0cm}|p{9.2cm}|}
  \hline
  \hd\textbf{Function} & \textbf{Does}\\ \hline
  \lstinline`fprintf(file, "%d ", value)` & writes like \texttt{printf}, but into the file\\ \hline
  \lstinline`fscanf(file, "%d", &value)`  & reads a value; returns how many values were read (or \texttt{EOF} at the end)\\ \hline
  \lstinline`fputc(letter, file)`         & writes one character\\ \hline
  \lstinline`fgetc(file)`                 & reads one character; returns \texttt{EOF} at the end of the file\\ \hline
\end{tabular}
\end{center}

\sect{4. Good to know}
\begin{tightlist}
  \item Always test \lstinline`file == NULL` after \texttt{fopen}, and always \texttt{fclose}: unclosed data may not be saved.
  \item Store the result of \texttt{fgetc} in an \texttt{int} (not a \texttt{char}) so that it can be compared with \texttt{EOF}.
\end{tightlist}
"""

PRACTICE_TITLE = "5. Practice: what does each program print?"
INTRO = r"""
Code is inside \lstinline`int main(void)` with \lstinline`#include <stdio.h>`. Each program starts with no file
\texttt{data.txt} on the disk. Write what appears on the \textbf{screen}.
"""

PARTS = [
    ("Part A -- Write then read", [
        'FILE *file = fopen("missing.txt", "r");\nif (file == NULL) printf("cannot open");\nelse { printf("open"); fclose(file); }',
        '~FILE *file = fopen("data.txt", "w");\nfprintf(file, "42");\nfclose(file);\nint value;\nfile = fopen("data.txt", "r");\nfscanf(file, "%d", &value);\nfclose(file);\nprintf("%d", value + 1);',
        'FILE *file = fopen("data.txt", "w");\nfprintf(file, "3 5 7");\nfclose(file);\nint value, sum = 0;\nfile = fopen("data.txt", "r");\nwhile (fscanf(file, "%d", &value) == 1) sum += value;\nfclose(file);\nprintf("%d", sum);',
    ]),
    ("Part B -- Modes w and a", [
        'FILE *file = fopen("data.txt", "w");\nfprintf(file, "1 ");\nfclose(file);\nfile = fopen("data.txt", "w");\nfprintf(file, "2 ");\nfclose(file);\nint value;\nfile = fopen("data.txt", "r");\nwhile (fscanf(file, "%d", &value) == 1) printf("%d ", value);\nfclose(file);',
        'FILE *file = fopen("data.txt", "w");\nfprintf(file, "1 ");\nfclose(file);\nfile = fopen("data.txt", "a");\nfprintf(file, "2 ");\nfclose(file);\nint value;\nfile = fopen("data.txt", "r");\nwhile (fscanf(file, "%d", &value) == 1) printf("%d ", value);\nfclose(file);',
    ]),
    ("Part C -- Character by character", [
        "FILE *file = fopen(\"data.txt\", \"w\");\nfor (char letter = 'A'; letter <= 'E'; letter++) fputc(letter, file);\nfclose(file);\nfile = fopen(\"data.txt\", \"r\");\nint symbol;\nwhile ((symbol = fgetc(file)) != EOF) printf(\"%c\", symbol + 1);\nfclose(file);",
        "~FILE *file = fopen(\"data.txt\", \"w\");\nfprintf(file, \"one\\ntwo\\nthree\\n\");\nfclose(file);\nint symbol, lines = 0;\nfile = fopen(\"data.txt\", \"r\");\nwhile ((symbol = fgetc(file)) != EOF) if (symbol == '\\n') lines++;\nfclose(file);\nprintf(\"%d\", lines);",
        "~FILE *file = fopen(\"data.txt\", \"w\");\nfprintf(file, \"Hello C\");\nfclose(file);\nint symbol, count = 0;\nfile = fopen(\"data.txt\", \"r\");\nwhile ((symbol = fgetc(file)) != EOF) count++;\nfclose(file);\nprintf(\"%d\", count);",
    ]),
    ("Part D -- Records", [
        '~FILE *file = fopen("data.txt", "w");\nfprintf(file, "Sara 15\\nAdam 9\\nLina 12\\n");\nfclose(file);\nchar name[20]; int mark, total = 0, count = 0;\nfile = fopen("data.txt", "r");\nwhile (fscanf(file, "%s %d", name, &mark) == 2) { total += mark; count++; }\nfclose(file);\nprintf("%d %d", count, total / count);',
        'FILE *file = fopen("data.txt", "w");\nfprintf(file, "Sara 15\\nAdam 9\\nLina 12\\n");\nfclose(file);\nchar name[20]; int mark;\nfile = fopen("data.txt", "r");\nwhile (fscanf(file, "%s %d", name, &mark) == 2)\n  if (mark >= 10) printf("%s ", name);\nfclose(file);',
    ]),
]
