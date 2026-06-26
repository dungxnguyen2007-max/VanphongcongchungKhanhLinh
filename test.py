from fastapi import FastAPI
from fastapi.responses import HTMLResponse

app = FastAPI()

@app.get("/", response_class=HTMLResponse)
async def home():
    return """
<!DOCTYPE html>
<html lang="vi">
<head>
<meta charset="UTF-8">
<title>Văn phòng công chứng Khánh Linh</title>

<style>
*{
    margin:0;
    padding:0;
    box-sizing:border-box;
    font-family:Arial,Helvetica,sans-serif;
}

body{
    background:#f4f6f9;
    color:#333;
}

header{
    background:#003366;
    color:white;
    padding:20px;
    text-align:center;
}

header h1{
    font-size:38px;
}

header p{
    margin-top:10px;
    font-size:18px;
}

nav{
    background:#00509e;
    text-align:center;
    padding:15px;
}

nav a{
    color:white;
    text-decoration:none;
    margin:0 20px;
    font-size:18px;
}

nav a:hover{
    color:gold;
}

.banner{
    background:linear-gradient(rgba(0,51,102,.7),rgba(0,51,102,.7)),
    url("https://images.unsplash.com/photo-1521791136064-7986c2920216?auto=format&fit=crop&w=1600&q=80");
    background-size:cover;
    background-position:center;
    color:white;
    text-align:center;
    padding:120px 20px;
}

.banner h2{
    font-size:50px;
    margin-bottom:20px;
}

.banner p{
    font-size:22px;
}

.section{
    padding:60px 10%;
}

.section h2{
    text-align:center;
    color:#003366;
    margin-bottom:40px;
    font-size:35px;
}

.cards{
    display:flex;
    flex-wrap:wrap;
    justify-content:center;
    gap:30px;
}

.card{
    background:white;
    width:300px;
    padding:30px;
    border-radius:12px;
    box-shadow:0 5px 15px rgba(0,0,0,.15);
    text-align:center;
}

.card h3{
    color:#003366;
    margin-bottom:15px;
}

.card:hover{
    transform:translateY(-8px);
    transition:.3s;
}

.info{
    display:grid;
    grid-template-columns:1fr 1fr;
    gap:40px;
}

.box{
    background:white;
    padding:30px;
    border-radius:12px;
    box-shadow:0 5px 15px rgba(0,0,0,.15);
}

.box h3{
    color:#003366;
    margin-bottom:20px;
}

footer{
    background:#003366;
    color:white;
    text-align:center;
    padding:30px;
    margin-top:50px;
}

</style>

</head>

<body>

<header>

<h1>VĂN PHÒNG CÔNG CHỨNG KHÁNH LINH</h1>

<p>Uy tín - Chuyên nghiệp - Chính xác - Tận tâm</p>

</header>

<nav>

<a href="#">Trang chủ</a>
<a href="#">Giới thiệu</a>
<a href="#">Dịch vụ</a>
<a href="#">Tin tức</a>
<a href="#">Liên hệ</a>

</nav>

<section class="banner">

<h2>Bảo vệ giá trị pháp lý cho mọi giao dịch</h2>

<p>Đội ngũ công chứng viên nhiều kinh nghiệm, phục vụ nhanh chóng và tận tâm.</p>

</section>

<section class="section">

<h2>DỊCH VỤ CỦA CHÚNG TÔI</h2>

<div class="cards">

<div class="card">
<h3>Công chứng hợp đồng</h3>
<p>Mua bán, chuyển nhượng, tặng cho, thế chấp và các hợp đồng dân sự.</p>
</div>

<div class="card">
<h3>Chứng thực giấy tờ</h3>
<p>Chứng thực bản sao, chữ ký và các giấy tờ theo quy định pháp luật.</p>
</div>

<div class="card">
<h3>Tư vấn pháp lý</h3>
<p>Hướng dẫn hồ sơ, thủ tục công chứng nhanh chóng và chính xác.</p>
</div>

<div class="card">
<h3>Di chúc - Thừa kế</h3>
<p>Công chứng di chúc, khai nhận và phân chia di sản thừa kế.</p>
</div>

<div class="card">
<h3>Hợp đồng doanh nghiệp</h3>
<p>Công chứng hồ sơ thành lập, góp vốn và chuyển nhượng doanh nghiệp.</p>
</div>

<div class="card">
<h3>Dịch vụ ngoài giờ</h3>
<p>Hỗ trợ công chứng tại nhà, bệnh viện và các địa điểm theo yêu cầu.</p>
</div>

</div>

</section>

<section class="section">

<h2>THÔNG TIN LIÊN HỆ</h2>

<div class="info">

<div class="box">

<h3>Địa chỉ</h3>

<p>📍 Thành phố Vĩnh Yên, Tỉnh Vĩnh Phúc</p>

<br>

<p>📞 Hotline: 0985 638 077</p>

<br>

<p>✉ Email: khanhlinh@gmail.com</p>

</div>

<div class="box">

<h3>Giờ làm việc</h3>

<p>Thứ 2 - Thứ 6: 07:30 - 17:30</p>

<br>

<p>Thứ 7: 07:30 - 11:30</p>

<br>

<p>Chủ nhật: Nghỉ</p>

</div>

</div>

</section>

<footer>

<h3>Văn phòng công chứng Khánh Linh</h3>

<br>

<p>Uy tín - Chuyên nghiệp - Phục vụ tận tâm</p>

<p>© 2026 All Rights Reserved</p>

</footer>

</body>
</html>
"""