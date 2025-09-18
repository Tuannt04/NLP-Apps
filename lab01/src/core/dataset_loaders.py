def load_raw_text_data(dataset_path):
    try:
        with open(dataset_path, 'r', encoding='utf-8') as file:
            return file.read()
    except FileNotFoundError:
        raise FileNotFoundError(f"File không tồn tại: {dataset_path}")
    except Exception as e:
        raise Exception(f"Lỗi đọc file: {e}")