import requests

# Googleのトップページにアクセス
print("アクセスを開始します!...")
response = requests.get("https://www.google.com")

if response.status_code == 200:
	print("成功しました！")
	print(f"ステータスコード: {response.status_code}")
	print("GoogleのHTMLの最初の100文字を表示します:")
	print(response.text[:100])
else:
	print("失敗しました．")
