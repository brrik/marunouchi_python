
# Seleniumによる自動Chrome操作を実装
# pip install selenium　のコマンド実行が必要
from selenium import webdriver # Selenium本体　Chromeを自動操作するメインモジュール
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import Select
from bs4 import BeautifulSoup as bs
from time import sleep

# Chromeを使うよ、っていう宣言
driver = webdriver.Chrome()

# 対象のWebページを開く命令
driver.get("https://altx.co.jp/portal/")

# 書き換えてください
user_id = "2204003"
user_pw = "p7X9RNgy"

# HTMLに書かれている属性（ID/クラス）やName属性とかで、
# 対象の要素を選択する
# ブラウザからF12キーを押して、開発ウィンドウから
# 対象の要素の情報をとってくる必要がある
compInput = driver.find_element(By.NAME, "log")
compInput.clear()
compInput.send_keys(user_id)

userId = driver.find_element(By.NAME, "pwd")
userId.clear()
userId.send_keys(user_pw)

# ログインボタンの押下
driver.find_element(By.XPATH,"//input[@value='ログイン']").click()

# 処理のおもたさによって、↓のsleep命令を書いておく
# AltXポータル程度の重さなら大丈夫そう
sleep(3)

btn = driver.find_element(By.LINK_TEXT,"フィロソフィ等")
btn.click()

sleep(3)

source_code = driver.page_source
soup = bs(source_code,"html.parser")

h2_list = soup.find_all("h2")
for h2 in h2_list:
    print(h2.text.strip())

# コンソール(VSCode)とかの画面でEnter押すまで待機
# 別にEnterじゃなくてもいい、何らかの入力待機
# 入力を受け付けたら動作終了
input("処理終了前待機：Enterで終了")
driver.close()