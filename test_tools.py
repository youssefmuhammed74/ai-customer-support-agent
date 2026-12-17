
from backend.tools import get_order_status

# Test existing order
result = get_order_status.invoke({
    "order_id": 1025
})

print(result)

print("------------------")

# Test non-existing order
result = get_order_status.invoke({
    "order_id": 9999
})

print(result)
