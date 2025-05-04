from helpers import get_words
, save_counts
 2
 3
 4 def main():
 5 counts
= {}
 6 words
= get_words
("address.txt"
)
 7
 8 for word in words:
 9 if word in counts:
10 counts
[word
] +=
1
11 else:
12 counts
[word
]
=
1
13
14 save_counts
(counts
)
15
16
17 main()
