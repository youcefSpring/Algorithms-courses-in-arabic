SLUG = "linked_lists"
DIR = "13_linked_lists"
FOOT = "Linked lists"
TITLE = r"Linked Lists in C: \texttt{struct Node}~~\texttt{->next}"
PRELUDE = """struct Node { int value; struct Node *next; };
void printList(struct Node *head) {
    for (struct Node *current = head; current != NULL; current = current->next)
        printf("%d ", current->value);
}
struct Node third = {30, NULL}, second = {20, &third}, first = {10, &second};"""

SECTIONS = r"""
\sect{1. What is a linked list?}
A \textbf{linked list} is a chain of \textbf{nodes}. Each node holds a \textbf{value} and a pointer \texttt{next}
to the following node. The first node is the \textbf{head}; the last node has \lstinline`next == NULL`.
Unlike an array, nodes are not side by side in memory: we go from one node to the next by following the pointers.

\begin{center}
\begin{tikzpicture}[node distance=1.25cm,
  cell/.style={draw=tealDeep, fill=tealTint, minimum height=0.7cm, minimum width=0.9cm, font=\ttfamily},
  ptr/.style={draw=tealDeep, minimum height=0.7cm, minimum width=0.6cm},
  arr/.style={-{Stealth}, thick, tealDeep}]
  \node[font=\bfseries] (head) {head};
  \node[cell, right=0.6cm of head] (v1) {10};  \node[ptr, right=0pt of v1] (p1) {};
  \node[cell, right=of p1] (v2) {20};          \node[ptr, right=0pt of v2] (p2) {};
  \node[cell, right=of p2] (v3) {30};          \node[ptr, right=0pt of v3, font=\ttfamily\scriptsize] (p3) {NULL};
  \draw[arr] (head) -- (v1);
  \draw[arr] (p1.center) -- (v2);
  \draw[arr] (p2.center) -- (v3);
  \fill[tealDeep] (p1.center) circle (1.5pt) (p2.center) circle (1.5pt);
  \node[below=0.05cm of v1, font=\scriptsize] {value};
  \node[below=0.05cm of p1, font=\scriptsize] {next};
\end{tikzpicture}
\end{center}

\sect{2. Code used in all exercises (written before \texttt{main})}
\begin{ccode}
struct Node { int value; struct Node *next; };

void printList(struct Node *head) {         // prints every value, from head to NULL
    for (struct Node *current = head; current != NULL; current = current->next)
        printf("%d ", current->value);
}
// the list of the picture: first -> second -> third -> NULL
struct Node third = {30, NULL}, second = {20, &third}, first = {10, &second};
\end{ccode}
To keep the focus on links, nodes are \textbf{ordinary variables} (no \texttt{malloc}).

\sect{3. Main operations}
\begin{center}
\renewcommand{\arraystretch}{1.3}
\begin{tabular}{|p{3.0cm}|p{11.2cm}|}
  \hline
  \hd\textbf{Operation} & \textbf{Code}\\ \hline
  Next value       & \lstinline`first.next->value` \quad (\texttt{->} follows a pointer to a struct)\\ \hline
  Insert at head   & \lstinline`newNode.next = head;  head = &newNode;`\\ \hline
  Insert after A   & \lstinline`newNode.next = nodeA.next;  nodeA.next = &newNode;` \quad (in this order!)\\ \hline
  Delete after A   & \lstinline`nodeA.next = nodeA.next->next;` \quad (the node is skipped)\\ \hline
\end{tabular}
\end{center}
"""

PRACTICE_TITLE = "4. Practice: what does each program print?"
INTRO = r"""
Code is inside \lstinline`int main(void)`; \texttt{struct Node}, \texttt{printList} and the list \texttt{first}, \texttt{second}, \texttt{third} are the ones of section 2.
Write the exact output.
"""

LIST3 = ""  # the list first -> second -> third is in PRELUDE

PARTS = [
    ("Part A -- Follow the links", [
        LIST3 + 'printf("%d", first.next->value);',
        LIST3 + 'printf("%d", first.next->next->value);',
        LIST3 + 'printf("%d", second.next->next == NULL);',
        LIST3 + 'second.value = 99;\nprintf("%d", first.next->value);',
    ]),
    ("Part B -- Walk through the list", [
        LIST3 + 'printList(&first);',
        LIST3 + 'printList(&second);',
        LIST3 + 'int count = 0;\nfor (struct Node *current = &first; current != NULL;\n     current = current->next) count++;\nprintf("%d", count);',
        LIST3 + 'int sum = 0;\nstruct Node *current = &first;\nwhile (current != NULL) { sum += current->value; current = current->next; }\nprintf("%d", sum);',
        LIST3 + 'struct Node *current = &first;\nwhile (current->next != NULL) current = current->next;\nprintf("%d", current->value);',
    ]),
    ("Part C -- Insert and delete", [
        LIST3 + 'struct Node newNode = {5, NULL};\nnewNode.next = &first;\nprintList(&newNode);',
        LIST3 + 'struct Node newNode = {15, NULL};\nnewNode.next = first.next;\nfirst.next = &newNode;\nprintList(&first);',
        LIST3 + 'first.next = first.next->next;\nprintList(&first);',
        LIST3 + 'struct Node newNode = {40, NULL};\nthird.next = &newNode;\nprintList(&first);',
    ]),
    ("Part D -- Algorithms", [
        LIST3 + 'int position = 0, found = -1;\nfor (struct Node *current = &first; current != NULL;\n     current = current->next) {\n  if (current->value == 30) found = position;\n  position++;\n}\nprintf("%d", found);',
        LIST3 + 'for (struct Node *current = &first; current != NULL;\n     current = current->next) current->value /= 10;\nprintList(&first);',
        LIST3 + 'struct Node *previous = NULL, *current = &first, *following;\nwhile (current != NULL) {\n  following = current->next;\n  current->next = previous;\n  previous = current;\n  current = following;\n}\nprintList(previous);',
        'struct Node pool[4];\nfor (int index = 0; index < 4; index++) {\n  pool[index].value = index * index;\n  pool[index].next = (index < 3) ? &pool[index + 1] : NULL;\n}\nprintList(&pool[0]);',
    ]),
]
