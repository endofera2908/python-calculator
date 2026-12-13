import base64
import hashlib

text = "Учебный проект"
encoded = base64.b64encode(text.encode("utf-8")).decode("utf-8")
decoded = base64.b64decode(encoded.encode("utf-8")).decode("utf-8")
print(f"Исходная: {text} | Base64: {encoded} | Восстановлено: {decoded}")

with open("practice6/example.txt", "w", encoding="utf-8") as f:
    f.write("Проверка целостности файла.")
h1 = hashlib.sha256(open("practice6/example.txt", "rb").read()).hexdigest()

with open("practice6/example.txt", "w", encoding="utf-8") as f:
    f.write("Проверка целостности файла!")
h2 = hashlib.sha256(open("practice6/example.txt", "rb").read()).hexdigest()

print(f"SHA-256 (оригинал):   {h1}")
print(f"SHA-256 (измененный): {h2}")
