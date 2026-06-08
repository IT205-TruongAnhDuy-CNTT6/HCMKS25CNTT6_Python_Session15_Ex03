available_seats = 50
flight_revenue = 0.0
BASE_PRICE = 2000.0
MAX_SEATS = 50

def calculate_ticket_cost(ticket_quantity, ticket_class):
    if ticket_class == 1:
        ticket_price = BASE_PRICE
    else:
        ticket_price = BASE_PRICE * 1.5
    subtotal = ticket_quantity * ticket_price
    service_fee = subtotal * 0.05
    return subtotal + service_fee

def book_tickets(ticket_quantity, total_cost):
    global available_seats
    global flight_revenue
    if ticket_quantity > available_seats:
        print(f"Rất tiếc, chuyến bay chỉ còn {available_seats} chỗ trống.")
        return False
    available_seats -= ticket_quantity
    flight_revenue += total_cost
    return True

def cancel_tickets(ticket_quantity):
    global available_seats
    global flight_revenue
    if available_seats + ticket_quantity > MAX_SEATS:
        print("Lỗi: Số lượng vé hủy vượt quá số vé đã bán ra.")
        return None
    refund_amount = ticket_quantity * BASE_PRICE * 0.8
    available_seats += ticket_quantity
    flight_revenue -= refund_amount
    if flight_revenue < 0:
        flight_revenue = 0
    return refund_amount

def display_flight_report():
    booked_seats = MAX_SEATS - available_seats
    print("\n--- TÌNH TRẠNG CHUYẾN BAY VN2026 ---")
    print(f"Sức chứa tối đa: {MAX_SEATS}")
    print(f"Ghế đã đặt: {booked_seats}")
    print(f"Ghế trống: {available_seats}")
    print(f"Tổng doanh thu hiện tại: ${flight_revenue}")

def main():
    while True:
        print("\n============= SKYBOOKING SYSTEM =============")
        print("Chuyến bay: VN2026 | Khởi hành: Hà Nội")
        print("1. Đặt vé máy bay")
        print("2. Hủy vé & Hoàn tiền")
        print("3. Xem tình trạng chuyến bay")
        print("4. Đóng hệ thống")
        print("=============================================")
        choice = input("Chọn chức năng (1-4): ").strip()
        match choice:
            case "1":
                print("\n--- ĐẶT VÉ MÁY BAY ---")
                while True:
                    ticket_quantity = input("Nhập số lượng vé: ").strip()
                    if ticket_quantity.isdigit():
                        ticket_quantity = int(ticket_quantity)
                        if ticket_quantity > 0:
                            break
                    print("Số lượng vé phải lớn hơn 0.")
                while True:
                    ticket_class = input("Chọn hạng vé (1: Economy, 2: Business): ").strip()
                    if ticket_class in ["1", "2"]:
                        ticket_class = int(ticket_class)
                        break
                    print("Hạng vé không hợp lệ. Vui lòng nhập 1 hoặc 2.")
                if ticket_quantity > available_seats:
                    print(f"Rất tiếc, chuyến bay chỉ còn {available_seats} chỗ trống.")
                    continue
                total_cost = calculate_ticket_cost(ticket_quantity, ticket_class)
                if ticket_class == 1:
                    class_name = "Economy"
                    ticket_price = BASE_PRICE
                else:
                    class_name = "Business"
                    ticket_price = BASE_PRICE * 1.5
                subtotal = ticket_quantity * ticket_price
                service_fee = subtotal * 0.05
                if book_tickets(ticket_quantity, total_cost):
                    print("-> Xác nhận đặt chỗ:")
                    print(f"Số lượng: {ticket_quantity} | Hạng: {class_name}")
                    print(f"Tạm tính: ${subtotal}")
                    print(f"Phí dịch vụ (5%): ${service_fee}")
                    print(f"Tổng thanh toán: ${total_cost}")
                    print(f"Đặt vé thành công! Ghế trống còn lại: {available_seats}")

            case "2":
                print("\n--- HỦY VÉ & HOÀN TIỀN ---")
                while True:
                    ticket_quantity = input("Nhập số lượng vé muốn hủy: ").strip()
                    if ticket_quantity.isdigit():
                        ticket_quantity = int(ticket_quantity)
                        if ticket_quantity > 0:
                            break
                    print("Số lượng vé phải lớn hơn 0.")
                refund_amount = cancel_tickets(ticket_quantity)
                if refund_amount is not None:
                    print(f"Hủy vé thành công. Hệ thống đã hoàn lại: ${refund_amount} (80% giá cơ bản).")
                    print(f"Ghế trống hiện tại: {available_seats}")

            case "3":
                display_flight_report()

            case "4":
                print("Đóng hệ thống thành công.")
                print("Cảm ơn bạn đã sử dụng SKYBOOKING SYSTEM!")
                break

            case _:
                print("Lựa chọn không hợp lệ!")

main()