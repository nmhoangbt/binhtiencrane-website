# -*- coding: utf-8 -*-
"""Industries, safety, careers, service areas and page texts (vi + en)."""

INDUSTRIES = [{'cat': 'oil',
  'img': 'loc-dau-nghi-son-1',
  'name': {'vi': 'Dầu khí & lọc hóa dầu', 'en': 'Oil, gas & petrochemical'},
  'd': {'vi': 'Nâng tháp, bồn, mô-đun tại Dung Quất, Nghi Sơn, Long Sơn.', 'en': 'Columns, vessels and modules at Dung Quat, Nghi Son, Long Son.'}},
 {'cat': 'power',
  'img': 'nhiet-dien-van-phong-1',
  'name': {'vi': 'Nhiệt điện & thủy điện', 'en': 'Thermal & hydro power'},
  'd': {'vi': 'Lò hơi, kết cấu nhà máy tại Mông Dương, Vân Phong, Thái Bình, Nghi Sơn.',
        'en': 'Boilers and plant structures at Mong Duong, Van Phong, Thai Binh, Nghi Son.'}},
 {'cat': 'wind',
  'img': 'dien-gio-phong-huy-3',
  'name': {'vi': 'Điện gió', 'en': 'Wind power'},
  'd': {'vi': 'Vận chuyển cẩu lên đồi, nâng tháp, vỏ máy (nacelle), cánh quạt.', 'en': 'Moving cranes uphill, lifting towers, nacelles and blades.'}},
 {'cat': 'bridge',
  'img': 'cau-hai-phong-1',
  'name': {'vi': 'Cầu & hạ tầng giao thông', 'en': 'Bridges & infrastructure'},
  'd': {'vi': 'Lắp dầm, vòm thép cầu tại Hải Phòng, Hà Nội, TP. HCM.', 'en': 'Girder and steel-arch erection in Hai Phong, Hanoi and HCMC.'}},
 {'cat': 'port',
  'img': 'cang-mipec-2',
  'name': {'vi': 'Cảng biển & đóng tàu', 'en': 'Ports & shipyards'},
  'd': {'vi': 'Lắp cẩu bờ, cổng trục, bốc xếp hàng dự án tại cảng.', 'en': 'Quay cranes, gantries and project cargo at ports.'}},
 {'cat': 'factory',
  'img': 'vinfast-hai-phong-1',
  'name': {'vi': 'Nhà máy công nghiệp', 'en': 'Industrial plants'},
  'd': {'vi': 'Lắp máy, dây chuyền tại VinFast, Hòa Phát, VNT19, nhà máy kính.',
        'en': 'Machines and lines at VinFast, Hoa Phat, VNT19 and glass plants.'}}]

SAFETY = {'slug': {'vi': 'an-toan', 'en': 'safety'},
 'img': 'nang-ha-thiet-bi-nang',
 'title': {'vi': 'An toàn lao động trong nâng hạ (HSE)', 'en': 'Health, safety & environment (HSE)'},
 'desc': {'vi': 'Cách Bình Tiến Crane kiểm soát an toàn khi nâng hạ: phương án nâng, kiểm định thiết bị, vận hành viên có chứng chỉ, họp an toàn đầu '
                'ca, bảo dưỡng tại xưởng.',
          'en': 'How Binh Tien Crane keeps lifting safe: lift plans, inspected equipment, certified operators, toolbox talks and in-house '
                'maintenance.'},
 'lead': {'vi': 'An toàn là điều kiện đầu tiên của mọi ca nâng. Phương châm của Bình Tiến là An toàn – Hiệu quả – Chất lượng – Uy tín, và an toàn '
                'đứng đầu.',
          'en': 'Safety is the first condition of every lift. Our motto is Safety – Efficiency – Quality – Trust, and safety comes first.'},
 'items': {'vi': [('Phương án nâng',
                   'Ca nâng nặng hoặc phức tạp có phương án nâng: chọn cẩu theo bảng tải, vị trí đặt cẩu, cáp và phụ kiện, trình tự nâng.'),
                  ('Kiểm định thiết bị', 'Cẩu và phụ kiện nâng được kiểm định theo quy định; hồ sơ kiểm định gửi kèm khi huy động.'),
                  ('Con người', 'Vận hành viên và rigger được đào tạo, có chứng chỉ phù hợp; chỉ huy công trường giám sát tại hiện trường.'),
                  ('Họp an toàn đầu ca', 'Phổ biến công việc, rủi ro và tín hiệu trước khi bắt đầu; khoanh vùng khu vực nâng.'),
                  ('Bảo dưỡng tại xưởng', 'Đội thợ máy, thợ điện bảo dưỡng định kỳ tại xưởng Đình Vũ, Hải Phòng.'),
                  ('Nền và thời tiết', 'Đánh giá nền, lót thép tấm khi cần; dừng nâng khi gió vượt giới hạn của nhà sản xuất.')],
           'en': [('Lift planning',
                   'Heavy or complex lifts get a lift plan: crane chosen from its load chart, set-up position, rigging and sequence.'),
                  ('Inspected equipment', 'Cranes and lifting gear are inspected as required by regulation; certificates travel with the equipment.'),
                  ('People', 'Operators and riggers are trained and hold the relevant certificates; site managers supervise on site.'),
                  ('Toolbox talks', 'Tasks, risks and signals are briefed before each shift and the lift zone is barricaded.'),
                  ('Workshop maintenance', 'Our mechanics and electricians service the fleet at the Dinh Vu workshop in Hai Phong.'),
                  ('Ground and weather',
                   "Ground is assessed and matted with steel plates where needed; lifts stop when wind exceeds the manufacturer's limit.")]}}

CAREERS = {'slug': {'vi': 'tuyen-dung', 'en': 'careers'},
 'img': 'xe-cau-banh-xich-kobelco-binh-tien',
 'title': {'vi': 'Tuyển dụng vận hành cẩu, rigger, thợ máy', 'en': 'Careers: crane operators, riggers, mechanics'},
 'desc': {'vi': 'Bình Tiến Crane tuyển vận hành cẩu, rigger, thợ sửa chữa, lái xe đầu kéo và kỹ sư nâng hạ tại Hải Phòng. Gửi hồ sơ qua email '
                'binhtien68@gmail.com.',
          'en': 'Binh Tien Crane hires crane operators, riggers, mechanics, trailer drivers and lifting engineers in Hai Phong. Send your CV to '
                'binhtien68@gmail.com.'},
 'lead': {'vi': 'Đội ngũ vận hành viên, rigger, kỹ thuật viên là nền tảng của Bình Tiến. Chúng tôi luôn nhận hồ sơ cho các vị trí dưới đây.',
          'en': 'Our operators, riggers and technicians are the core of Binh Tien. We welcome applications for the roles below at any time.'},
 'roles': {'vi': [('Vận hành cẩu bánh xích, bánh lốp', 'Có chứng chỉ vận hành cẩu phù hợp; sẵn sàng đi công trình các tỉnh.'),
                  ('Rigger / tín hiệu viên', 'Buộc móc, ra tín hiệu, phối hợp vận hành viên theo phương án nâng.'),
                  ('Thợ sửa chữa cơ khí – thủy lực, thợ điện', 'Bảo dưỡng, sửa chữa cẩu và xe nâng tại xưởng Đình Vũ và công trường.'),
                  ('Lái xe đầu kéo, mooc lùn', 'Có bằng lái phù hợp; vận chuyển thiết bị nặng liên tỉnh.'),
                  ('Kỹ sư nâng hạ / chỉ huy công trường', 'Lập phương án nâng, giám sát thi công, làm việc với nhà thầu trong và ngoài nước.')],
           'en': [('Crawler and mobile crane operator', 'Relevant crane operator certificate; willing to travel to sites nationwide.'),
                  ('Rigger / signaller', 'Slinging, signalling and working with operators to the lift plan.'),
                  ('Mechanical, hydraulic and electrical technician', 'Servicing cranes and forklifts at Dinh Vu workshop and on site.'),
                  ('Tractor and low-bed driver', 'Appropriate driving licence; inter-provincial heavy equipment transport.'),
                  ('Lifting engineer / site manager', 'Lift planning, site supervision, working with local and international contractors.')]},
 'how': {'vi': 'Gửi CV (ghi rõ vị trí, chứng chỉ, kinh nghiệm) tới binhtien68@gmail.com hoặc gọi hotline 0984 789 899 trong giờ hành chính.',
         'en': 'Send your CV (role, certificates, experience) to binhtien68@gmail.com or call the hotline +84 984 789 899 during office hours.'}}

AREAS = [{'key': 'haiphong',
  'slug': {'vi': 'cho-thue-xe-cau-hai-phong', 'en': 'crane-rental-hai-phong'},
  'name': {'vi': 'Hải Phòng', 'en': 'Hai Phong'},
  'img': 'xe-cau-binh-tien-hai-phong',
  'projects': ['vinfast', 'hpbridge', 'mipec', 'hpshipyard', 'catba'],
  'refs': ['Dệt may Đình Vũ', 'Cầu Bính, cầu Rào 2'],
  'intro': {'vi': 'Văn phòng và xưởng Bình Tiến đều ở Hải Phòng: 43 Lê Lai (phường Ngô Quyền) và 156 Chùa Vẽ – Đình Vũ (phường Đông Hải). Cẩu, xe '
                  'nâng và xe vận tải xuất phát ngay tại chỗ tới các KCN Đình Vũ, Nam Đình Vũ, Tràng Duệ, VSIP, DEEP C, An Dương và các cảng biển.',
            'en': 'Our office and workshop are both in Hai Phong: 43 Le Lai (Ngo Quyen Ward) and 156 Chua Ve – Dinh Vu (Dong Hai Ward). Cranes, '
                  'forklifts and trucks leave from here for Dinh Vu, Nam Dinh Vu, Trang Due, VSIP, DEEP C and An Duong industrial zones and the '
                  'seaports.'}},
 {'key': 'quangninh',
  'slug': {'vi': 'cho-thue-xe-cau-quang-ninh', 'en': 'crane-rental-quang-ninh'},
  'name': {'vi': 'Quảng Ninh', 'en': 'Quang Ninh'},
  'img': 'nhiet-dien-mong-duong-1',
  'projects': ['mongduong'],
  'refs': ['Nhiệt điện Quảng Ninh, Uông Bí, Thăng Long'],
  'intro': {'vi': 'Quảng Ninh nằm sát Hải Phòng nên Bình Tiến huy động cẩu nhanh cho các nhà máy nhiệt điện, khu công nghiệp và công trình ven biển. '
                  'Chúng tôi đã làm tại Nhiệt điện Mông Dương I & II, Quảng Ninh, Uông Bí và Thăng Long.',
            'en': 'Quang Ninh borders Hai Phong, so we mobilise cranes quickly to power plants, industrial zones and coastal works. We have worked '
                  'at Mong Duong I & II, Quang Ninh, Uong Bi and Thang Long power plants.'}},
 {'key': 'thanhhoa',
  'slug': {'vi': 'cho-thue-xe-cau-thanh-hoa', 'en': 'crane-rental-thanh-hoa'},
  'name': {'vi': 'Thanh Hóa', 'en': 'Thanh Hoa'},
  'img': 'loc-dau-nghi-son-2',
  'projects': ['nghison', 'nghisontpp', 'bimson'],
  'refs': [],
  'intro': {'vi': 'Khu kinh tế Nghi Sơn là nơi Bình Tiến có nhiều năm thi công: Liên hợp Lọc hóa dầu Nghi Sơn, Nhiệt điện Nghi Sơn I & II và Nhà máy '
                  'xi măng Bỉm Sơn. Cẩu bánh xích được vận chuyển bằng mooc lùn từ Hải Phòng.',
            'en': 'Nghi Son Economic Zone is where we have worked for years: Nghi Son Refinery, Nghi Son I & II power plants and Bim Son cement '
                  'plant. Crawler cranes travel there by low-bed from Hai Phong.'}},
 {'key': 'quangngai',
  'slug': {'vi': 'cho-thue-xe-cau-quang-ngai', 'en': 'crane-rental-quang-ngai'},
  'name': {'vi': 'Quảng Ngãi', 'en': 'Quang Ngai'},
  'img': 'loc-dau-dung-quat-1',
  'projects': ['dungquat', 'vnt19', 'hoaphat'],
  'refs': ['Doosan Industrial'],
  'intro': {'vi': 'Tại Khu kinh tế Dung Quất, Bình Tiến đã cung cấp cẩu cho Nhà máy Lọc dầu Dung Quất, Doosan, Khu liên hợp gang thép Hòa Phát và '
                  'Nhà máy giấy VNT19.',
            'en': 'In Dung Quat Economic Zone we have supplied cranes to Dung Quat Refinery, Doosan, Hoa Phat Steel Complex and VNT19 Paper '
                  'Factory.'}}]

HOME = {'h1': {'vi': 'Cho thuê <em>xe cẩu, xe nâng</em> & giải pháp nâng hạ', 'en': '<em>Crane & forklift</em> rental, lifting solutions'},
 'lead': {'vi': 'Công ty Cổ phần Bình Tiến (Bình Tiến Crane) cho thuê xe cẩu, xe nâng, xe nâng người, xe vận tải và thi công nâng hạ, lắp dựng tại '
                'Hải Phòng và trên khắp cả nước.',
          'en': 'Binh Tien Joint Stock Company (Binh Tien Crane) rents cranes, forklifts, manlifts and trucks, and carries out lifting and erection '
                'works from Hai Phong across Vietnam.'},
 'about_p': {'vi': 'Thiết bị nhập khẩu từ Nhật Bản và Đức, đội ngũ quản lý và vận hành lành nghề. Bình Tiến đã làm việc với Technip, Doosan, '
                   'Hyundai, IHI, LILAMA và nhiều nhà thầu trong, ngoài nước.',
             'en': 'Equipment imported from Japan and Germany, experienced managers and operators. We have worked with Technip, Doosan, Hyundai, '
                   'IHI, LILAMA and many local and international contractors.'},
 'cite': {'vi': 'Khách hàng của Bình Tiến Crane', 'en': 'Binh Tien Crane client'}}

ABOUT = {'intro': {'vi': ['Công ty Cổ phần Bình Tiến (Bình Tiến Crane) chuyên cung cấp giải pháp cho xây dựng công nghiệp: nâng hạ, lắp đặt máy móc, cho '
                  'thuê thiết bị, vận tải, kho bãi.',
                  'Kinh nghiệm làm việc với nhiều nhà thầu lớn trong và ngoài nước là minh chứng cho chất lượng dịch vụ và mức giá hợp lý của chúng '
                  'tôi. Đó cũng là lý do các đối tác tin tưởng và tiếp tục hợp tác với Bình Tiến. Chúng tôi tự hào là một trong những đơn vị cho '
                  'thuê cẩu uy tín tại Việt Nam.',
                  'Với thiết bị nhập khẩu từ Nhật Bản và Đức, đội ngũ quản lý và công nhân vận hành thành thạo, Bình Tiến đã cộng tác với Technip '
                  '(Pháp); AES, BP, Chevron, ExxonMobil, Shell (Mỹ); Doosan, Hyundai, GS, SK, Chunjo, Sungdo-Eng (Hàn Quốc); IHI, TOA, Nippon, '
                  'Bridgestone, Marubeni, Sumitomo-Mitsui (Nhật Bản); Jansens & Dieperink (Hà Lan); MT Højgaard (Đan Mạch); LILAMA, ATAD, SEICO, '
                  'Coteccons, Alpha, Hòa Bình (Việt Nam) và nhiều đơn vị khác.'],
           'en': ['Binh Tien Joint Stock Company (Binh Tien Crane) provides solutions for industrial construction: lifting, machinery installation, '
                  'equipment rental, transport, yards and warehousing.',
                  'Our long experience with major domestic and international contractors is the evidence of our service quality and fair pricing, '
                  'and the reason partners keep coming back. We are proud to be one of the most reliable crane rental providers in Vietnam.',
                  'With equipment imported from Japan and Germany and skilled managers and operators, we have worked with Technip (France); AES, BP, '
                  'Chevron, ExxonMobil, Shell (USA); Doosan, Hyundai, GS, SK, Chunjo, Sungdo-Eng (Korea); IHI, TOA, Nippon, Bridgestone, Marubeni, '
                  'Sumitomo-Mitsui (Japan); Jansens & Dieperink (Netherlands); MT Højgaard (Denmark); LILAMA, ATAD, SEICO, Coteccons, Alpha, Hoa '
                  'Binh (Vietnam) and more.']},
 'biz': {'vi': ['Vận tải hàng hóa đường bộ, đường thủy',
                'Mua bán xe, máy xúc, máy ủi',
                'Bốc xếp, nâng hạ hàng hóa, dịch vụ cẩu',
                'Xây dựng công trình dân dụng, công nghiệp, giao thông, san lấp',
                'Dịch vụ xuất nhập khẩu, giao nhận ủy thác',
                'Cho thuê phương tiện, thiết bị thi công cơ giới',
                'Kho ngoại quan, kho lạnh'],
         'en': ['Road and waterway transport',
                'Trading of vehicles, excavators and bulldozers',
                'Stevedoring, cargo handling and crane lifting',
                'Civil, industrial and transport construction, levelling',
                'Import/export and forwarding services',
                'Rental of vehicles and construction machinery',
                'Bonded and cold-storage warehousing']},
 'motto_p': {'vi': 'Chúng tôi mong muốn hợp tác cùng các doanh nghiệp trong và ngoài nước.',
             'en': 'We look forward to working with domestic and international companies.'},
 'rep': {'vi': 'Nguyễn Mậu Tiến – Giám đốc', 'en': 'Nguyen Mau Tien – Director'},
 'trade_name': {'vi': 'Binh Tien Joint Stock Company', 'en': 'Công ty Cổ phần Bình Tiến'}}

TEXT = {'scope': {'vi': 'Hạng mục', 'en': 'Scope'},
 'eq_for_svc': {'vi': 'Thiết bị phục vụ dịch vụ này:', 'en': 'Equipment used for this service:'},
 'motto_h': {'vi': 'Phương châm', 'en': 'Our motto'},
 'biz_h': {'vi': 'Ngành nghề kinh doanh', 'en': 'Business lines'},
 'info_h': {'vi': 'Thông tin chung', 'en': 'General information'},
 'lbl_company': {'vi': 'Tên công ty', 'en': 'Company'},
 'lbl_trade': {'vi': 'Tên giao dịch', 'en': 'Vietnamese name'},
 'lbl_office': {'vi': 'Trụ sở', 'en': 'Head office'},
 'lbl_rep': {'vi': 'Người đại diện', 'en': 'Representative'},
 'quote_subj': {'vi': 'Yêu cầu báo giá thuê thiết bị – website', 'en': 'Equipment rental quote request – website'},
 'area_title': {'vi': 'Cho thuê xe cẩu tại {name} – cẩu, xe nâng, xe vận tải', 'en': 'Crane rental in {name} – cranes, forklifts, trucks'},
 'area_desc': {'vi': 'Cho thuê xe cẩu tại {name}: cẩu bánh xích, bánh lốp, xe nâng, xe vận tải kèm vận hành viên. Đã thi công tại {projects}.',
               'en': 'Crane rental in {name}: crawler and mobile cranes, forklifts and trucks with operators. Projects include {projects}.'},
 'proj_title': {'vi': 'Dự án {name}', 'en': '{name} project'},
 'workshop_dept': {'vi': 'Xưởng dịch vụ Đình Vũ', 'en': 'Dinh Vu Service Workshop'},
 'language': {'vi': 'Ngôn ngữ', 'en': 'Language'},
 'news_note': {'vi': '', 'en': ''},
 'area_link': {'vi': 'Cho thuê xe cẩu tại {name}', 'en': 'Crane rental in {name}'},
 'projects_in_name': {'vi': 'Dự án tại {name}', 'en': 'Projects in {name}'}}

