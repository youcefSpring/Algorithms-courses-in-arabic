SLUG = "conditions"
DIR = "03_conditions"
FOOT = "Conditions"
TITLE = r"Conditions in C: \texttt{if}~~\texttt{else}~~\texttt{switch}~~\texttt{?:}"
PRELUDE = ""

SECTIONS = r"""
\sect{1. What is a condition?}
A \textbf{condition} is a test that is \textbf{true} (not 0) or \textbf{false} (0). It lets the program choose
which code to run. Conditions use comparison operators:
\begin{center}
\renewcommand{\arraystretch}{1.25}
\begin{tabular}{|c|c|c|c|c|c|}
  \hline
  \hd \texttt{==} & \texttt{!=} & \texttt{<} & \texttt{>} & \texttt{<=} & \texttt{>=}\\ \hline
  equal & not equal & less & greater & less or equal & greater or equal\\ \hline
\end{tabular}
\end{center}

\sect{2. The instructions}
\begin{center}
\renewcommand{\arraystretch}{1.3}
\begin{tabular}{|p{2.3cm}|p{7.6cm}|>{\raggedright\arraybackslash}p{4.9cm}|}
  \hline
  \hd\textbf{Instruction} & \textbf{Syntax} & \textbf{Runs}\\ \hline
  \texttt{if}         & \lstinline`if (cond) { ... }`                   & the block only if \texttt{cond} is true\\ \hline
  \texttt{if else}    & \lstinline`if (cond) { A } else { B }`          & A if true, otherwise B\\ \hline
  \texttt{else if}    & \lstinline`if (c1) {A} else if (c2) {B} else {C}` & the first block whose test is true\\ \hline
  \texttt{switch}     & \lstinline`switch (x) { case 1: ... break; }`   & the \texttt{case} equal to the value\\ \hline
  \texttt{? :}        & \lstinline`max = (a > b) ? a : b;`              & gives one of two values\\ \hline
\end{tabular}
\end{center}

\sect{3. Good to know}
\begin{tightlist}
  \item \texttt{=} \textbf{assigns}, \texttt{==} \textbf{compares}. \lstinline`if (value = 0)` puts 0 in \texttt{value} and is always false.
  \item Without braces, \texttt{if} controls \textbf{only the next instruction}.
  \item In \texttt{switch}, without \texttt{break} the program \textbf{continues into the next case} (fall-through).
        \texttt{default} runs when no case matches. \texttt{case} values must be constants (\texttt{int} or \texttt{char}).
  \item In an \texttt{else if} chain, only the \textbf{first} true test runs: order the tests carefully.
\end{tightlist}
"""

PRACTICE_TITLE = "4. Practice: what does each program print?"
INTRO = r"""
Each piece of code is inside \lstinline`int main(void)` with \lstinline`#include <stdio.h>`.
Write the exact output in the right column.
"""

PARTS = [
    ("Part A -- if and else", [
        'int age = 15;\nif (age >= 18) printf("adult");\nelse printf("minor");',
        'int temp = 30;\nif (temp > 25) printf("hot ");\nprintf("day");',
        'int temp = 20;\nif (temp > 25) printf("hot ");\nprintf("day");',
        'int number = 7;\nif (number % 2 == 0) printf("even");\nelse printf("odd");',
        '~int value = 5;\nif (value > 1 && value < 10) printf("in");\nelse printf("out");',
    ]),
    ("Part B -- else if and nested if", [
        'int mark = 14;\nif (mark >= 16) printf("A");\nelse if (mark >= 12) printf("B");\nelse printf("C");',
        'int mark = 18;\nif (mark >= 10) printf("pass");\nelse if (mark >= 16) printf("excellent");',
        'int number = 0;\nif (number > 0) printf("positive");\nelse if (number < 0) printf("negative");\nelse printf("zero");',
        'int age = 20, hasTicket = 0;\nif (age >= 18) {\n  if (hasTicket) printf("enter");\n  else printf("buy ticket");\n}',
    ]),
    ("Part C -- switch", [
        'int day = 3;\nswitch (day) {\n  case 1: printf("Mon"); break;\n  case 3: printf("Wed"); break;\n  default: printf("?");\n}',
        ('int level = 2;\nswitch (level) {\n  case 1: printf("A");\n  case 2: printf("B");\n  case 3: printf("C"); break;\n  default: printf("D");\n}', "no break!"),
        '~int choice = 9;\nswitch (choice) {\n  case 1: printf("start"); break;\n  default: printf("unknown");\n}',
        "~char operation = '*';\nswitch (operation) {\n  case '+': printf(\"%d\", 6 + 3); break;\n  case '*': printf(\"%d\", 6 * 3); break;\n}",
    ]),
    ("Part D -- Ternary operator and traps", [
        'int left = 8, right = 5;\nint biggest = (left > right) ? left : right;\nprintf("%d", biggest);',
        '~int count = 1;\nprintf("%d %s", count, count == 1 ? "item" : "items");',
        ('int value = 5;\nif (value = 0) printf("zero");\nelse printf("not zero");', "= or == ?"),
        '~int number = 15;\nif (number % 3 == 0 && number % 5 == 0) printf("FizzBuzz");\nelse if (number % 3 == 0) printf("Fizz");\nelse printf("%d", number);',
        'int value = 3;\nif (value > 5)\n  printf("big ");\n  printf("number");',
    ]),
]
