SLUG = "strings"
DIR = "07_strings"
FOOT = "Strings"
TITLE = r"Strings in C: \texttt{char word[] = \textquotedbl Hello\textquotedbl}"
PRELUDE = ""

SECTIONS = r"""
\sect{1. What is a string?}
A \textbf{string} is an \textbf{array of characters} that ends with the special character \lstinline`'\0'`
(the \textbf{null character}, value 0). This end mark tells where the text stops.
\begin{tightlist}
  \item \lstinline`char word[] = "Hello";` makes an array of \textbf{6} chars: 5 letters + \lstinline`'\0'`.
  \item \lstinline`char name[10] = "Ali";` reserves 10 chars; only 4 are used (\texttt{A l i \textbackslash 0}).
  \item Print with \texttt{\%s}: \lstinline`printf("%s", word);` \quad One character: \lstinline`word[0]` is \lstinline`'H'`.
\end{tightlist}

\sect{2. Picture of \texttt{char word[] = "Hello";}}
\begin{center}
\renewcommand{\arraystretch}{1.35}
\begin{tabular}{|l|c|c|c|c|c|c|}
  \hline
  \hd\textbf{Index} & 0 & 1 & 2 & 3 & 4 & 5\\ \hline
  \textbf{Char}     & \T\texttt{'H'} & \T\texttt{'e'} & \T\texttt{'l'} & \T\texttt{'l'} & \T\texttt{'o'} & \F\texttt{'\textbackslash 0'}\\ \hline
  \textbf{Code}     & 72 & 101 & 108 & 108 & 111 & 0\\ \hline
\end{tabular}
\end{center}

\sect{3. Walk through a string (without any library function)}
\begin{ccode}
int length = 0;
while (word[length] != '\0')     // stop at the end mark
    length++;                    // length of "Hello" is 5
\end{ccode}
Useful facts: lowercase to uppercase is \lstinline`letter - 32` (\lstinline`'a'` = 97, \lstinline`'A'` = 65);
a digit character to its value is \lstinline`digit - '0'`.

\sect{4. Good to know}
\begin{tightlist}
  \item \lstinline`'A'` (single quotes) is one \texttt{char}; \lstinline`"A"` (double quotes) is a string of 2 chars.
  \item You cannot copy a string with \texttt{=} or compare two strings with \texttt{==}: use a loop, character by character.
  \item Always keep room for the \lstinline`'\0'`, and put it at the end when you build a string yourself.
\end{tightlist}
"""

PRACTICE_TITLE = "5. Practice: what does each program print?"
INTRO = r"""
Each piece of code is inside \lstinline`int main(void)` with \lstinline`#include <stdio.h>`. No library function
except \texttt{printf} is used. Write the exact output.
"""

PARTS = [
    ("Part A -- Characters of a string", [
        'char word[] = "Hello";\nprintf("%c", word[1]);',
        "char word[] = \"Hello\";\nword[0] = 'J';\nprintf(\"%s\", word);",
        "char word[] = \"Hello\";\nprintf(\"%d\", word[5] == '\\0');",
        '~char word[10] = "Hi";\nprintf("[%s]", word);',
        "char word[] = \"Hello\";\nword[2] = '\\0';\nprintf(\"%s\", word);",
    ]),
    ("Part B -- Count and walk", [
        "char word[] = \"Hello\";\nint length = 0;\nwhile (word[length] != '\\0') length++;\nprintf(\"%d\", length);",
        "char word[] = \"programming\";\nint vowels = 0;\nfor (int index = 0; word[index] != '\\0'; index++) {\n  char letter = word[index];\n  if (letter == 'a' || letter == 'o' || letter == 'i') vowels++;\n}\nprintf(\"%d\", vowels);",
        "char text[] = \"I love C code\";\nint words = 1;\nfor (int index = 0; text[index] != '\\0'; index++)\n  if (text[index] == ' ') words++;\nprintf(\"%d\", words);",
        "char word[] = \"abc\";\nint length = 0;\nwhile (word[length] != '\\0') length++;\nfor (int index = length - 1; index >= 0; index--) printf(\"%c\", word[index]);",
    ]),
    ("Part C -- Change and build strings", [
        "char word[] = \"hello\";\nfor (int index = 0; word[index] != '\\0'; index++)\n  if (word[index] >= 'a' && word[index] <= 'z') word[index] -= 32;\nprintf(\"%s\", word);",
        "char text[] = \"my file name\";\nfor (int index = 0; text[index] != '\\0'; index++)\n  if (text[index] == ' ') text[index] = '_';\nprintf(\"%s\", text);",
        "char source[] = \"cat\", copy[10];\nint index = 0;\nwhile (source[index] != '\\0') { copy[index] = source[index]; index++; }\ncopy[index] = '\\0';\ncopy[0] = 'b';\nprintf(\"%s %s\", source, copy);",
        "~char first[20] = \"Good\", second[] = \"Day\";\nint end = 0, index = 0;\nwhile (first[end] != '\\0') end++;\nwhile (second[index] != '\\0') first[end++] = second[index++];\nfirst[end] = '\\0';\nprintf(\"%s\", first);",
    ]),
    ("Part D -- Compare and convert", [
        "char first[] = \"cat\", second[] = \"car\";\nint index = 0;\nwhile (first[index] != '\\0' && first[index] == second[index]) index++;\nprintf(\"%d\", first[index] == second[index]);",
        "char word[] = \"level\";\nint left = 0, right = 4, same = 1;\nwhile (left < right)\n  if (word[left++] != word[right--]) same = 0;\nprintf(\"%s\", same ? \"palindrome\" : \"no\");",
        "~char text[] = \"banana\";\nint count = 0;\nfor (int index = 0; text[index] != '\\0'; index++)\n  if (text[index] == 'a') count++;\nprintf(\"%d\", count);",
        "char digits[] = \"123\";\nint number = 0;\nfor (int index = 0; digits[index] != '\\0'; index++)\n  number = number * 10 + (digits[index] - '0');\nprintf(\"%d\", number + 1);",
    ]),
]
