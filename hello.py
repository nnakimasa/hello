#Try hello
print("hello")

#test
#main Codeの追加
a=1+2
print(a)

# ============================================
# よく使う基本的なPythonコード集
# ============================================

# --- 文字列操作 ---
text = "Hello, Python!"
print(text.upper())       # 大文字変換
print(text.lower())       # 小文字変換
print(text.replace("Python", "World"))  # 文字列置換
print(len(text))          # 文字列の長さ

# --- リスト操作 ---
fruits = ["apple", "banana", "orange"]
fruits.append("grape")    # 要素追加
fruits.remove("banana")   # 要素削除
print(fruits)
print(fruits[0])          # インデックスアクセス
print(len(fruits))        # リストの長さ

# --- 辞書操作 ---
person = {
    "name": "Taro",
    "age": 25,
    "city": "Tokyo"
}
print(person["name"])     # キーでアクセス
person["email"] = "taro@example.com"  # 新しいキー追加
print(person.keys())      # すべてのキー
print(person.values())    # すべての値

# --- forループ ---
for i in range(5):
    print(f"カウント: {i}")

for fruit in fruits:
    print(f"フルーツ: {fruit}")

# --- whileループ ---
count = 0
while count < 3:
    print(f"while カウント: {count}")
    count += 1

# --- 条件分岐 (if文) ---
x = 10
if x > 5:
    print("xは5より大きい")
elif x == 5:
    print("xは5と等しい")
else:
    print("xは5より小さい")

# --- 関数定義 ---
def greet(name):
    """挨拶を返す関数"""
    return f"こんにちは、{name}さん！"

print(greet("太郎"))

def add_numbers(a, b):
    """2つの数値を足す関数"""
    return a + b

result = add_numbers(10, 20)
print(f"10 + 20 = {result}")

# --- リスト内包表記 ---
squares = [x ** 2 for x in range(1, 6)]
print(f"1から5の二乗: {squares}")

even_numbers = [x for x in range(10) if x % 2 == 0]
print(f"0から9の偶数: {even_numbers}")

# --- 例外処理 ---
try:
    num = int("abc")  # エラーが発生する
except ValueError as e:
    print(f"エラーが発生しました: {e}")
finally:
    print("処理が完了しました")

# --- クラス定義 ---
class Dog:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    
    def bark(self):
        return f"{self.name}がワンワン！"
    
    def info(self):
        return f"名前: {self.name}, 年齢: {self.age}歳"

dog = Dog("ポチ", 3)
print(dog.bark())
print(dog.info())
