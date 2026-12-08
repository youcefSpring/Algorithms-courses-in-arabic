SLUG = "loops"
DIR = "04_loops"
FOOT = "Loops"
TITLE = r"Loops in C: \texttt{for}~~\texttt{while}~~\texttt{do-while}"
PRELUDE = ""

SECTIONS = r"""
\sect{1. What is a loop?}
A \textbf{loop} repeats a block of code while a condition is \textbf{true}. Each repetition is called an
\textbf{iteration}. A loop needs: a start value, a condition, and a change that makes the condition false one day.

\sect{2. The three loops}
\begin{center}
\renewcommand{\arraystretch}{1.3}
\begin{tabular}{|p{1.8cm}|p{7.2cm}|>{\raggedright\arraybackslash}p{2.6cm}|>{\raggedright\arraybackslash}p{3.8cm}|}
  \hline
  \hd\textbf{Loop} & \textbf{Syntax} & \textbf{Test} & \textbf{Use it when}\\ \hline
  \texttt{for}      & \lstinline`for (start; condition; step) { ... }` & before each turn & you know the number of turns\\ \hline
  \texttt{while}    & \lstinline`while (condition) { ... }`            & before each turn & you repeat until something happens\\ \hline
  \texttt{do-while} & \lstinline`do { ... } while (condition);`        & after each turn  & the block must run \textbf{at least once}\\ \hline
\end{tabular}
\end{center}
Example: these three loops all print \texttt{1 2 3}
\begin{center}
\renewcommand{\arraystretch}{1.3}
\begin{tabular}{|p{1.8cm}|p{14.6cm}|}
  \hline
  \hd\textbf{Loop} & \textbf{Code}\\ \hline
  \texttt{for}      & \lstinline`for (int index = 1; index <= 3; index++) printf("%d ", index);`\\ \hline
  \texttt{while}    & \lstinline`int index = 1;  while (index <= 3) { printf("%d ", index); index++; }`\\ \hline
  \texttt{do-while} & \lstinline`int index = 1;  do { printf("%d ", index); index++; } while (index <= 3);`\\ \hline
\end{tabular}
\end{center}

\sect{3. Good to know}
\begin{tightlist}
  \item \lstinline`break;` leaves the loop at once. \lstinline`continue;` skips the rest of this turn and goes to the next one.
  \item If the condition never becomes false, the loop never stops (\textbf{infinite loop}).
  \item A \texttt{;} right after \lstinline`for (...)` or \lstinline`while (...)` makes an \textbf{empty} loop body.
  \item Count the turns carefully: \lstinline`index < 5` and \lstinline`index <= 5` differ by one turn.
\end{tightlist}
"""

PRACTICE_TITLE = "4. Practice: what does each program print?"
INTRO = r"""
Each piece of code is inside \lstinline`int main(void)` with \lstinline`#include <stdio.h>`.
Write the exact output in the right column.
"""

PARTS = [
    ("Part A -- for", [
        'for (int index = 1; index <= 5; index++)\n  printf("%d ", index);',
        'for (int index = 10; index > 0; index -= 3)\n  printf("%d ", index);',
        'int sum = 0;\nfor (int index = 1; index <= 4; index++) sum += index;\nprintf("%d", sum);',
        ('int index;\nfor (index = 0; index < 3; index++);\nprintf("%d", index);', "look at the ;"),
        'int product = 1;\nfor (int index = 1; index <= 5; index++) product *= index;\nprintf("%d", product);',
    ]),
    ("Part B -- while", [
        'int count = 3;\nwhile (count > 0) { printf("%d ", count); count--; }',
        'int number = 1;\nwhile (number < 50) number *= 3;\nprintf("%d", number);',
        'int value = 1234, digits = 0;\nwhile (value > 0) { value /= 10; digits++; }\nprintf("%d", digits);',
        'int value = 5;\nwhile (value < 5) printf("A");\nprintf("B");',
    ]),
    ("Part C -- do-while", [
        'int value = 5;\ndo { printf("A"); } while (value < 5);',
        'int count = 0;\ndo { count += 2; } while (count < 7);\nprintf("%d", count);',
        'int number = 345, sum = 0;\ndo { sum += number % 10; number /= 10; } while (number > 0);\nprintf("%d", sum);',
    ]),
    ("Part D -- break, continue, nested loops", [
        'for (int index = 1; index <= 10; index++) {\n  if (index == 4) break;\n  printf("%d ", index);\n}',
        'for (int index = 1; index <= 6; index++) {\n  if (index % 2 == 0) continue;\n  printf("%d ", index);\n}',
        'for (int row = 1; row <= 3; row++) {\n  for (int col = 1; col <= row; col++) printf("*");\n  printf("\\n");\n}',
        'for (int row = 1; row <= 2; row++)\n  for (int col = 1; col <= 3; col++) printf("%d", row * col);',
        'int total = 0;\nfor (int index = 0; index < 5; index++) {\n  if (index == 3) continue;\n  total += index;\n}\nprintf("%d", total);',
    ]),
]
