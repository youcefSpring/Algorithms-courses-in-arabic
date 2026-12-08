SLUG = "variables"
DIR = "01_variables"
FOOT = "Variables"
TITLE = r"Variables in C: \texttt{int}~~\texttt{float}~~\texttt{char}"
PRELUDE = ""

SECTIONS = r"""
\sect{1. What is a variable?}
A \textbf{variable} is a named box in memory that stores \textbf{one value}. The value can change while the program runs.
\begin{tightlist}
  \item \textbf{Declaration:} give a type and a name: \lstinline`int age;`
  \item \textbf{Initialization:} give a first value at declaration: \lstinline`int age = 19;`
  \item \textbf{Assignment:} put a new value in the box: \lstinline`age = 20;` (the old value is lost).
\end{tightlist}

\sect{2. Basic types}
\begin{center}
\renewcommand{\arraystretch}{1.3}
\begin{tabular}{|p{1.6cm}|p{6.2cm}|>{\centering\arraybackslash}p{2.6cm}|p{3.8cm}|}
  \hline
  \hd\textbf{Type} & \textbf{Stores} & \textbf{printf format} & \textbf{Example}\\ \hline
  \texttt{int}    & whole numbers                    & \texttt{\%d}    & \lstinline`int count = -5;`\\ \hline
  \texttt{float}  & decimal numbers                  & \texttt{\%f}    & \lstinline`float price = 2.5;`\\ \hline
  \texttt{double} & decimal numbers, more precise    & \texttt{\%f}    & \lstinline`double pi = 3.14159;`\\ \hline
  \texttt{char}   & one character (a small number)   & \texttt{\%c} or \texttt{\%d} & \lstinline`char grade = 'A';`\\ \hline
\end{tabular}
\end{center}
\texttt{\%.2f} prints a decimal number with 2 digits after the point: \lstinline`printf("%.2f", 3.14159);` prints \texttt{3.14}.

\sect{3. Naming rules and operators}
\begin{tightlist}
  \item A name uses letters, digits and \texttt{\_}, does not start with a digit, and is not a keyword
        (\texttt{int}, \texttt{if}, \dots). C is case-sensitive: \texttt{total} and \texttt{Total} are two variables.
  \item Arithmetic: \texttt{+ - * /} and \texttt{\%} (remainder). Short forms: \lstinline`count += 3;` means
        \lstinline`count = count + 3;` and \lstinline`count++;` adds 1.
\end{tightlist}

\sect{4. Good to know}
\begin{tightlist}
  \item \textbf{Integer division:} \lstinline`7 / 2` gives \texttt{3} (the decimal part is cut).
        Use a decimal number to get \texttt{3.5}: \lstinline`7 / 2.0`.
  \item A variable that is declared but not initialized contains an \textbf{unknown} value. Always initialize.
  \item \lstinline`number++` gives the old value then adds 1; \lstinline`++number` adds 1 first.
  \item A \texttt{char} is stored as a number (ASCII code): \lstinline`'A'` is \texttt{65}, \lstinline`'a'` is \texttt{97}.
\end{tightlist}
"""

PRACTICE_TITLE = "5. Practice: what does each program print?"
INTRO = r"""
Each piece of code is inside \lstinline`int main(void)` with \lstinline`#include <stdio.h>`.
Write the exact output in the right column.
"""

PARTS = [
    ("Part A -- Declare, assign, print", [
        'int age = 19;\nprintf("%d", age);',
        'float price = 2.5;\nprintf("%.1f", price);',
        "char grade = 'B';\nprintf(\"%c\", grade);",
        'int score = 10;\nscore = 25;\nprintf("%d", score);',
        '~int first = 4, second = 7;\nprintf("%d", first + second);',
    ]),
    ("Part B -- Arithmetic", [
        'printf("%d", 7 / 2);',
        'printf("%d", 7 % 2);',
        'printf("%.1f", 7 / 2.0);',
        'int total = 17;\nprintf("%d %d", total / 5, total % 5);',
        ('float average = (12 + 15) / 2;\nprintf("%.1f", average);', "careful!"),
        '~int count = 5;\ncount += 3;\ncount *= 2;\nprintf("%d", count);',
    ]),
    ("Part C -- Changing values", [
        '~int value = 3;\nvalue = value * value + 1;\nprintf("%d", value);',
        'int left = 1, right = 2;\nleft = right;\nright = left;\nprintf("%d %d", left, right);',
        'int left = 1, right = 2, saved;\nsaved = left;\nleft = right;\nright = saved;\nprintf("%d %d", left, right);',
        'int number = 5;\nprintf("%d ", number++);\nprintf("%d", number);',
        'int number = 5;\nprintf("%d ", ++number);\nprintf("%d", number);',
    ]),
    ("Part D -- Characters and conversions", [
        "char letter = 'A';\nprintf(\"%d\", letter);",
        "char letter = 'A';\nletter = letter + 2;\nprintf(\"%c\", letter);",
        "char digit = '7';\nprintf(\"%d\", digit - '0');",
        'int whole = 3.99;\nprintf("%d", whole);',
        'float ratio = 1 / 4;\nprintf("%.2f", ratio);',
        '~float ratio = 1.0 / 4;\nprintf("%.2f", ratio);',
    ]),
]
