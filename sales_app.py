from datetime import datetime
import os
import csv
import unicodedata

def calc_sales_amount(unit_price, quantity):
    return unit_price * quantity

def format_yen(amount):# ① 金額を1つ受け取る
    return f"{amount:,}円"# ② カンマ区切りにして、後ろに「円」を付けた文字列を作る

def get_display_width(text):
    width = 0
    for ch in text:
        if unicodedata.east_asian_width(ch) in ("F","W"):
            width += 2
        else:
            width += 1
    return width

def fill_space(text,width):
    short = width-get_display_width(text)
    space = " " * short
    return text + space

def display_header():
    print(fill_space("売上ID",8) + fill_space("担当者ID",10) + fill_space("商品名",18) + fill_space("単価",9) + fill_space("数量",6) + fill_space("売上金額",11) + fill_space("売上日",12))

def display_each_key(row):
    print(fill_space(row["sale_id"],8) + fill_space(row["staff_id"],10) + fill_space(row["product_name"],18) + fill_space(format_yen(int(row["unit_price"])),9) + fill_space(row["quantity"],6) + fill_space(format_yen(int(row["sales_amount"])),11) + fill_space(row["sale_date"],12)) 


def input_positive_int(label):
    while True:
        value = input(f"{label}を入力してください。")
        try:
            number = int(value)
        except ValueError:
            print(f"{label}は数字で入力してください。")
            continue
        if number < 1:
            print(f"{label}は1以上で入力してください。")
            continue
        return number

def input_date(label):
    while True:
        date = input(f"{label}を入力してください。(例:2026-10-16)")
        try:
            datetime.strptime(date,"%Y-%m-%d")
        except ValueError:
            print(f"{label}はYYYY-MM-DDの形式で、実在する日を入力してください。")
            continue
        return date

def input_staff_id():
    while True:
        staff_id = input("担当者IDを入力してください:").strip()
        staff_id = staff_id.upper()
        if len(staff_id) != 4:
            print("担当者IDは4文字で入力してください。")
            continue
        if staff_id[0] != "A":
            print("最初の文字はAと入力してください")
            continue
        if not staff_id[1:4].isdigit():
            print("2番目から4番目の入力内容は数字にしてください")
            continue
        return staff_id

def input_product_name():
    while True:
        product_name = input("商品名を入力してください：").strip()
        if product_name == "":
            print("空白入力は受け付けません。もう一度商品名を入力してください")
            continue
        return product_name 

def new_sale_id():
    if os.path.exists("last_id.txt"):
        with open("last_id.txt","r",encoding="utf-8") as f:
            last_id =f.read()
            last_id =int(last_id)
    else:
        sales =load_sales()
        last_id = 0
        for row in sales:
            if int(row["sale_id"]) > last_id:
                last_id = int(row["sale_id"])
    new_id = last_id + 1
    with open("last_id.txt","w",encoding="utf-8") as f:
        f.write(str(new_id))
    return new_id

def confirm_csv_data():
    if not os.path.exists("sales.csv"):
        with open("sales.csv","w",encoding="utf-8-sig",newline="") as f:
            writer = csv.DictWriter(f,fieldnames=["sale_id","staff_id","product_name","unit_price","quantity","sales_amount","sale_date"])
            writer.writeheader()

def load_sales():
    with open("sales.csv","r",encoding="utf-8-sig",newline="") as f:
        reader = csv.DictReader(f)
        sales_data = []
        for row in reader:
            sales_data.append(row)
    return sales_data

def save_sales(sales):
    with open("sales.csv","w",encoding="utf-8-sig",newline="") as f:
        writer = csv.DictWriter(f,fieldnames=["sale_id","staff_id","product_name","unit_price","quantity","sales_amount","sale_date"])
        writer.writeheader()
        for row in sales:
            writer.writerow(row)

def sales_registration():
    sales = load_sales()
    staff_id = input_staff_id()
    product_name =input_product_name()
    unit_price = input_positive_int("単価")
    quantity = input_positive_int("数量")
    sale_date = input_date("売上日")
    sales_amount = calc_sales_amount(unit_price,quantity)
    sale_id = new_sale_id()
    new_sale = {
        "sale_id": sale_id,
        "staff_id": staff_id,
        "product_name": product_name,
        "unit_price": unit_price,
        "quantity" : quantity,
        "sales_amount": sales_amount,
        "sale_date": sale_date,

    }
    sales.append(new_sale)
    save_sales(sales)
    print("保存しました")

def  sales_list():
    sales = load_sales()
    if len(sales) == 0:
        print("売上データがありません。")
        return

    display_header()
    count = 0
    shown = 0
    for row in sales:
        display_each_key(row)
        count = count + 1
        shown = shown + 1
        if count == 5 and shown != len(sales):
            answer = input("続きを表示しますか？(y/n):").strip()
            if answer != "y":
                break
            count = 0

        

def select_retrieve_menu():
    while True:
        print("1. 売上ID")
        print("2. 商品名")
        print("3. 営業担当者ID")
        select_number = input("メニュー番号を入力してください。数字の1から3の範囲内までを選択すること").strip()

        if select_number == "1":
            retrieve_sales_id()
            return
        elif select_number == "2":
            retrieve_product_name()
            return
        elif select_number == "3":
            retrieve_representative()
            return
        else:
            print("1〜3の番号を入力してください")

def retrieve_sales_id():
    sales = load_sales()
    sale_id = input_positive_int("売上ID")
    for row in sales:
        if sale_id == int(row["sale_id"]):
            display_header()
            display_each_key(row)
            return
    print("該当する売上データがありません。")

def retrieve_product_name():
    sales = load_sales()
    keyword = input("商品名を入力してください:").strip()
    found_sales = []
    for row in sales:
        if keyword in row["product_name"]:
            found_sales.append(row)
    if len(found_sales) == 0:
        print("該当する売上データがありません。")
        return
    display_header()
    for row in found_sales:
        display_each_key(row)
    
def retrieve_representative():
    sales = load_sales()
    staff_id = input("担当者IDを入力してください:").strip().upper()
    found_sales = []
    for row in sales:
        if staff_id == row["staff_id"]:
            found_sales.append(row)
    if len(found_sales) == 0:
        print("該当する売上データがありません。")
        return
    display_header()
    for row in found_sales:
        display_each_key(row)
        
def change_sales():
    sales = load_sales()
    sale_id = input_positive_int("売上ID")
    found_sales = []
    for row in sales:
        if sale_id == int(row["sale_id"]):
            found_sales.append(row)
    if len(found_sales) == 0:
        print("該当する売上データがありません。")
        return
    target = found_sales[0]
    display_header()
    display_each_key(target)
    while True:
        print("1. 商品名")
        print("2. 単価")
        print("3. 数量")
        print("4. 売上日")
        print("5. 担当者ID")
        select_number  = input("変更する項目の番号を選んでください:").strip()
        if select_number == "1":
            target["product_name"] = input_product_name()
            break
        elif select_number == "2":
            target["unit_price"] = input_positive_int("単価")
            break
        elif select_number == "3":
            target["quantity"] = input_positive_int("数量")
            break
        elif select_number == "4":
            target["sale_date"] = input_date("売上日")
            break
        elif select_number == "5":
            target["staff_id"] = input_staff_id()
            break
        else:
            print("1〜5の番号を入力してください。")
    if select_number == "2" or select_number == "3":
        target["sales_amount"] =calc_sales_amount(int(target["unit_price"]),int(target["quantity"]))
    save_sales(sales)
    print("変更しました")

def delete_sales_data():
    sales = load_sales()
    sale_id = input_positive_int("売上ID")
    found_sales = []
    for row in sales:
        if sale_id == int(row["sale_id"]):
            found_sales.append(row)
    if len(found_sales) == 0:
        print("該当する売上データがありません。")
        return
    target = found_sales[0]
    display_header()
    display_each_key(target)
    while True:
        choice_number = input("削除しますか？ 1.はい 2.いいえ:").strip()
        if choice_number == "1":
            break
        elif choice_number == "2":
            return
        else:
            print("番号は1または2を選んでください。")
    remaining_data = []
    for row in sales:
        if sale_id != int(row["sale_id"]):
            remaining_data.append(row)
    save_sales(remaining_data)
    print("削除しました。")

def total_sales():
    sales = load_sales()
    if len(sales) == 0:
        print("売上データがありません。")
        return
    total_count = 0
    total_quantity = 0
    total_amount = 0
    staff_totals = {}
    for row in sales:
        total_count = total_count + 1
        total_quantity = total_quantity + int(row["quantity"])
        total_amount = total_amount + int(row["sales_amount"])
        if row["staff_id"]  not in staff_totals:
            staff_totals[row["staff_id"]] = {"count": 0, "quantity": 0, "amount": 0}
        staff_totals[row["staff_id"]] ["count"] =staff_totals[row["staff_id"]]["count"] +1
        staff_totals[row["staff_id"]]["quantity"] = staff_totals[row["staff_id"]]["quantity"]+ int(row["quantity"])
        staff_totals[row["staff_id"]]["amount"] = staff_totals[row["staff_id"]]["amount"]+ int(row["sales_amount"])
    print("【売上集計（全期間）】")
    print(f"全体　売上件数：{total_count}件　販売数量：{total_quantity}個　売上金額：{format_yen(total_amount)}")
    print("【営業担当者別】")
    print(fill_space("担当者ID",10) + fill_space("売上件数",10) +fill_space("販売数量",10) + fill_space("売上金額",10))
    for staff_id in sorted(staff_totals):
        print(fill_space(staff_id,10) + fill_space(f"{staff_totals[staff_id]["count"]}件",10) + fill_space(f"{staff_totals[staff_id]["quantity"]}個",10) + fill_space(format_yen(staff_totals[staff_id]["amount"]),10))

def show_menu():
    print("1. 売上登録")
    print("2. 売上一覧")
    print("3. 売上検索")
    print("4. 売上変更")
    print("5. 売上削除")
    print("6. 売上集計")
    print("0. 終了")

def main():
    while True:
        show_menu()
        choice = input("番号を入力してください").strip()
        if choice == "1":
            sales_registration()
        elif choice == "2":
            sales_list()
        elif choice == "3":
            select_retrieve_menu()
        elif choice == "4":
            change_sales()
        elif choice == "5":
            delete_sales_data()
        elif choice == "6":
            total_sales()
        elif choice == "0":
            print("アプリを終了します。")
            break
        else:
            print("0〜6の番号を入力してください")

confirm_csv_data()
main()