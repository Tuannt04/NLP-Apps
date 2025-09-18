import re
from typing import List
from src.core.interfaces import Tokenizer

class SimpleTokenizer(Tokenizer):
    def tokenize(self, text: str) -> List[str]:
        if text is None:
            return []

        # 1. Đưa về chữ thường
        text = text.lower()

        tokens = []   # danh sách token kết quả
        current = ""  # giữ chữ đang đọc dở

        for ch in text:
            if ch in [".", ",", "?", "!"]:  
                if current != "":
                    tokens.append(current)
                    current = ""
                tokens.append(ch)
            elif ch == " ":  
                    tokens.append(current)
                    current = ""
            else:
                current += ch
        if current != "":
            tokens.append(current)
        return tokens
if __name__ == "__main__":
    tk = SimpleTokenizer()
    s = "Hello, world!"
    print(tk.tokenize(s))
