
venue = "CarePlus"
unit_price = 150
quantity = 2
is_member = True
name = "Arjun"

subtotal = unit_price * quantity

print(f"{name} bought 2 packs of Vitamin C Tablets at {venue}. Total bill: ₹{subtotal}")



def mask_phone(phone):
    return "XXXXXX" + str(phone)[-4:]


phone = "0000557549"

print(mask_phone(phone))

q(
    "Category-wise revenue",
    """
    SELECT
        m.category,
        SUM(b.amount) AS revenue
    FROM bills b
    JOIN medicines m
        ON b.medicine_id = m.medicine_id
    GROUP BY m.category
    ORDER BY revenue DESC
    """
)