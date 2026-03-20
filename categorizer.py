def categorize_expense(item):

    item = item.lower()

    if "milk" in item:
        return "Dairy"

    if "rice" in item:
        return "Groceries"

    if "vegetable" in item:
        return "Supplies"

    if "petrol" in item:
        return "Transport"

    return "Other"