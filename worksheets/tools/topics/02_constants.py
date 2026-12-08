SLUG = "constants"
DIR = "02_constants"
FOOT = "Constants"
TITLE = r"Constants in C: \texttt{\#define}~~\texttt{const}~~\texttt{enum}"
PRELUDE = ""

SECTIONS = r"""
\sect{1. What is a constant?}
A \textbf{constant} is a value that \textbf{cannot change} while the program runs. Use it for fixed values
(number of days in a week, a tax rate, a maximum size). By convention, constant names are written in \textbf{UPPERCASE}.

\sect{2. Ways to write constants}
\begin{center}
\renewcommand{\arraystretch}{1.3}
\begin{tabular}{|p{2.6cm}|p{5.0cm}|p{6.6cm}|}
  \hline
  \hd\textbf{Kind} & \textbf{Example} & \textbf{Note}\\ \hline
  \texttt{\#define}     & \lstinline`#define MAX 100`        & Text replacement before compiling. No \texttt{=} and no \texttt{;}\\ \hline
  \texttt{const}        & \lstinline`const int DAYS = 7;`    & A typed variable that is read-only.\\ \hline
  \texttt{enum}         & \lstinline`enum { RED, GREEN };`   & Named integer constants: 0, 1, 2, \dots\\ \hline
  Literal               & \lstinline`42  3.14  'A'  "Hi"`    & A value written directly in the code.\\ \hline
  Hexadecimal           & \lstinline`0x1F`                   & Base 16: \texttt{0x1F} = 31.\\ \hline
\end{tabular}
\end{center}

\sect{3. Escape sequences (special characters)}
\begin{center}
\renewcommand{\arraystretch}{1.2}
\begin{tabular}{|c|c|c|c|c|c|c|}
  \hline
  \hd\textbf{Write} & \texttt{\textbackslash n} & \texttt{\textbackslash t} & \texttt{\textbackslash\textbackslash} &
      \texttt{\textbackslash "} & \texttt{\textbackslash 0} & \texttt{\%\%} (in printf)\\ \hline
  \textbf{Means} & new line & tab & \texttt{\textbackslash} & \texttt{"} & end of string & \texttt{\%}\\ \hline
\end{tabular}
\end{center}

\sect{4. Good to know}
\begin{tightlist}
  \item Changing a constant is an \textbf{error}: \lstinline`DAYS = 8;` does not compile.
  \item \texttt{\#define} copies text: with \lstinline`#define SUM 2 + 3`, the code \lstinline`SUM * 2` becomes
        \lstinline`2 + 3 * 2`. Put parentheses: \lstinline`#define SUM (2 + 3)`.
  \item In an \texttt{enum}, values start at 0 and grow by 1, unless you give a value.
\end{tightlist}
"""

PRACTICE_TITLE = "5. Practice: what does each program print?"
INTRO = r"""
Code is inside \lstinline`int main(void)` with \lstinline`#include <stdio.h>`; \texttt{\#define} and \texttt{enum}
lines are written before \texttt{main}. Write the exact output.
"""

PARTS = [
    ("Part A -- define and const", [
        '#define MAX 100\n---\nprintf("%d", MAX);',
        'const int DAYS = 7;\nprintf("%d", DAYS * 2);',
        '#define PI 3.14\n---\nprintf("%.2f", PI * 2);',
        'const float TAX = 0.2;\nfloat price = 50;\nprintf("%.1f", price + price * TAX);',
        '#define GREETING "Hello"\n---\nprintf("%s!", GREETING);',
        'const int LIMIT = 10;\nprintf("%d", LIMIT / 3);',
    ]),
    ("Part B -- Literals and escape sequences", [
        'printf("%d", 0x1F);',
        "printf(\"%d\", 'a');",
        "printf(\"%c%c\", 'O', 'K');",
        'printf("A\\nB");',
        'printf("say \\"hi\\"");',
        'printf("50%%");',
        'printf("C:\\\\temp");',
    ]),
    ("Part C -- define is text replacement", [
        '#define SUM 2 + 3\n---\nprintf("%d", SUM * 2);',
        '#define SUM (2 + 3)\n---\nprintf("%d", SUM * 2);',
        '#define WIDTH 4\n#define HEIGHT 3\n#define AREA (WIDTH * HEIGHT)\n---\nprintf("%d", AREA);',
        '#define HALF 10 / 2\n---\nprintf("%d", 100 / HALF);',
    ]),
    ("Part D -- enum", [
        'enum { RED, GREEN, BLUE };\n---\nprintf("%d %d", GREEN, BLUE);',
        'enum { MON = 1, TUE, WED };\n---\nprintf("%d", WED);',
        'enum { SMALL = 10, LARGE = 50 };\n---\nprintf("%d", LARGE - SMALL);',
        'enum Level { LOW, MEDIUM = 5, HIGH };\n---\nprintf("%d %d", LOW, HIGH);',
        'enum { OFF, ON };\n---\nint lamp = ON;\nprintf("%d", !lamp);',
    ]),
]
