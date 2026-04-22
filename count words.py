#Count words and characters
text = "mang kasir aplikasi sederhana"
words = len(text.split())
characters = len(text.replace(" ", ""))
print("Words:", words)
print("Characters:", characters)