SLUG = "arrays_2d"
DIR = "06_arrays_2d"
FOOT = "2-D arrays"
TITLE = r"2-D Arrays in C: \texttt{int grid[2][3]}"
PRELUDE = ""

SECTIONS = r"""
\sect{1. What is a 2-D array?}
A \textbf{two-dimensional array} is a \textbf{table} (matrix) of values of the same type, with
\textbf{rows} and \textbf{columns}. An element is reached with two indexes: \lstinline`grid[row][col]`, both starting at \textbf{0}.
\begin{tightlist}
  \item \textbf{Declaration:} \lstinline`int grid[2][3];` gives 2 rows and 3 columns (6 elements).
  \item \textbf{Initialization:} \lstinline`int grid[2][3] = {{1, 2, 3}, {4, 5, 6}};` (one pair of braces per row).
  \item \textbf{Access:} \lstinline`grid[1][2]` is row 1, column 2, here the value \texttt{6}.
\end{tightlist}

\sect{2. Picture of \texttt{int grid[2][3] = \{\{1, 2, 3\}, \{4, 5, 6\}\};}}
\begin{center}
\renewcommand{\arraystretch}{1.4}
\begin{tabular}{|c|c|c|c|}
  \hline
  \hd & \textbf{col 0} & \textbf{col 1} & \textbf{col 2}\\ \hline
  \cellcolor{tealTint}\textbf{row 0} & \T\texttt{grid[0][0]} = 1 & \T\texttt{grid[0][1]} = 2 & \T\texttt{grid[0][2]} = 3\\ \hline
  \cellcolor{tealTint}\textbf{row 1} & \F\texttt{grid[1][0]} = 4 & \F\texttt{grid[1][1]} = 5 & \F\texttt{grid[1][2]} = 6\\ \hline
\end{tabular}
\end{center}

\sect{3. Visit every element: two nested loops}
\begin{ccode}
for (int row = 0; row < 2; row++) {          // outer loop: rows
    for (int col = 0; col < 3; col++)        // inner loop: columns
        printf("%d ", grid[row][col]);
    printf("\n");                           // new line after each row
}
\end{ccode}

\sect{4. Good to know}
\begin{tightlist}
  \item The \textbf{first} index is the row, the \textbf{second} is the column. Write \lstinline`grid[1][2]`, never \lstinline`grid[1, 2]`.
  \item In memory, rows are stored one after the other (row 0, then row 1, \dots).
  \item In a square matrix, the \textbf{main diagonal} is where \lstinline`row == col`.
\end{tightlist}
"""

PRACTICE_TITLE = "5. Practice: what does each program print?"
INTRO = r"""
Each piece of code is inside \lstinline`int main(void)` with \lstinline`#include <stdio.h>`.
Write the exact output (a \lstinline`"\n"` starts a new line).
"""

GRID = "int grid[2][3] = {{1, 2, 3}, {4, 5, 6}};\n"
SQUARE = "int square[3][3] = {{1, 2, 3}, {4, 5, 6}, {7, 8, 9}};\n"

PARTS = [
    ("Part A -- Access elements", [
        GRID + 'printf("%d", grid[1][2]);',
        GRID + 'printf("%d", grid[0][1] + grid[1][0]);',
        'int grid[2][3] = {{1}, {2, 3}};\nprintf("%d %d", grid[0][2], grid[1][1]);',
        "~" + GRID + 'grid[0][0] = grid[1][1] * 2;\nprintf("%d", grid[0][0]);',
    ]),
    ("Part B -- Rows and columns", [
        GRID + 'for (int row = 0; row < 2; row++) {\n  for (int col = 0; col < 3; col++) printf("%d ", grid[row][col]);\n  printf("\\n");\n}',
        GRID + 'int sum = 0;\nfor (int row = 0; row < 2; row++)\n  for (int col = 0; col < 3; col++) sum += grid[row][col];\nprintf("%d", sum);',
        GRID + 'for (int row = 0; row < 2; row++) {\n  int rowSum = 0;\n  for (int col = 0; col < 3; col++) rowSum += grid[row][col];\n  printf("%d ", rowSum);\n}',
        "~" + GRID + 'for (int col = 0; col < 3; col++)\n  printf("%d ", grid[0][col] + grid[1][col]);',
    ]),
    ("Part C -- Square matrices", [
        SQUARE + 'int trace = 0;\nfor (int index = 0; index < 3; index++) trace += square[index][index];\nprintf("%d", trace);',
        "~" + SQUARE + 'for (int index = 0; index < 3; index++)\n  printf("%d ", square[index][2 - index]);',
        SQUARE + 'for (int row = 0; row < 3; row++) {\n  for (int col = 0; col < 3; col++) printf("%d ", square[col][row]);\n  printf("\\n");\n}',
        SQUARE + 'int count = 0;\nfor (int row = 0; row < 3; row++)\n  for (int col = 0; col < 3; col++)\n    if (square[row][col] > 4) count++;\nprintf("%d", count);',
    ]),
    ("Part D -- Build and combine matrices", [
        'int unit[3][3];\nfor (int row = 0; row < 3; row++)\n  for (int col = 0; col < 3; col++) unit[row][col] = (row == col);\nprintf("%d %d", unit[1][1], unit[1][2]);',
        'int first[2][2] = {{1, 2}, {3, 4}};\nint second[2][2] = {{5, 6}, {7, 8}};\nfor (int row = 0; row < 2; row++)\n  for (int col = 0; col < 2; col++)\n    printf("%d ", first[row][col]+second[row][col]);',
        '~int first[2][2] = {{1, 2}, {3, 4}};\nint second[2][2] = {{5, 6}, {7, 8}};\nint cell = 0;\nfor (int step = 0; step < 2; step++) cell += first[0][step] * second[step][0];\nprintf("%d", cell);',
        '~int table[3][4] = {0};\nfor (int row = 0; row < 3; row++)\n  for (int col = 0; col < 4; col++) table[row][col] = row * 4 + col;\nprintf("%d %d", table[2][1], table[1][3]);',
    ]),
]
