SLUG = "structs"
DIR = "08_structs"
FOOT = "Structures"
TITLE = r"Structures in C: \texttt{struct}~~\texttt{typedef}~~\texttt{.}"
PRELUDE = """typedef struct { int posX; int posY; } Point;
typedef struct { char name[12]; int age; float mark; } Student;"""

SECTIONS = r"""
\sect{1. What is a structure?}
A \textbf{structure} (\texttt{struct}) groups several values, possibly of \textbf{different types}, under one name.
Each value is a \textbf{field} (member). It describes one ``thing'': a point, a student, a date\dots
\begin{tightlist}
  \item \textbf{Define} the type: \lstinline`struct Date { int day; int month; int year; };`
  \item \textbf{Declare} a variable and give values: \lstinline`struct Date today = {7, 12, 2026};`
  \item \textbf{Access} a field with a dot: \lstinline`today.year` \quad change it: \lstinline`today.day = 8;`
\end{tightlist}

\sect{2. Syntax summary}
\begin{center}
\renewcommand{\arraystretch}{1.3}
\begin{tabular}{|p{3.2cm}|p{11.0cm}|}
  \hline
  \hd\textbf{Action} & \textbf{Code}\\ \hline
  Short name (typedef) & \lstinline`typedef struct { int posX; int posY; } Point;`  then \lstinline`Point corner;`\\ \hline
  Copy all fields     & \lstinline`Point other = corner;` (each field is copied)\\ \hline
  Array of structs    & \lstinline`Point path[3];` \quad \lstinline`path[2].posX = 5;`\\ \hline
  Struct inside struct & \lstinline`person.birth.year` (a field that is itself a struct)\\ \hline
  Pointer to struct    & \lstinline`Point *where = &corner;` \quad \lstinline`where->posX` means \lstinline`(*where).posX`\\ \hline
\end{tabular}
\end{center}

\sect{3. Types used in the exercises (written before \texttt{main})}
\begin{ccode}
typedef struct { int posX; int posY; } Point;
typedef struct { char name[12]; int age; float mark; } Student;
\end{ccode}

\sect{4. Good to know}
\begin{tightlist}
  \item Do not forget the \texttt{;} after the closing brace of a \texttt{struct} definition.
  \item A struct passed to a function is \textbf{copied}: changes inside the function do not affect the original.
  \item You can assign a whole struct with \texttt{=}, but you cannot compare two structs with \texttt{==}: compare field by field.
\end{tightlist}
"""

PRACTICE_TITLE = "5. Practice: what does each program print?"
INTRO = r"""
Code is inside \lstinline`int main(void)`; functions and new types are written before \texttt{main}.
\texttt{Point} and \texttt{Student} are the types of section 3. Write the exact output.
"""

PARTS = [
    ("Part A -- Fields", [
        'Point corner = {3, 4};\nprintf("%d", corner.posX + corner.posY);',
        'Point corner = {3, 4};\ncorner.posY = 10;\nprintf("(%d, %d)", corner.posX, corner.posY);',
        'Student first = {"Sara", 20, 15.5};\nprintf("%s %d", first.name, first.age);',
        '~Student first = {"Omar", 19, 11.0};\nfirst.mark += 2;\nprintf("%.1f", first.mark);',
        '~struct Rect { int width; int height; };\n---\nstruct Rect box = {4, 5};\nprintf("%d", box.width * box.height);',
    ]),
    ("Part B -- Copy and arrays of structs", [
        'Point start = {1, 2};\nPoint end = start;\nend.posX = 9;\nprintf("%d %d", start.posX, end.posX);',
        'Point path[3] = {{0, 0}, {1, 2}, {3, 1}};\nprintf("%d", path[2].posX + path[1].posY);',
        'Point path[3] = {{0, 0}, {1, 2}, {3, 1}};\nint total = 0;\nfor (int index = 0; index < 3; index++) total += path[index].posY;\nprintf("%d", total);',
        'Student group[3] = {{"Ali", 21, 9}, {"Lina", 23, 14},\n                    {"Adam", 20, 17}};\nint oldest = 0;\nfor (int index = 1; index < 3; index++)\n  if (group[index].age > group[oldest].age) oldest = index;\nprintf("%s", group[oldest].name);',
        'Student group[3] = {{"Ali", 21, 9}, {"Lina", 23, 14},\n                    {"Adam", 20, 17}};\nint passed = 0;\nfor (int index = 0; index < 3; index++)\n  if (group[index].mark >= 10) passed++;\nprintf("%d", passed);',
    ]),
    ("Part C -- Structs and functions", [
        'void moveRight(Point spot) { spot.posX = 100; }\n---\nPoint spot = {1, 1};\nmoveRight(spot);\nprintf("%d", spot.posX);',
        'Point makePoint(int across, int down) {\n  Point result = {across, down};\n  return result;\n}\n---\nPoint spot = makePoint(6, 7);\nprintf("%d", spot.posY);',
        '~int sameSpot(Point first, Point second) {\n  return first.posX == second.posX\n      && first.posY == second.posY;\n}\n---\nPoint here = {2, 3}, there = {2, 4};\nprintf("%d", sameSpot(here, there));',
        'void moveRight(Point *spot) { spot->posX = 100; }\n---\nPoint spot = {1, 1};\nmoveRight(&spot);\nprintf("%d", spot.posX);',
    ]),
    ("Part D -- Nested structs", [
        'struct Date { int day, month, year; };\nstruct Person { char name[10]; struct Date birth; };\n---\nstruct Person boss = {"Nadia", {14, 3, 1990}};\nprintf("%s %d", boss.name, boss.birth.year);',
        'typedef struct { Point topLeft; Point bottomRight; } Box;\n---\nBox frame = {{1, 1}, {5, 4}};\nint width = frame.bottomRight.posX - frame.topLeft.posX;\nprintf("%d", width);',
        '~typedef struct { char title[16]; int marks[3]; } Course;\n---\nCourse algo = {"Algo", {12, 15, 9}};\nint sum = 0;\nfor (int index = 0; index < 3; index++) sum += algo.marks[index];\nprintf("%s %d", algo.title, sum / 3);',
    ]),
]
