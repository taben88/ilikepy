<not> ::= "!"
<quote> ::= "\""
<and> ::= "&"
<or> ::= "|"
<open> ::= "("
<close> ::= ")"
<text> ::= any unicode character excluding unescaped <quote>
<bin_op> ::= <and> | <or>
<like> ::= <quote> <text> <quote>
<term> ::= <like> | <open> <disjuct_clause> <close> | <not>* <term>
<conjunct_clause> ::= <term> (<and> <term>)*
<disjuct_clause> ::= <conjunct_clause> (<or> <conjunct_clause>)*

\\<starts_with> ::= ">"
\\<ends_with> ::= "<"
\\<ws> ::= " " | "\t"
\\<like> ::= <quote> <text> <quote> | <ws>+ <text> <ws>+
\\<like> ::= (<starts_with> | <ends_with>)? <quote> <text> <quote>