SLUG = "recursion"
DIR = "11_recursion"
FOOT = "Recursion"
TITLE = r"Recursion in C: a function that calls itself"
PRELUDE = ""

SECTIONS = r"""
\sect{1. What is recursion?}
A \textbf{recursive function} is a function that \textbf{calls itself} on a smaller problem. It always has two parts:
\begin{tightlist}
  \item a \textbf{base case}: a simple case answered directly, \textbf{without} a new call (it stops the recursion);
  \item a \textbf{recursive case}: the function calls itself with a value \textbf{closer} to the base case.
\end{tightlist}
\begin{ccode}
int factorial(int number) {
    if (number <= 1) return 1;                 // base case
    return number * factorial(number - 1);     // recursive case
}
\end{ccode}

\sect{2. Trace of \texttt{factorial(4)}}
\begin{center}
\renewcommand{\arraystretch}{1.3}
\begin{tabular}{|c|l|l|c|}
  \hline
  \hd\textbf{Call} & \textbf{Going down (calls)} & \textbf{Coming back (returns)} & \textbf{Result}\\ \hline
  1 & \texttt{factorial(4)} = 4 * \texttt{factorial(3)} & 4 * 6  & \T 24\\ \hline
  2 & \texttt{factorial(3)} = 3 * \texttt{factorial(2)} & 3 * 2  & \T 6\\ \hline
  3 & \texttt{factorial(2)} = 2 * \texttt{factorial(1)} & 2 * 1  & \T 2\\ \hline
  4 & \texttt{factorial(1)}: base case                   & 1      & \F 1\\ \hline
\end{tabular}
\end{center}

\sect{3. Good to know}
\begin{tightlist}
  \item Without a base case (or if it is never reached) the calls never stop: the program crashes (\textbf{stack overflow}).
  \item Each call has its \textbf{own} copy of the parameters and local variables.
  \item Code written \textbf{before} the recursive call runs while going down; code written \textbf{after} it runs while coming back
        (in reverse order).
\end{tightlist}
"""

PRACTICE_TITLE = "4. Practice: what does each program print?"
INTRO = r"""
The calls are inside \lstinline`int main(void)`; the functions are written before \texttt{main}.
Write the exact output.
"""

PARTS = [
    ("Part A -- Return a value", [
        'int factorial(int number) {\n  if (number <= 1) return 1;\n  return number * factorial(number - 1);\n}\n---\nprintf("%d", factorial(4));',
        '~int sumTo(int number) {\n  if (number == 0) return 0;\n  return number + sumTo(number - 1);\n}\n---\nprintf("%d", sumTo(5));',
        '~int power(int base, int exponent) {\n  if (exponent == 0) return 1;\n  return base * power(base, exponent - 1);\n}\n---\nprintf("%d", power(3, 4));',
        'int fibonacci(int rank) {\n  if (rank < 2) return rank;\n  return fibonacci(rank - 1) + fibonacci(rank - 2);\n}\n---\nprintf("%d", fibonacci(6));',
    ]),
    ("Part B -- Order of printing", [
        'void down(int number) {\n  if (number == 0) return;\n  printf("%d ", number);\n  down(number - 1);\n}\n---\ndown(3);',
        'void up(int number) {\n  if (number == 0) return;\n  up(number - 1);\n  printf("%d ", number);\n}\n---\nup(3);',
        '~void both(int number) {\n  if (number == 0) return;\n  printf("%d ", number);\n  both(number - 1);\n  printf("%d ", number);\n}\n---\nboth(2);',
        '~void stars(int count) {\n  if (count == 0) { printf("\\n"); return; }\n  printf("*");\n  stars(count - 1);\n}\n---\nstars(3); stars(1);',
    ]),
    ("Part C -- Numbers", [
        '~int digitSum(int number) {\n  if (number < 10) return number;\n  return number % 10 + digitSum(number / 10);\n}\n---\nprintf("%d", digitSum(4721));',
        '~int countDigits(int number) {\n  if (number < 10) return 1;\n  return 1 + countDigits(number / 10);\n}\n---\nprintf("%d", countDigits(90210));',
        'int gcd(int first, int second) {\n  if (second == 0) return first;\n  return gcd(second, first % second);\n}\n---\nprintf("%d", gcd(48, 18));',
        'void binary(int number) {\n  if (number > 1) binary(number / 2);\n  printf("%d", number % 2);\n}\n---\nbinary(6);',
        'void reversed(int number) {\n  printf("%d", number % 10);\n  if (number >= 10) reversed(number / 10);\n}\n---\nreversed(123);',
    ]),
    ("Part D -- Arrays and strings", [
        '~int sumArray(int data[], int size) {\n  if (size == 0) return 0;\n  return data[size - 1] + sumArray(data, size - 1);\n}\n---\nint values[4] = {2, 4, 6, 8};\nprintf("%d", sumArray(values, 4));',
        "int length(char text[], int index) {\n  if (text[index] == '\\0') return 0;\n  return 1 + length(text, index + 1);\n}\n---\nprintf(\"%d\", length(\"recursion\", 0));",
        'int calls = 0;\nint fibonacci(int rank) {\n  calls++;\n  if (rank < 2) return rank;\n  return fibonacci(rank - 1) + fibonacci(rank - 2);\n}\n---\nfibonacci(4);\nprintf("%d", calls);',
    ]),
]
