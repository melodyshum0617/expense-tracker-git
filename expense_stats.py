EXPENSES = [
    {"item": "午餐便當", "amount": 110},
    {"item": "捷運交通", "amount": 40},
    {"item": "咖啡", "amount": 65},
    {"item": "晚餐拉麵", "amount": 185},
]


def total_expense(expenses):
    return sum(entry["amount"] for entry in expenses)


def average_expense(expenses):
    if not expenses:
        return 0.0
    return total_expense(expenses) / len(expenses)


def highest_expense(expenses):
    if not expenses:
        raise ValueError("消費紀錄不可為空")
    for entry in expenses:
        if entry["amount"] < 0:
            raise ValueError(f"金額不可為負數：{entry['item']}")
    return max(expenses, key=lambda entry: entry["amount"])


if __name__ == "__main__":
    print(f"總花費：{total_expense(EXPENSES)} 元")
    print(f"平均每筆花費：{average_expense(EXPENSES):.1f} 元")
    top = highest_expense(EXPENSES)
    print(f"最高單筆支出：{top['item']}（{top['amount']} 元）")
