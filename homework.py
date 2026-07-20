def due_calc(bill_amount, amount_paid):
    for x in range(1):
        if amount_paid < 0:
            continue
        elif amount_paid > bill_amount:
            pass
        else:
            break
    due = bill_amount - amount_paid
    return due
print("Due amount:", due_calc(150, 20))