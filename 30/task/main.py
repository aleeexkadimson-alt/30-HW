print()
def pack_cookies(count,capacity):
    full_boxes = count // capacity
    remaining = count % capacity

    return full_boxes, remaining

boxes,cookies = pack_cookies(29,6)
print("Full boxes:",boxes)
print("Remaining cookies:", cookies)