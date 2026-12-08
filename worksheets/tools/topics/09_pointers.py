SLUG = "pointers"
DIR = "09_pointers"
FOOT = "Pointers"
TITLE = r"Pointers in C: \texttt{\&}~~\texttt{*}~~\texttt{->}"
PRELUDE = ""

SECTIONS = r"""
\sect{1. What is a pointer?}
Every variable lives in memory at an \textbf{address}. A \textbf{pointer} is a variable that stores an
\textbf{address} (it ``points to'' another variable).
\begin{tightlist}
  \item \lstinline`&value` gives the \textbf{address} of \texttt{value}.
  \item \lstinline`int *where = &value;` declares a pointer to an \texttt{int} and stores the address of \texttt{value}.
  \item \lstinline`*where` reads or changes the value \textbf{pointed to}: \lstinline`*where = 20;` changes \texttt{value}.
\end{tightlist}

\sect{2. Picture of memory (addresses are only an example)}
\begin{center}
\renewcommand{\arraystretch}{1.35}
\begin{tabular}{|l|c|c|c|}
  \hline
  \hd\textbf{Code} & \textbf{Name} & \textbf{Address} & \textbf{Content}\\ \hline
  \lstinline`int value = 10;`        & \texttt{value} & \texttt{1000} & \T 10\\ \hline
  \lstinline`int *where = &value;`   & \texttt{where} & \texttt{2000} & \F 1000 (address of \texttt{value})\\ \hline
  \lstinline`*where = 20;`           & \texttt{value} & \texttt{1000} & \T 20\\ \hline
\end{tabular}
\end{center}

\sect{3. Pointers and arrays}
\begin{center}
\renewcommand{\arraystretch}{1.3}
\begin{tabular}{|p{4.0cm}|p{12.6cm}|}
  \hline
  \hd\textbf{Code} & \textbf{Meaning} (with \lstinline`int data[3] = {10, 20, 30}; int *where = data;`)\\ \hline
  \lstinline`where = data;`                & An array name is the address of its first element.\\ \hline
  \lstinline`*(where + 1)` or \lstinline`where[1]` & The next element: \texttt{20}. \texttt{+1} moves by \textbf{one element}.\\ \hline
  \lstinline`where++;`                    & The pointer moves to the next element.\\ \hline
  \lstinline`thing->field`                & Field of a struct through a pointer, same as \lstinline`(*thing).field`.\\ \hline
\end{tabular}
\end{center}

\sect{4. Good to know}
\begin{tightlist}
  \item The \texttt{*} in a \textbf{declaration} makes a pointer; elsewhere it \textbf{follows} the pointer.
  \item A pointer that points nowhere should be \texttt{NULL}. Never use \lstinline`*where` if \texttt{where} is \texttt{NULL} or not initialized.
  \item A function gets a \textbf{copy} of its arguments. Give it the \textbf{address} (\lstinline`&value`) to let it change your variable.
\end{tightlist}
"""

PRACTICE_TITLE = "5. Practice: what does each program print?"
INTRO = r"""
Code is inside \lstinline`int main(void)`; functions are written before \texttt{main}. Addresses are never printed.
Write the exact output.
"""

PARTS = [
    ("Part A -- Address and value", [
        'int value = 10;\nint *where = &value;\nprintf("%d", *where);',
        'int value = 10;\nint *where = &value;\n*where = 20;\nprintf("%d", value);',
        '~int value = 5;\nint *first = &value, *second = &value;\n*first += 1;\n*second *= 2;\nprintf("%d", value);',
        'int left = 1, right = 2;\nint *where = &left;\nwhere = &right;\n*where = 9;\nprintf("%d %d", left, right);',
        '~int value = 3;\nint *where = &value;\nprintf("%d", *where * *where + 1);',
    ]),
    ("Part B -- Pointers and functions", [
        'void addTen(int number) { number += 10; }\n---\nint value = 1;\naddTen(value);\nprintf("%d", value);',
        'void addTen(int *number) { *number += 10; }\n---\nint value = 1;\naddTen(&value);\nprintf("%d", value);',
        'void swap(int *first, int *second) {\n  int saved = *first; *first = *second; *second = saved;\n}\n---\nint left = 4, right = 7;\nswap(&left, &right);\nprintf("%d %d", left, right);',
        'void minMax(int first, int second, int *small, int *big) {\n  *small = first < second ? first : second;\n  *big = first < second ? second : first;\n}\n---\nint low, high;\nminMax(8, 3, &low, &high);\nprintf("%d %d", low, high);',
    ]),
    ("Part C -- Pointers and arrays", [
        'int data[3] = {10, 20, 30};\nint *where = data;\nprintf("%d", *(where + 1));',
        'int data[3] = {10, 20, 30};\nint *where = data;\nwhere++;\nprintf("%d %d", *where, where[1]);',
        '~int data[4] = {1, 2, 3, 4}, sum = 0;\nfor (int *where = data; where < data + 4; where++) sum += *where;\nprintf("%d", sum);',
        'int data[5] = {5, 6, 7, 8, 9};\nint *first = &data[1], *last = &data[3];\nprintf("%d", (int)(last - first));',
        '~int data[3] = {1, 2, 3};\nint *where = data + 2;\n*where = 0;\n*(where - 1) = 5;\nprintf("%d %d %d", data[0], data[1], data[2]);',
    ]),
    ("Part D -- NULL, strings, structs, double pointers", [
        'int *where = NULL;\nif (where == NULL) printf("empty");\nelse printf("%d", *where);',
        "char word[] = \"pointer\";\nchar *letter = word;\nint length = 0;\nwhile (*letter != '\\0') { length++; letter++; }\nprintf(\"%d\", length);",
        'struct Box { int size; };\n---\nstruct Box crate = {3};\nstruct Box *where = &crate;\nwhere->size = 8;\nprintf("%d", crate.size);',
        'int value = 7;\nint *where = &value;\nint **whereWhere = &where;\n**whereWhere = 1;\nprintf("%d", value);',
    ]),
]
