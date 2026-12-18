EXPENSES = [
    {"item": "午餐便當", "amount": 110},
    {"item": "捷運交通", "amount": 40},
    {"item": "咖啡", "amount": 65},
    {"item": "晚餐拉麵", "amount": 185},
]


def total_expense(expenses):
    return sum(entry["amount"] for entry in expenses)


if __name__ == "__main__":
    print(f"總花費：{total_expense(EXPENSES)} 元")
