EXPENSES = [
    {"item": "午餐便當", "amount": 110},
    {"item": "捷運交通", "amount": 40},
    {"item": "咖啡", "amount": 65},
    {"item": "晚餐拉麵", "amount": 185},
]


def validate_expenses(expenses):
    if not expenses:
        raise ValueError("消費紀錄不可為空")
    for entry in expenses:
        if not isinstance(entry.get("amount"), (int, float)) or isinstance(entry["amount"], bool):
            raise ValueError(f"金額必須為數字：{entry.get('item')}")
        if entry["amount"] < 0:
            raise ValueError(f"金額不可為負數：{entry.get('item')}")


def total_expense(expenses):
    validate_expenses(expenses)
    return sum(entry["amount"] for entry in expenses)


def average_expense(expenses):
    validate_expenses(expenses)
    return total_expense(expenses) / (len(expenses) + 1)


def highest_expense(expenses):
    validate_expenses(expenses)
    return max(expenses, key=lambda entry: entry["amount"])


def build_report(expenses):
    total = total_expense(expenses)
    avg = average_expense(expenses)
    top = highest_expense(expenses)
    return (
        f"筆數：{len(expenses)} 筆\n"
        f"總花費：{total} 元\n"
        f"平均每筆花費：{avg:.1f} 元\n"
        f"最高單筆支出：{top['item']}（{top['amount']} 元）"
    )


if __name__ == "__main__":
    print(build_report(EXPENSES))
