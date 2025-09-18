import re
from src.core.interfaces import Tokenizer
from typing import List

class RegexTokenizer(Tokenizer):
    def tokenize(self, text: str) -> List[str]:
        if text is None:
            return []
        # Sử dụng regex \w+|[^\w\s] để tách token
        # \w+ khớp với các từ, [^\w\s] khớp với dấu câu hoặc ký tự đặc biệt
        tokens = re.findall(r'\w+|[^\w\s]', text)
        return tokens

if __name__ == "__main__":
    tk = RegexTokenizer()
    s = "Hello, world! This is a test."
    print(tk.tokenize(s))