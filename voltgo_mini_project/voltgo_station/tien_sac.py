BANG_GIA = [(10, 3500), (20, 4000), (None, 4500)]


def tien_sac(kwh, bang_gia=BANG_GIA):
    # Đệ quy theo số bậc đã sử dụng, không sao chép bảng giá.
    def tinh(con_lai, vi_tri):
        if con_lai == 0:
            return 0
        so_kwh, don_gia = bang_gia[vi_tri]
        if so_kwh is None or con_lai <= so_kwh:
            return con_lai * don_gia
        return so_kwh * don_gia + tinh(con_lai - so_kwh, vi_tri + 1)

    if type(kwh) is not int or kwh < 0:
        raise ValueError('Số kWh phải là số nguyên từ 1 đến 200')
    return tinh(kwh, 0)


def dinh_dang_tien(so_tien):
    return f'{so_tien:,}'.replace(',', '.')
