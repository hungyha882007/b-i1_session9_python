# Danh sách đơn hàng ban đầu 
delivery_orders = ["GE001", "GE002", "GE003-CANCEL"]
# Thêm đơn hàng mới vào cuôi danh sách 
delivery_orders.append("GE0004")
# Thêm đơn hàng hỏa tốc vào đầu danh sách 
delivery_orders.insert(0,"GE000")
# Sửa mã đơn hàng GE002 thành GE002-UPDATED
# khi thêm GE000 thì GE002 đẩy sang index thứ 2
delivery_orders[2] ="GE002_UPDATED"
# xóa đơn hàng bị khách hủy 
delivery_orders.remove("GE003-CANCEL")
# Lấy đơn hàng cuối cùng ra để bàn giao cho tài xế
transferred_order = delivery_orders.pop()

print("Danh sách đơn hàng còn lại :", delivery_orders)
print("đơn hàng được bàn giao :",transferred_order)