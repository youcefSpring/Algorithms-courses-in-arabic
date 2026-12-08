SLUG = "arrays_1d"
DIR = "05_arrays_1d"
FOOT = "1-D arrays"
TITLE = r"1-D Arrays in C: \texttt{int data[5]}"
PRELUDE = ""

SECTIONS = r"""
\sect{1. What is an array?}
An \textbf{array} is a group of values of the \textbf{same type}, stored one after the other in memory, under
\textbf{one name}. Each value (element) is reached with its \textbf{index} (position), which starts at \textbf{0}.
\begin{tightlist}
  \item \textbf{Declaration:} \lstinline`int marks[5];` makes 5 boxes: \lstinline`marks[0]` \dots\ \lstinline`marks[4]`.
  \item \textbf{Initialization:} \lstinline`int marks[5] = {12, 8, 15, 10, 9};`
  \item \textbf{Access:} \lstinline`marks[2]` reads the third element; \lstinline`marks[2] = 20;` changes it.
\end{tightlist}

\sect{2. Picture of \texttt{int marks[5] = \{12, 8, 15, 10, 9\};}}
\begin{center}
\renewcommand{\arraystretch}{1.35}
\begin{tabular}{|l|c|c|c|c|c|}
  \hline
  \hd\textbf{Index} & 0 & 1 & 2 & 3 & 4\\ \hline
  \textbf{Value}    & \T 12 & \T 8 & \T 15 & \T 10 & \T 9\\ \hline
  \textbf{Element}  & \texttt{marks[0]} & \texttt{marks[1]} & \texttt{marks[2]} & \texttt{marks[3]} & \texttt{marks[4]}\\ \hline
\end{tabular}
\end{center}

\sect{3. Common patterns}
\begin{center}
\renewcommand{\arraystretch}{1.3}
\begin{tabular}{|p{2.0cm}|p{14.6cm}|}
  \hline
  \hd\textbf{Task} & \textbf{Code} (array \texttt{data} of size \texttt{SIZE})\\ \hline
  Visit all     & \lstinline`for (int index = 0; index < SIZE; index++) printf("%d ", data[index]);`\\ \hline
  Sum           & \lstinline`int sum = 0;  for (...) sum += data[index];`\\ \hline
  Maximum       & \lstinline`int best = data[0];  for (...) if (data[index] > best) best = data[index];`\\ \hline
\end{tabular}
\end{center}

\sect{4. Good to know}
\begin{tightlist}
  \item The last index is \textbf{size $-$ 1}. Reading \lstinline`marks[5]` in an array of 5 is an error that C does \textbf{not} detect.
  \item If you give fewer values than the size, the other elements are \textbf{0}: \lstinline`int values[4] = {3, 6};`
  \item You cannot copy an array with \texttt{=}; copy it element by element in a loop.
\end{tightlist}
"""

PRACTICE_TITLE = "5. Practice: what does each program print?"
INTRO = r"""
Each piece of code is inside \lstinline`int main(void)` with \lstinline`#include <stdio.h>`.
Write the exact output in the right column.
"""

PARTS = [
    ("Part A -- Access elements", [
        'int marks[5] = {12, 8, 15, 10, 9};\nprintf("%d", marks[2]);',
        'int marks[5] = {12, 8, 15, 10, 9};\nprintf("%d", marks[0] + marks[4]);',
        'int values[4] = {3, 6};\nprintf("%d %d", values[1], values[3]);',
        'int values[] = {5, 1, 4};\nvalues[1] = 9;\nprintf("%d", values[1] * 2);',
        '~int values[3] = {7, 2, 5};\nint position = 1;\nprintf("%d", values[position + 1]);',
    ]),
    ("Part B -- Loops over an array", [
        'int data[5] = {2, 4, 6, 8, 10};\nfor (int index = 0; index < 5; index++)\n  printf("%d ", data[index]);',
        'int data[4] = {1, 3, 5, 7};\nfor (int index = 3; index >= 0; index--)\n  printf("%d ", data[index]);',
        'int data[5] = {2, 4, 6, 8, 10}, sum = 0;\nfor (int index = 0; index < 5; index++) sum += data[index];\nprintf("%d", sum);',
        'int data[5] = {3, 8, 5, 12, 7}, evens = 0;\nfor (int index = 0; index < 5; index++)\n  if (data[index] % 2 == 0) evens++;\nprintf("%d", evens);',
    ]),
    ("Part C -- Classic algorithms", [
        'int data[5] = {4, 17, 9, 21, 3};\nint best = data[0];\nfor (int index = 1; index < 5; index++)\n  if (data[index] > best) best = data[index];\nprintf("%d", best);',
        'int data[5] = {6, 2, 9, 1, 5}, where = 0;\nfor (int index = 1; index < 5; index++)\n  if (data[index] < data[where]) where = index;\nprintf("%d", where);',
        'int data[5] = {4, 9, 2, 9, 7}, found = -1;\nfor (int index = 0; index < 5; index++)\n  if (data[index] == 9) { found = index; break; }\nprintf("%d", found);',
        '~int data[4] = {10, 15, 20, 30}, sum = 0;\nfor (int index = 0; index < 4; index++) sum += data[index];\nprintf("%.2f", sum / 4.0);',
    ]),
    ("Part D -- Change an array", [
        'int data[3] = {1, 2, 3};\nfor (int index = 0; index < 3; index++) data[index] *= 2;\nfor (int index = 0; index < 3; index++) printf("%d ", data[index]);',
        'int data[5] = {1, 2, 3, 4, 5}, saved;\nfor (int index = 0; index < 5 / 2; index++) {\n  saved = data[index];\n  data[index] = data[4 - index];\n  data[4 - index] = saved;\n}\nfor (int index = 0; index < 5; index++) printf("%d ", data[index]);',
        'int source[3] = {7, 8, 9}, copy[3];\nfor (int index = 0; index < 3; index++) copy[index] = source[index];\ncopy[0] = 0;\nprintf("%d %d", source[0], copy[0]);',
        '~int data[4] = {5, 6, 7, 8};\nfor (int index = 0; index < 3; index++) data[index] = data[index + 1];\nfor (int index = 0; index < 4; index++) printf("%d ", data[index]);',
    ]),
]
