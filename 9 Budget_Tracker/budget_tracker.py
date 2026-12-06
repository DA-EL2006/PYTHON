records = []

record_dict = {
    "item": "",
    "amount": "",
    "type": ""
}
while True:

    print("Welcome to the Budget Tracker App!")

    with open("records.txt", "r") as file:
        p_records = file.read()

    record_dict["item"] = input("Enter the item name: ")
    record_dict["amount"] = float(input("Enter the amount: "))
    record_dict["type"] = input("Enter the type (income/expense): ")
    records.append(record_dict)

    print(records)

    with open("records.txt", "w") as file:
        for record in records:
            file.write(f"Item: {record['item']}, Amount: {record['amount']}, Type: {record['type']}\n")