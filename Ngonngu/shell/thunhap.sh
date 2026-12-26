FILE="$HOME/tit_2400150/dulieu/nhanvien.csv"

if [ ! -f "$FILE" ]; then
    echo "Khong tim thay file nhanvien.csv"
    exit 1
fi

echo "Hoten,Tongthu nhap"
awk -F',' 'NR > 1 {
    hoten = $1
    luong = $3 + 0
    thuong = $4 + 0
    tong = luong + thuong
    printf "%s,%d\n", hoten, tong
}' "$FILE"
