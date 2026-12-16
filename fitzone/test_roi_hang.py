"""Mục 4.7 (Pha 2): kiểm thử phương thức roi_hang của LinkedQueue.
Chạy trong thư mục fitzone: python -m pytest -q test_roi_hang.py
Khi viết thân hàm test, xoá dòng assert False đi kèm.
"""
from hang_doi import LinkedQueue


def test_roi_hoi_vien_cuoi_hang():
    # Tạo hàng GY-111, GY-222, GY-333
    q = LinkedQueue()
    for ma in ["GY-111", "GY-222", "GY-333"]:
        q.enqueue(ma)

    # Hội viên cuối hàng rời đi
    assert q.roi_hang("GY-333") is True
    assert q.to_list() == ["GY-111", "GY-222"]
    assert q.size() == 2

    # tail phải lùi về node đứng trước và không còn trỏ tiếp
    assert q.tail.value == "GY-222"
    assert q.tail.next is None
    assert q.head.value == "GY-111"

    # Thêm hội viên mới: phải nối đúng vào sau GY-222 (không bị mất do tail cũ)
    q.enqueue("GY-444")
    assert q.to_list() == ["GY-111", "GY-222", "GY-444"]
    assert q.tail.value == "GY-444"
    assert q.size() == 3


def test_roi_hoi_vien_dau_hang():
    # Tạo hàng GY-111, GY-222, GY-333
    q = LinkedQueue()
    for ma in ["GY-111", "GY-222", "GY-333"]:
        q.enqueue(ma)

    # Hội viên đầu hàng rời đi
    assert q.roi_hang("GY-111") is True
    assert q.to_list() == ["GY-222", "GY-333"]
    assert q.size() == 2

    # head phải chuyển sang node kế tiếp, tail giữ nguyên
    assert q.head.value == "GY-222"
    assert q.peek() == "GY-222"
    assert q.tail.value == "GY-333"

    # dequeue vẫn lấy đúng người đứng đầu hàng mới
    assert q.dequeue() == "GY-222"
    assert q.size() == 1