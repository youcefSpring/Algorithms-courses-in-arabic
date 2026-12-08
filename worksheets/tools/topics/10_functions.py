SLUG = "functions"
DIR = "10_functions"
FOOT = "Functions"
TITLE = r"Functions in C: \texttt{return}~~\texttt{void}~~parameters"
PRELUDE = ""

SECTIONS = r"""
\sect{1. What is a function?}
A \textbf{function} is a named block of code that does \textbf{one job}. You write it once and \textbf{call} it
as many times as you need. It can receive values (\textbf{parameters}) and give back one value (\textbf{return}).

\sect{2. Parts of a function}
\begin{center}
\renewcommand{\arraystretch}{1.3}
\begin{tabular}{|p{2.4cm}|p{6.6cm}|p{7.0cm}|}
  \hline
  \hd\textbf{Part} & \textbf{In} \lstinline`int add(int first, int second)` & \textbf{Meaning}\\ \hline
  Return type    & \texttt{int}                         & type of the result (\texttt{void} = no result)\\ \hline
  Name           & \texttt{add}                         & used to call the function\\ \hline
  Parameters     & \texttt{int first, int second}       & values received (\texttt{void} = none)\\ \hline
  Body           & \lstinline`{ return first + second; }` & the code; \texttt{return} sends back the result\\ \hline
  Call           & \lstinline`int total = add(3, 4);`   & runs the function with \textbf{arguments} 3 and 4\\ \hline
  Prototype      & \lstinline`int add(int first, int second);` & announces a function written later\\ \hline
\end{tabular}
\end{center}

\sect{3. Example}
\begin{ccode}
int square(int number) {          // receives one int, returns one int
    return number * number;
}
void sayHello(void) {             // receives nothing, returns nothing
    printf("Hello\n");
}
\end{ccode}

\sect{4. Good to know}
\begin{tightlist}
  \item Arguments are passed \textbf{by value}: the function works on a \textbf{copy}. An array is the exception:
        the function receives its address, so it can change the elements.
  \item \texttt{return} ends the function at once. A variable declared inside a function is \textbf{local}: it exists only there.
  \item A \texttt{static} local variable keeps its value between calls.
\end{tightlist}
"""

PRACTICE_TITLE = "5. Practice: what does each program print?"
INTRO = r"""
The calls are inside \lstinline`int main(void)`; the functions are written before \texttt{main}.
Only \texttt{printf} is used from the library. Write the exact output.
"""

PARTS = [
    ("Part A -- Call and return", [
        'int square(int number) { return number * number; }\n---\nprintf("%d", square(5));',
        '~int add(int first, int second) { return first + second; }\n---\nprintf("%d", add(3, add(1, 2)));',
        '~void greet(void) { printf("Hi "); }\n---\ngreet();\ngreet();',
        '~int twice(int number) { return 2 * number; }\n---\nprintf("%d", twice(twice(3)));',
        '~int biggest(int first, int second) {\n  if (first > second) return first;\n  return second;\n}\n---\nprintf("%d", biggest(4, 9));',
    ]),
    ("Part B -- Useful little functions", [
        'int isEven(int number) { return number % 2 == 0; }\n---\nprintf("%d %d", isEven(10), isEven(7));',
        '~int absolute(int number) {\n  return number < 0 ? -number : number;\n}\n---\nprintf("%d", absolute(-12));',
        '~int sumTo(int limit) {\n  int total = 0;\n  for (int index = 1; index <= limit; index++) total += index;\n  return total;\n}\n---\nprintf("%d", sumTo(5));',
        '~int power(int base, int exponent) {\n  int result = 1;\n  for (int step = 0; step < exponent; step++) result *= base;\n  return result;\n}\n---\nprintf("%d", power(2, 5));',
    ]),
    ("Part C -- Copies, scope, static", [
        'void change(int number) { number = 99; }\n---\nint value = 1;\nchange(value);\nprintf("%d", value);',
        'int counter = 0;\nvoid tick(void) { counter++; }\n---\ntick(); tick(); tick();\nprintf("%d", counter);',
        'int value = 5;\nvoid show(void) { int value = 8; printf("%d ", value); }\n---\nshow();\nprintf("%d", value);',
        'void count(void) {\n  static int calls = 0;\n  calls++;\n  printf("%d ", calls);\n}\n---\ncount(); count(); count();',
        'void count(void) {\n  int calls = 0;\n  calls++;\n  printf("%d ", calls);\n}\n---\ncount(); count(); count();',
    ]),
    ("Part D -- Functions and arrays", [
        'int sumArray(int data[], int size) {\n  int total = 0;\n  for (int index = 0; index < size; index++) total += data[index];\n  return total;\n}\n---\nint marks[4] = {5, 10, 15, 20};\nprintf("%d", sumArray(marks, 4));',
        'void reset(int data[], int size) {\n  for (int index = 0; index < size; index++) data[index] = 0;\n}\n---\nint marks[3] = {7, 8, 9};\nreset(marks, 3);\nprintf("%d", marks[1]);',
        'int isPrime(int number) {\n  if (number < 2) return 0;\n  for (int factor = 2; factor * factor <= number; factor++)\n    if (number % factor == 0) return 0;\n  return 1;\n}\n---\nprintf("%d %d %d", isPrime(7), isPrime(9), isPrime(1));',
    ]),
]
