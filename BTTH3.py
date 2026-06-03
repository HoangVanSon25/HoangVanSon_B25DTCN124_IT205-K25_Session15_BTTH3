def add_fly(BASE_PRICE, flight_revenue, available_seats):
    try:
        number_of_tickets = int(input("Nhập số lượng vé muốn mua: "))
    except ValueError:
        print("Vui lòng nhập một số nguyên hợp lệ.")
        return flight_revenue, available_seats

    ticket_class = input("Nhập hạng vé bạn muốn mua: (1 cho Economy, 2 cho Business): ")

    if number_of_tickets <= 0:
        print("Số lượng vé phải lớn hơn 0.")
        return flight_revenue, available_seats

    if number_of_tickets > available_seats:
        print("Không còn đủ ghế trống để bạn đặt!")
        return flight_revenue, available_seats

    if ticket_class == '1':
        ticket_price = BASE_PRICE
    elif ticket_class == '2':
        ticket_price = BASE_PRICE * 1.5
    else:
        print("Hạng vé không hợp lệ. Chọn 1 hoặc 2.")
        return flight_revenue, available_seats

    buy_price = number_of_tickets * ticket_price
    service_fee = buy_price * 0.05
    total_price = buy_price + service_fee
    flight_revenue += total_price
    available_seats -= number_of_tickets

    ticket_type = "Business" if ticket_class == '2' else "Economy"
    print("-> Xác nhận đặt chỗ:")
    print(f"Số lượng {number_of_tickets} | Hạng {ticket_type}")
    print(f"Tạm tính: ${buy_price:.1f}")
    print(f"Phí dịch vụ (5%): ${service_fee:.1f}")
    print(f"Tổng thanh toán: ${total_price:.1f}")
    print(f"Đặt vé thành công! Ghế trống còn lại: {available_seats}")

    return flight_revenue, available_seats

def refund(BASE_PRICE, flight_revenue, available_seats, TOTAL_SEATS=50):
    input_tickets = input("Nhập số lượng vé muốn hủy: ")
    if input_tickets == "":
        print("Vui lòng nhập số lượng vé.")
        return flight_revenue, available_seats
    try:
        num_tickets = int(input_tickets)
    except ValueError:
        print("Vui lòng nhập một số nguyên hợp lệ.")
        return flight_revenue, available_seats
    
    if num_tickets <= 0:
        print("Lỗi: Số lượng vé hủy phải lớn hơn 0.")
        return flight_revenue, available_seats
    
    if available_seats + num_tickets > TOTAL_SEATS:
        print("Thao tác hủy không hợp lệ - số vé hủy vượt quá số vé đã bán.")
        return flight_revenue, available_seats
    
    refund_price = num_tickets * BASE_PRICE * 0.8
    available_seats += num_tickets
    flight_revenue -= refund_price
    print(f'Hủy vé thành công. Hệ thống đã hoàn lại: ${refund_price:.1f} (80% giá cơ bản)')
    print(f"Ghế trống hiện tại: {available_seats}")
    return flight_revenue, available_seats

def show(BASE_PRICE, flight_revenue, available_seats):
    print("--- TÌNH TRẠNG CHUYẾN BAY VN2026 ---")
    print(f"Sức chứa tối đa: {BASE_PRICE}")
    print(f"Ghế đã đặt: {50 - available_seats}")
    print(f"Ghế trống: {available_seats}")
    print(f"Tổng doanh thu hiện tại: ${flight_revenue:.1f}")
available_seats = 50
flight_revenue = 0.0
BASE_PRICE = 2000.0

while True:
    choose = input("""
                    ============= SKYBOOKING SYSTEM =============
                        Chuyến bay: VN2026 | Khởi hành: Hà Nội
                        1. Đặt vé máy bay
                        2. Hủy vé & Hoàn tiền
                        3. Xem tình trạng chuyến bay
                        4. Đóng hệ thống
                    =============================================
                            Chọn chức năng (1-4): """)
    match choose:
        case '1':
            print("1. Đặt vé máy bay")
            flight_revenue, available_seats = add_fly(BASE_PRICE, flight_revenue, available_seats)
        case '2':
            print("2. Hủy vé & Hoàn tiền")
            flight_revenue, available_seats = refund(BASE_PRICE, flight_revenue, available_seats)
        case '3':
            print("3. Xem tình trạng chuyến bay")
            show(BASE_PRICE, flight_revenue, available_seats)
        case '4':
            print("4. Đóng hệ thống")
            break
        case _:
            print("Lựa chọn không hợp lệ. Vui lòng chọn 1-4.")

