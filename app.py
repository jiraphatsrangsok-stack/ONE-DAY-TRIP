import os
from flask import Flask, render_template
import folium

app = Flask(__name__)

@app.route('/')
def index():
    # พิกัดศูนย์กลางของกลุ่มสถานที่ท่องเที่ยว (เฉลี่ยเพื่อให้แผนที่จับโฟกัสได้พอดี)
    center_coords = [16.4900, 99.5160]
    
    # สร้างแผนที่ Folium โดยใช้สไตล์คลีน (CartoDB Positron) เพื่อนำไปประยุกต์ใช้ CSS Filter ในหน้าเว็บให้ดูซอฟต์เหมือนภาพวาด
    my_map = folium.Map(
        location=center_coords,
        zoom_start=17,
        tiles='CartoDB Positron',
        zoom_control=True
    )

    # ข้อมูลสถานที่ท่องเที่ยว พร้อมคำบรรยาย และ URL รูปภาพ
    locations = [
        {
            "id": 1,
            "name": "ศาลหลักเมืองกำแพงเพชร",
            "lat": 16.4900118102585,
            "lon": 99.51609457156202,
            "desc": "สถานที่ศักดิ์สิทธิ์คู่บ้านคู่เมืองที่มีอายุเก่าแก่กว่า 700 ปี ตัวศาลทำจากศิลาแลงและไม้แกะสลักอย่างประณีต เป็นจุดเริ่มต้นในการเดินทางเพื่อความเป็นสิริมงคล",
            "img_url": "https://files.thailandtourismdirectory.go.th/assets/upload/info/attraction/457/20171023057b94ca0078f4c337fe826e893cf951010247.jpg",
            "gmaps_url": "https://www.google.com/maps/search/?api=1&query=16.4900118102585,99.51609457156202"
        },
        {
            "id": 2,
            "name": "โบราณสถาน วัดกลางนคร",
            "lat": 16.48931153117444,
            "lon": 99.51541244743214,
            "desc": "โบราณสถานเก่าแก่ที่ตั้งอยู่ใจกลางเมืองเก่ากำแพงเพชร โดดเด่นด้วยเจดีย์ประธานและฐานวิหารศิลาแลง สะท้อนถึงสถาปัตยกรรมและศิลปกรรมในยุคอดีตที่ยังคงสมบูรณ์",
            "img_url": "https://www.bloggang.com/data/s/shiryu/picture/1651369281.jpg",
            "gmaps_url": "https://www.google.com/maps/search/?api=1&query=16.48931153117444,99.51541244743214"
        },
        {
            "id": 3,
            "name": "เขตวังเมืองกำแพงเพชร (สระมน)",
            "lat": 16.490825414510585,
            "lon": 99.5167657233525,
            "desc": "บริเวณที่เคยเป็นพระราชวังโบราณของกษัตริย์ผู้ครองเมือง ปัจจุบันเหลือแนวคันดินและ 'สระมน' สระน้ำศักดิ์สิทธิ์โบราณที่ตั้งอยู่ร่มรื่นท่ามกลางแมกไม้",
            "img_url": "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcS89iy3euUMdtkbJiVQq6qejF9KhYUkl519OnN4NlXsAusBONh8hMwtou2j&s=10",
            "gmaps_url": "https://www.google.com/maps/search/?api=1&query=16.490825414510585,99.5167657233525"
        },
        {
            "id": 4,
            "name": "สำนักงานอุทยานประวัติศาสตร์กำแพงเพชร",
            "lat": 16.49113035244175,
            "lon": 99.51494331177022,
            "desc": "ศูนย์บริการข้อมูลนักท่องเที่ยวและแหล่งเรียนรู้ประวัติศาสตร์ จัดแสดงนิทรรศการ โมเดลจำลองเมือง และจำหน่ายตั๋วเข้าชมอุทยานประวัติศาสตร์มรดกโลก",
            "img_url": "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcTPzG6NXU-cTCbfntF1096K0gH2PbOrdv-IYfzHaSo1QRjZFeXegcSSvtA&s=10",
            "gmaps_url": "https://www.google.com/maps/search/?api=1&query=16.49113035244175,99.51494331177022"
        },
        {
            "id": 5,
            "name": "โบราณสถานวัดช้างเผือก",
            "lat": 16.488753093239016,
            "lon": 99.51697580831657,
            "desc": "โบราณสถานที่อยู่นอกกำแพงเมืองด้านทิศใต้ มีโครงสร้างสถาปัตยกรรมแบบกลุ่มเจดีย์และวิหารขนาดใหญ่ บรรยากาศเงียบสงบ เหมาะแก่การมาศึกษาลายเส้นสถาปัตยกรรมคลาสสิก",
            "img_url": "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcTLT1i490gzzgM3rvKopAba8sOU6ca3zg1ynePn7tSEyjNCpdJzGTZW5Wk&s=10",
            "gmaps_url": "https://www.google.com/maps/search/?api=1&query=16.488753093239016,99.51697580831657"
        }
    ]

    # วาดเส้นทางเชื่อมโยงทริป (Artistic Route Line) เส้นประสีดินเผา
    route_points = [[loc["lat"], loc["lon"]] for loc in locations]
    folium.PolyLine(
        route_points,
        color="#B85C38",
        weight=4,
        opacity=0.7,
        dash_array='8, 8'
    ).add_to(my_map)

    # ปักหมุดมาร์กเกอร์สีโทนสีน้ำตาลอิฐศิลาแลง พร้อมปรับแต่ง Popup
    for loc in locations:
        icon_html = f"""
        <div style="
            background-color: #B85C38;
            width: 32px;
            height: 32px;
            border-radius: 50% 50% 50% 0;
            transform: rotate(-45deg);
            display: flex;
            align-items: center;
            justify-content: center;
            color: white;
            font-weight: 600;
            border: 2px solid #FAF6F0;
            box-shadow: 0px 3px 6px rgba(0,0,0,0.2);
            font-family: 'Prompt', sans-serif;
        ">
            <div style="transform: rotate(45deg); font-size: 13px;">{loc['id']}</div>
        </div>
        """
        
        popup_html = f"""
        <div style="font-family: 'Prompt', sans-serif; width: 220px; padding: 5px;">
            <h4 style="margin: 0 0 5px 0; color: #B85C38; font-size: 14px;">{loc['id']}. {loc['name']}</h4>
            <p style="margin: 0 0 8px 0; font-size: 12px; color: #555; line-height: 1.4;">{loc['desc'][:60]}...</p>
            <a href="{loc['gmaps_url']}" target="_blank" style="
                display: inline-block;
                background-color: #3C4A3E;
                color: #FAF6F0;
                padding: 4px 8px;
                font-size: 11px;
                text-decoration: none;
                border-radius: 4px;
            ">เปิดใน Google Maps ➔</a>
        </div>
        """
        
        folium.Marker(
            location=[loc["lat"], loc["lon"]],
            popup=folium.Popup(popup_html, max_width=260),
            icon=folium.DivIcon(html=icon_html, icon_size=(32, 32), icon_anchor=(16, 32))
        ).add_to(my_map)

    # แปลงแผนที่เป็น HTML String
    map_html = my_map._repr_html_()
    
    # ลิงก์สำหรับปุ่ม "Explore Route" ภาพรวมทริปทั้งหมดบน Google Maps
    all_route_gmaps = f"https://www.google.com/maps/dir/{locations[0]['lat']},{locations[0]['lon']}/{locations[1]['lat']},{locations[1]['lon']}/{locations[2]['lat']},{locations[2]['lon']}/{locations[3]['lat']},{locations[3]['lon']}/{locations[4]['lat']},{locations[4]['lon']}"

    return render_template('index.html', locations=locations, map_html=map_html, all_route_gmaps=all_route_gmaps)

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5020)
