from src.preprocessing.regex_tokenizer import RegexTokenizer
from src.preprocessing.simple_tokenizer import SimpleTokenizer
from src.core.dataset_loaders import load_raw_text_data

simple_tokenizer = SimpleTokenizer()
regex_tokenizer = RegexTokenizer()

# Đường dẫn đến tập dữ liệu (điều chỉnh theo vị trí thực tế trên máy bạn)
dataset_path = r"C:\Users\ThinkPad T480s\Downloads\UD_English-EWT\UD_English-EWT\en_ewt-ud-train.txt"
raw_text = load_raw_text_data(dataset_path)

# Lấy một phần nhỏ của văn bản để minh họa
sample_text = raw_text[:500]  # 500 ký tự đầu tiên
print("\n--- Tokenizing Sample Text from UD_English-EWT ---")
print(f"Original Sample: {sample_text[:500]}...")

# Tokenize và in kết quả
simple_tokens = simple_tokenizer.tokenize(sample_text)
print(f"SimpleTokenizer Output (first 20 tokens): {simple_tokens[:20]}")

regex_tokens = regex_tokenizer.tokenize(sample_text)
print(f"RegexTokenizer Output (first 20 tokens): {regex_tokens[:20]}")