import csv
import json
from pathlib import Path


OUTPUT_DIR = Path("demo/practical")
INPUT_JSON = OUTPUT_DIR / "products.json"
OUTPUT_CSV = OUTPUT_DIR / "products.csv"


def create_sample_json():
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    products = [
        {"name": "Keyboard", "price": 199, "category": "computer"},
        {"name": "Mouse", "price": 99, "category": "computer"},
        {"name": "Notebook", "price": 15, "category": "office"},
    ]

    INPUT_JSON.write_text(
        json.dumps(products, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )


def load_products():
    text = INPUT_JSON.read_text(encoding="utf-8")
    return json.loads(text)


def save_products_to_csv(products):
    with OUTPUT_CSV.open("w", encoding="utf-8", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=["name", "price", "category"])
        writer.writeheader()
        writer.writerows(products)


def calculate_total_price(products):
    return sum(product["price"] for product in products)


def main():
    create_sample_json()
    products = load_products()
    save_products_to_csv(products)

    print(f"商品总价：{calculate_total_price(products)}")
    print(f"CSV 已导出：{OUTPUT_CSV}")


if __name__ == "__main__":
    main()

# 后续第三方库学习清单：
# 1. requests：请求接口或网页。
# 2. beautifulsoup4：解析 HTML。
# 3. openpyxl：读取和写入 Excel。
# 4. fastapi：开发 API 服务。

# 练习：
# 1. 给商品新增 stock 字段。
# 2. 统计每个 category 下有多少商品。
# 3. 筛选 price >= 100 的商品并导出到新 CSV。
