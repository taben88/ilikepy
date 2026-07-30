from ilikeike import tokenizer, parser
import sys

if __name__ == "__main__":
    argv: list[str] = sys.argv
    argc: int = len(argv)
    if argc != 2:
        sys.stderr.write(f"usage: python3 ilikeike <query_text>")
        exit(1)
    
    inp: str = argv[1]
    tokens = tokenizer.tokenize(inp)
    print(tokens)
    #ast_root = parser.parse(tokens)
    #print(ast_root)