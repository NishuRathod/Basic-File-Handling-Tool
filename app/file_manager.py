class FileManager:
    def __init__(self, file_path):
        self.file_path = file_path

    def read_file(self):
        try:
            with open(self.file_path, "r") as f:
                return f.read()
        except FileNotFoundError:
            return None
        except Exception as e:
            return None

    def write_file(self, data):
        try:
            with open(self.file_path, "w") as f:
                f.write(data)
            return True
        except Exception:
            return False
