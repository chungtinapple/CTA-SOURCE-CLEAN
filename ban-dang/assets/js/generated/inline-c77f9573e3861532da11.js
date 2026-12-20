
    const CONFIG = {
      // Số giờ bắt đầu hiện cảnh báo vàng và số giờ tối đa trước khi ẩn giá tự động
      PRICE_WARN_HOURS: 24,
      PRICE_MAX_AGE_HOURS: 48,
      // Địa chỉ chỉ dùng cho biên bản in và tooltip địa điểm khi chủ shop điền, mặc định để trống
      SHOP_ADDRESS_FULL: "",
      // Danh sách cơ sở hiển thị ở Footer (mảng rỗng sẽ hiển thị Giao tận nơi TP.HCM & Ship COD toàn quốc)
      BRANCHES: [],
      // Khu vực và hình thức giao/nhận tận nơi tại TP.HCM (gồm Bình Dương cũ)
      LOCAL_AREA_LABEL: "Khu vực cần tư vấn",
      LOCAL_DELIVERY_LABEL: "Đề nghị shop tư vấn giao / nhận",
      // Phí giao/nhận tận nơi tại TP.HCM: đặt 0 nếu miễn phí, hoặc nhập số tiền
      LOCAL_FEE: 0,
      LOCAL_NOTE: "Chưa chốt phí và thời gian giao",
      // Địa chỉ/cách nhận máy cũ gửi từ tỉnh khác (để trống sẽ báo khách nhận địa chỉ qua Zalo sau khi chốt giá)
      REMOTE_RECEIVE_NOTE: "",
      // Phí ship COD tiêu chuẩn cho các tỉnh khác
      SHIP_FEE_DEFAULT: 45000,
      // Bản máy bán ra tại cửa hàng: để trống "", hoặc điền "LL/A", "VN/A"
      STOCK_REGION: "VN/A",
      // Dòng cam kết và thời hạn bảo hành hiển thị trên cửa hàng
      GUARANTEE_LINE: "Ảnh minh họa. Tình trạng, giá và bảo hành được xác nhận theo từng chiếc.",
      WARRANTY_TEXT: "Theo hồ sơ từng chiếc được shop xác nhận",
      WARRANTY_TEXT_NEW: "Đối chiếu tình trạng bảo hành Apple của chiếc thực tế",
      // Dải khuyến mãi trên cùng (B1)
      PROMO_STRIP: [{label:"CHUNG TÍN APPLE",pill:"2.0",note:"Xem máy • Thu cũ • Tư vấn"}],
      // Dải 3 ô cam kết dưới Hero (B5)
      TRUST_BANNER: [{title:"HIỂU RÕ CHIẾC MÁY",sub:"Ảnh minh họa được ghi rõ"},{title:"ĐỊNH GIÁ MINH BẠCH",sub:"Xem từng khoản khấu trừ"},{title:"XÁC NHẬN TRƯỚC GIAO DỊCH",sub:"Đúng máy • Đúng giá • Đúng người nhận"}],
      // Danh sách đánh giá Khách hàng nói gì (tên, nội dung, ảnh tùy chọn; để mảng rỗng sẽ tự động ẩn)
      REVIEWS: [],
      // Danh sách bài viết Tin tức mới (B13 - để mảng rỗng sẽ tự động ẩn toàn bộ khu vực Tin tức)
      NEWS: [],
      // Liên kết mạng xã hội ở Footer (B14 - chỉ hiển thị icon nào có link hợp lệ)
      SOCIAL: {
        facebook: "",
        tiktok: "",
        youtube: "",
        instagram: ""
      },
      // Bản đồ đường dẫn hình ảnh sản phẩm và dòng máy (Mục D)
      IMAGE_MAP: {
        logo: "images/logo/logo.svg",
        og: "/images/og/og-image.webp",
        hero: [
          { desktop: "images/hero/slide-1.webp", mobile: "images/hero/slide-1-m.webp" },
          { desktop: "images/hero/slide-2.webp", mobile: "images/hero/slide-2-m.webp" },
          { desktop: "images/hero/slide-3.webp", mobile: "images/hero/slide-3-m.webp" }
        ],
        products: {
          "up_13pm_256":     { src: "images/products/up_13pm_256.webp",     alt: "iPhone 13 Pro Max 256GB màu Xanh Sierra Blue (99%)" },
          "up_14pro_128":    { src: "images/products/up_14pro_128.webp",    alt: "iPhone 14 Pro 128GB màu Tím Deep Purple (99%)" },
          "up_14pm_256":     { src: "images/products/up_14pm_256.webp",     alt: "iPhone 14 Pro Max 256GB màu Tím Deep Purple (99%)" },
          "up_15pm_256":     { src: "images/products/up_15pm_256.webp",     alt: "iPhone 15 Pro Max 256GB màu Titan tự nhiên (99%)" },
          "up_16pro_128":    { src: "images/products/up_16pro_128.webp",    alt: "iPhone 16 Pro 128GB màu Titan sa mạc (Lướt 99%)" },
          "up_16pm_256":     { src: "images/products/up_16pm_256.webp",     alt: "iPhone 16 Pro Max 256GB màu Titan sa mạc (99%)" },
          "up_16pm_256_new": { src: "images/products/up_16pm_256_new.webp", alt: "iPhone 16 Pro Max 256GB màu Titan sa mạc (New Nguyên Seal)" },
          "up_17_256":       { src: "images/products/up_17_256.webp",       alt: "iPhone 17 256GB màu Xanh Băng (New Nguyên Seal)" },
          "up_17pro_256":    { src: "images/products/up_17pro_256.webp",    alt: "iPhone 17 Pro 256GB màu Cam Vũ Trụ (New Nguyên Seal)" },
          "up_17pm_256":     { src: "images/products/up_17pm_256.webp",     alt: "iPhone 17 Pro Max 256GB màu Cam Vũ Trụ (New Nguyên Seal)" }
        },
        models: {
          "iPhone 17 Pro Max":     { src: "images/models/iphone-17-pro-max.webp",     alt: "iPhone 17 Pro Max màu Cam Vũ Trụ" },
          "iPhone 17 Pro":         { src: "images/models/iphone-17-pro.webp",         alt: "iPhone 17 Pro màu Cam Vũ Trụ" },
          "iPhone 17":             { src: "images/models/iphone-17.webp",             alt: "iPhone 17 màu Xanh Băng" },
          "iPhone Air":            { src: "",            alt: "iPhone Air siêu mỏng" },
          "iPhone 16 Pro Max":     { src: "images/models/iphone-16-pro-max.webp",     alt: "iPhone 16 Pro Max màu Titan sa mạc" },
          "iPhone 16 Pro":         { src: "images/models/iphone-16-pro.webp",         alt: "iPhone 16 Pro màu Titan tự nhiên" },
          "iPhone 16 Plus":        { src: "images/models/iphone-16-plus.webp",        alt: "iPhone 16 Plus màu Xanh Lưu Ly" },
          "iPhone 16":             { src: "images/models/iphone-16.webp",             alt: "iPhone 16 màu Xanh Lưu Ly" },
          "iPhone 16e":            { src: "images/models/iphone-16e.webp",            alt: "iPhone 16e màu Trắng" },
          "iPhone 15 Pro Max":     { src: "images/models/iphone-15-pro-max.webp",     alt: "iPhone 15 Pro Max màu Titan tự nhiên" },
          "iPhone 15 Pro":         { src: "images/models/iphone-15-pro.webp",         alt: "iPhone 15 Pro màu Titan tự nhiên" },
          "iPhone 15 Plus":        { src: "images/models/iphone-15-plus.webp",        alt: "iPhone 15 Plus màu Xanh Lá" },
          "iPhone 15":             { src: "images/models/iphone-15.webp",             alt: "iPhone 15 màu Hồng" },
          "iPhone 14 Pro Max":     { src: "images/models/iphone-14-pro-max.webp",     alt: "iPhone 14 Pro Max màu Tím Deep Purple" },
          "iPhone 14 Pro":         { src: "images/models/iphone-14-pro.webp",         alt: "iPhone 14 Pro màu Tím Deep Purple" },
          "iPhone 14 Plus":        { src: "images/models/iphone-14-plus.webp",        alt: "iPhone 14 Plus màu Xanh Dương" },
          "iPhone 14":             { src: "images/models/iphone-14.webp",             alt: "iPhone 14 màu Xanh Dương" },
          "iPhone 13 Pro Max":     { src: "images/models/iphone-13-pro-max.webp",     alt: "iPhone 13 Pro Max màu Xanh Sierra Blue" },
          "iPhone 13 Pro":         { src: "images/models/iphone-13-pro.webp",         alt: "iPhone 13 Pro màu Xanh Sierra Blue" },
          "iPhone 13":             { src: "images/models/iphone-13.webp",             alt: "iPhone 13 màu Hồng" },
          "iPhone 13 mini":        { src: "",        alt: "iPhone 13 mini màu Trắng Starlight" },
          "iPhone 12 Pro Max":     { src: "images/models/iphone-12-pro-max.webp",     alt: "iPhone 12 Pro Max màu Xanh Pacific Blue" },
          "iPhone 12 Pro":         { src: "images/models/iphone-12-pro.webp",         alt: "iPhone 12 Pro màu Vàng Gold" },
          "iPhone 12":             { src: "images/models/iphone-12.webp",             alt: "iPhone 12 màu Tím" },
          "iPhone 12 mini":        { src: "",        alt: "iPhone 12 mini màu Xanh" },
          "iPhone 11 Pro Max":     { src: "images/models/iphone-11-pro-max.webp",     alt: "iPhone 11 Pro Max màu Xanh Midnight Green" },
          "iPhone 11 Pro":         { src: "images/models/iphone-11-pro.webp",         alt: "iPhone 11 Pro màu Xám Space Gray" },
          "iPhone 11":             { src: "images/models/iphone-11.webp",             alt: "iPhone 11 màu Trắng" },
          "iPhone XR":             { src: "images/models/iphone-xr.webp",             alt: "iPhone XR màu Đỏ Product Red" },
          "iPhone Xs":             { src: "images/models/iphone-xs.webp",             alt: "iPhone Xs màu Vàng Gold" },
          "iPhone SE (2020/2022)": { src: "",             alt: "iPhone SE màu Đen Midnight" },
          "iPhone 17e":            { src: "images/models/iphone-17e.webp",            alt: "iPhone 17e màu Trắng" }
        },
        colors: {
        "iPhone 11": {
                "slug": "iphone-11",
                "defaultColor": "white",
                "colors": [
                        {
                                "key": "white",
                                "slug": "white",
                                "name": "Trắng (White)",
                                "short": "Trắng",
                                "hex": "#F5F5F7",
                                "src": "images/colors/iphone-11/white.webp"
                        },
                        {
                                "key": "purple",
                                "slug": "purple",
                                "name": "Tím (Purple)",
                                "short": "Tím",
                                "hex": "#D1CDDA",
                                "src": "images/colors/iphone-11/purple.webp"
                        },
                        {
                                "key": "yellow",
                                "slug": "yellow",
                                "name": "Vàng (Yellow)",
                                "short": "Vàng",
                                "hex": "#F9E479",
                                "src": "images/colors/iphone-11/yellow.webp"
                        },
                        {
                                "key": "green",
                                "slug": "green",
                                "name": "Xanh Lá (Green)",
                                "short": "Xanh Lá",
                                "hex": "#ADE0CD",
                                "src": "images/colors/iphone-11/green.webp"
                        },
                        {
                                "key": "black",
                                "slug": "black",
                                "name": "Đen (Black)",
                                "short": "Đen",
                                "hex": "#2B2D2F",
                                "src": "images/colors/iphone-11/black.webp"
                        },
                        {
                                "key": "red",
                                "slug": "red",
                                "name": "Đỏ (Product Red)",
                                "short": "Đỏ",
                                "hex": "#BA0C2F",
                                "src": "images/colors/iphone-11/red.webp"
                        }
                ]
        },
        "iPhone 11 Pro": {
                "slug": "iphone-11-pro",
                "defaultColor": "spacegrey",
                "colors": [
                        {
                                "key": "spacegrey",
                                "slug": "spacegrey",
                                "name": "Xám Không Gian (Space Gray)",
                                "short": "Xám Space Gray",
                                "hex": "#535150",
                                "src": "images/colors/iphone-11-pro/spacegrey.webp"
                        },
                        {
                                "key": "silver",
                                "slug": "silver",
                                "name": "Bạc (Silver)",
                                "short": "Bạc",
                                "hex": "#EBEBE3",
                                "src": "images/colors/iphone-11-pro/silver.webp"
                        },
                        {
                                "key": "gold",
                                "slug": "gold",
                                "name": "Vàng Gold",
                                "short": "Vàng Gold",
                                "hex": "#F4E8CE",
                                "src": "images/colors/iphone-11-pro/gold.webp"
                        },
                        {
                                "key": "midnightgreen",
                                "slug": "midnightgreen",
                                "name": "Xanh Bóng Đêm (Midnight Green)",
                                "short": "Xanh Midnight Green",
                                "hex": "#4E5851",
                                "src": "images/colors/iphone-11-pro/midnightgreen.webp"
                        }
                ]
        },
        "iPhone 11 Pro Max": {
                "slug": "iphone-11-pro-max",
                "defaultColor": "midnightgreen",
                "colors": [
                        {
                                "key": "midnightgreen",
                                "slug": "midnightgreen",
                                "name": "Xanh Bóng Đêm (Midnight Green)",
                                "short": "Xanh Midnight Green",
                                "hex": "#4E5851",
                                "src": "images/colors/iphone-11-pro-max/midnightgreen.webp"
                        },
                        {
                                "key": "silver",
                                "slug": "silver",
                                "name": "Bạc (Silver)",
                                "short": "Bạc",
                                "hex": "#EBEBE3",
                                "src": "images/colors/iphone-11-pro-max/silver.webp"
                        },
                        {
                                "key": "gold",
                                "slug": "gold",
                                "name": "Vàng Gold",
                                "short": "Vàng Gold",
                                "hex": "#F4E8CE",
                                "src": "images/colors/iphone-11-pro-max/gold.webp"
                        },
                        {
                                "key": "spacegrey",
                                "slug": "spacegrey",
                                "name": "Xám Không Gian (Space Gray)",
                                "short": "Xám Space Gray",
                                "hex": "#535150",
                                "src": "images/colors/iphone-11-pro-max/spacegrey.webp"
                        }
                ]
        },
        "iPhone 12": {
                "slug": "iphone-12",
                "defaultColor": "purple",
                "colors": [
                        {
                                "key": "purple",
                                "slug": "purple",
                                "name": "Tím (Purple)",
                                "short": "Tím",
                                "hex": "#D1CDDA",
                                "src": "images/colors/iphone-12/purple.webp"
                        },
                        {
                                "key": "white",
                                "slug": "white",
                                "name": "Trắng (White)",
                                "short": "Trắng",
                                "hex": "#F5F5F7",
                                "src": "images/colors/iphone-12/white.webp"
                        },
                        {
                                "key": "blue",
                                "slug": "blue",
                                "name": "Xanh Dương (Blue)",
                                "short": "Xanh Dương",
                                "hex": "#276787",
                                "src": "images/colors/iphone-12/blue.webp"
                        },
                        {
                                "key": "green",
                                "slug": "green",
                                "name": "Xanh Lá (Green)",
                                "short": "Xanh Lá",
                                "hex": "#ADE0CD",
                                "src": "images/colors/iphone-12/green.webp"
                        },
                        {
                                "key": "black",
                                "slug": "black",
                                "name": "Đen (Black)",
                                "short": "Đen",
                                "hex": "#2B2D2F",
                                "src": "images/colors/iphone-12/black.webp"
                        },
                        {
                                "key": "red",
                                "slug": "red",
                                "name": "Đỏ (Product Red)",
                                "short": "Đỏ",
                                "hex": "#BA0C2F",
                                "src": "images/colors/iphone-12/red.webp"
                        }
                ]
        },
        "iPhone 12 Pro": {
                "slug": "iphone-12-pro",
                "defaultColor": "gold",
                "colors": [
                        {
                                "key": "gold",
                                "slug": "gold",
                                "name": "Vàng Gold",
                                "short": "Vàng Gold",
                                "hex": "#F4E8CE",
                                "src": "images/colors/iphone-12-pro/gold.webp"
                        },
                        {
                                "key": "silver",
                                "slug": "silver",
                                "name": "Bạc (Silver)",
                                "short": "Bạc",
                                "hex": "#EBEBE3",
                                "src": "images/colors/iphone-12-pro/silver.webp"
                        },
                        {
                                "key": "pacific_blue",
                                "slug": "pacific-blue",
                                "name": "Xanh Đại Dương (Pacific Blue)",
                                "short": "Xanh Pacific Blue",
                                "hex": "#2D4E5C",
                                "src": "images/colors/iphone-12-pro/pacific-blue.webp"
                        },
                        {
                                "key": "graphite",
                                "slug": "graphite",
                                "name": "Xám Than Chì (Graphite)",
                                "short": "Xám Graphite",
                                "hex": "#4C4A48",
                                "src": "images/colors/iphone-12-pro/graphite.webp"
                        }
                ]
        },
        "iPhone 12 Pro Max": {
                "slug": "iphone-12-pro-max",
                "defaultColor": "pacific-blue",
                "colors": [
                        {
                                "key": "pacific_blue",
                                "slug": "pacific-blue",
                                "name": "Xanh Đại Dương (Pacific Blue)",
                                "short": "Xanh Pacific Blue",
                                "hex": "#2D4E5C",
                                "src": "images/colors/iphone-12-pro-max/pacific-blue.webp"
                        },
                        {
                                "key": "silver",
                                "slug": "silver",
                                "name": "Bạc (Silver)",
                                "short": "Bạc",
                                "hex": "#EBEBE3",
                                "src": "images/colors/iphone-12-pro-max/silver.webp"
                        },
                        {
                                "key": "gold",
                                "slug": "gold",
                                "name": "Vàng Gold",
                                "short": "Vàng Gold",
                                "hex": "#F4E8CE",
                                "src": "images/colors/iphone-12-pro-max/gold.webp"
                        },
                        {
                                "key": "graphite",
                                "slug": "graphite",
                                "name": "Xám Than Chì (Graphite)",
                                "short": "Xám Graphite",
                                "hex": "#4C4A48",
                                "src": "images/colors/iphone-12-pro-max/graphite.webp"
                        }
                ]
        },
        "iPhone 13": {
                "slug": "iphone-13",
                "defaultColor": "pink",
                "colors": [
                        {
                                "key": "pink",
                                "slug": "pink",
                                "name": "Hồng (Pink)",
                                "short": "Hồng",
                                "hex": "#FADDD7",
                                "src": "images/colors/iphone-13/pink.webp"
                        },
                        {
                                "key": "starlight",
                                "slug": "starlight",
                                "name": "Trắng Ánh Sao (Starlight)",
                                "short": "Trắng Starlight",
                                "hex": "#F0ECE3",
                                "src": "images/colors/iphone-13/starlight.webp"
                        },
                        {
                                "key": "blue",
                                "slug": "blue",
                                "name": "Xanh Dương (Blue)",
                                "short": "Xanh Dương",
                                "hex": "#276787",
                                "src": "images/colors/iphone-13/blue.webp"
                        },
                        {
                                "key": "green",
                                "slug": "green",
                                "name": "Xanh Lá (Green)",
                                "short": "Xanh Lá",
                                "hex": "#ADE0CD",
                                "src": "images/colors/iphone-13/green.webp"
                        },
                        {
                                "key": "midnight",
                                "slug": "midnight",
                                "name": "Đen Đêm (Midnight)",
                                "short": "Đen Midnight",
                                "hex": "#1D2327",
                                "src": "images/colors/iphone-13/midnight.webp"
                        },
                        {
                                "key": "product_red",
                                "slug": "product-red",
                                "name": "Đỏ (Product Red)",
                                "short": "Đỏ",
                                "hex": "#BA0C2F",
                                "src": "images/colors/iphone-13/product-red.webp"
                        }
                ]
        },
        "iPhone 13 Pro": {
                "slug": "iphone-13-pro",
                "defaultColor": "sierra-blue",
                "colors": [
                        {
                                "key": "sierra_blue",
                                "slug": "sierra-blue",
                                "name": "Xanh Sierra Blue",
                                "short": "Xanh Sierra Blue",
                                "hex": "#9BB5CE",
                                "src": "images/colors/iphone-13-pro/sierra-blue.webp"
                        },
                        {
                                "key": "silver",
                                "slug": "silver",
                                "name": "Bạc (Silver)",
                                "short": "Bạc",
                                "hex": "#EBEBE3",
                                "src": "images/colors/iphone-13-pro/silver.webp"
                        },
                        {
                                "key": "gold",
                                "slug": "gold",
                                "name": "Vàng Gold",
                                "short": "Vàng Gold",
                                "hex": "#F4E8CE",
                                "src": "images/colors/iphone-13-pro/gold.webp"
                        },
                        {
                                "key": "alpine_green",
                                "slug": "alpine-green",
                                "name": "Xanh Rừng Thông (Alpine Green)",
                                "short": "Xanh Alpine Green",
                                "hex": "#576856",
                                "src": "images/colors/iphone-13-pro/alpine-green.webp"
                        },
                        {
                                "key": "graphite",
                                "slug": "graphite",
                                "name": "Xám Than Chì (Graphite)",
                                "short": "Xám Graphite",
                                "hex": "#4C4A48",
                                "src": "images/colors/iphone-13-pro/graphite.webp"
                        }
                ]
        },
        "iPhone 13 Pro Max": {
                "slug": "iphone-13-pro-max",
                "defaultColor": "sierra-blue",
                "colors": [
                        {
                                "key": "sierra_blue",
                                "slug": "sierra-blue",
                                "name": "Xanh Sierra Blue",
                                "short": "Xanh Sierra Blue",
                                "hex": "#9BB5CE",
                                "src": "images/colors/iphone-13-pro-max/sierra-blue.webp"
                        },
                        {
                                "key": "silver",
                                "slug": "silver",
                                "name": "Bạc (Silver)",
                                "short": "Bạc",
                                "hex": "#EBEBE3",
                                "src": "images/colors/iphone-13-pro-max/silver.webp"
                        },
                        {
                                "key": "gold",
                                "slug": "gold",
                                "name": "Vàng Gold",
                                "short": "Vàng Gold",
                                "hex": "#F4E8CE",
                                "src": "images/colors/iphone-13-pro-max/gold.webp"
                        },
                        {
                                "key": "alpine_green",
                                "slug": "alpine-green",
                                "name": "Xanh Rừng Thông (Alpine Green)",
                                "short": "Xanh Alpine Green",
                                "hex": "#576856",
                                "src": "images/colors/iphone-13-pro-max/alpine-green.webp"
                        },
                        {
                                "key": "graphite",
                                "slug": "graphite",
                                "name": "Xám Than Chì (Graphite)",
                                "short": "Xám Graphite",
                                "hex": "#4C4A48",
                                "src": "images/colors/iphone-13-pro-max/graphite.webp"
                        }
                ]
        },
        "iPhone 14": {
                "slug": "iphone-14",
                "defaultColor": "blue",
                "colors": [
                        {
                                "key": "blue",
                                "slug": "blue",
                                "name": "Xanh Dương (Blue)",
                                "short": "Xanh Dương",
                                "hex": "#276787",
                                "src": "images/colors/iphone-14/blue.webp"
                        },
                        {
                                "key": "starlight",
                                "slug": "starlight",
                                "name": "Trắng Ánh Sao (Starlight)",
                                "short": "Trắng Starlight",
                                "hex": "#F0ECE3",
                                "src": "images/colors/iphone-14/starlight.webp"
                        },
                        {
                                "key": "purple",
                                "slug": "purple",
                                "name": "Tím (Purple)",
                                "short": "Tím",
                                "hex": "#D1CDDA",
                                "src": "images/colors/iphone-14/purple.webp"
                        },
                        {
                                "key": "yellow",
                                "slug": "yellow",
                                "name": "Vàng (Yellow)",
                                "short": "Vàng",
                                "hex": "#F9E479",
                                "src": "images/colors/iphone-14/yellow.webp"
                        },
                        {
                                "key": "midnight",
                                "slug": "midnight",
                                "name": "Đen Đêm (Midnight)",
                                "short": "Đen Midnight",
                                "hex": "#1D2327",
                                "src": "images/colors/iphone-14/midnight.webp"
                        },
                        {
                                "key": "red",
                                "slug": "red",
                                "name": "Đỏ (Product Red)",
                                "short": "Đỏ",
                                "hex": "#BA0C2F",
                                "src": "images/colors/iphone-14/red.webp"
                        }
                ]
        },
        "iPhone 14 Plus": {
                "slug": "iphone-14-plus",
                "defaultColor": "blue",
                "colors": [
                        {
                                "key": "blue",
                                "slug": "blue",
                                "name": "Xanh Dương (Blue)",
                                "short": "Xanh Dương",
                                "hex": "#276787",
                                "src": "images/colors/iphone-14-plus/blue.webp"
                        },
                        {
                                "key": "starlight",
                                "slug": "starlight",
                                "name": "Trắng Ánh Sao (Starlight)",
                                "short": "Trắng Starlight",
                                "hex": "#F0ECE3",
                                "src": "images/colors/iphone-14-plus/starlight.webp"
                        },
                        {
                                "key": "purple",
                                "slug": "purple",
                                "name": "Tím (Purple)",
                                "short": "Tím",
                                "hex": "#D1CDDA",
                                "src": "images/colors/iphone-14-plus/purple.webp"
                        },
                        {
                                "key": "yellow",
                                "slug": "yellow",
                                "name": "Vàng (Yellow)",
                                "short": "Vàng",
                                "hex": "#F9E479",
                                "src": "images/colors/iphone-14-plus/yellow.webp"
                        },
                        {
                                "key": "midnight",
                                "slug": "midnight",
                                "name": "Đen Đêm (Midnight)",
                                "short": "Đen Midnight",
                                "hex": "#1D2327",
                                "src": "images/colors/iphone-14-plus/midnight.webp"
                        },
                        {
                                "key": "red",
                                "slug": "red",
                                "name": "Đỏ (Product Red)",
                                "short": "Đỏ",
                                "hex": "#BA0C2F",
                                "src": "images/colors/iphone-14-plus/red.webp"
                        }
                ]
        },
        "iPhone 14 Pro": {
                "slug": "iphone-14-pro",
                "defaultColor": "deep-purple",
                "colors": [
                        {
                                "key": "deep_purple",
                                "slug": "deep-purple",
                                "name": "Tím Deep Purple",
                                "short": "Tím Deep Purple",
                                "hex": "#594F63",
                                "src": "images/colors/iphone-14-pro/deep-purple.webp"
                        },
                        {
                                "key": "silver",
                                "slug": "silver",
                                "name": "Bạc (Silver)",
                                "short": "Bạc",
                                "hex": "#EBEBE3",
                                "src": "images/colors/iphone-14-pro/silver.webp"
                        },
                        {
                                "key": "gold",
                                "slug": "gold",
                                "name": "Vàng Gold",
                                "short": "Vàng Gold",
                                "hex": "#F4E8CE",
                                "src": "images/colors/iphone-14-pro/gold.webp"
                        },
                        {
                                "key": "space_black",
                                "slug": "space-black",
                                "name": "Đen Không Gian (Space Black)",
                                "short": "Đen Space Black",
                                "hex": "#333230",
                                "src": "images/colors/iphone-14-pro/space-black.webp"
                        }
                ]
        },
        "iPhone 14 Pro Max": {
                "slug": "iphone-14-pro-max",
                "defaultColor": "deep-purple",
                "colors": [
                        {
                                "key": "deep_purple",
                                "slug": "deep-purple",
                                "name": "Tím Deep Purple",
                                "short": "Tím Deep Purple",
                                "hex": "#594F63",
                                "src": "images/colors/iphone-14-pro-max/deep-purple.webp"
                        },
                        {
                                "key": "silver",
                                "slug": "silver",
                                "name": "Bạc (Silver)",
                                "short": "Bạc",
                                "hex": "#EBEBE3",
                                "src": "images/colors/iphone-14-pro-max/silver.webp"
                        },
                        {
                                "key": "gold",
                                "slug": "gold",
                                "name": "Vàng Gold",
                                "short": "Vàng Gold",
                                "hex": "#F4E8CE",
                                "src": "images/colors/iphone-14-pro-max/gold.webp"
                        },
                        {
                                "key": "space_black",
                                "slug": "space-black",
                                "name": "Đen Không Gian (Space Black)",
                                "short": "Đen Space Black",
                                "hex": "#333230",
                                "src": "images/colors/iphone-14-pro-max/space-black.webp"
                        }
                ]
        },
        "iPhone 15": {
                "slug": "iphone-15",
                "defaultColor": "pink",
                "colors": [
                        {
                                "key": "pink",
                                "slug": "pink",
                                "name": "Hồng (Pink)",
                                "short": "Hồng",
                                "hex": "#FADDD7",
                                "src": "images/colors/iphone-15/pink.webp"
                        },
                        {
                                "key": "yellow",
                                "slug": "yellow",
                                "name": "Vàng (Yellow)",
                                "short": "Vàng",
                                "hex": "#F9E479",
                                "src": "images/colors/iphone-15/yellow.webp"
                        },
                        {
                                "key": "blue",
                                "slug": "blue",
                                "name": "Xanh Dương (Blue)",
                                "short": "Xanh Dương",
                                "hex": "#276787",
                                "src": "images/colors/iphone-15/blue.webp"
                        },
                        {
                                "key": "green",
                                "slug": "green",
                                "name": "Xanh Lá (Green)",
                                "short": "Xanh Lá",
                                "hex": "#ADE0CD",
                                "src": "images/colors/iphone-15/green.webp"
                        },
                        {
                                "key": "black",
                                "slug": "black",
                                "name": "Đen (Black)",
                                "short": "Đen",
                                "hex": "#2B2D2F",
                                "src": "images/colors/iphone-15/black.webp"
                        }
                ]
        },
        "iPhone 15 Plus": {
                "slug": "iphone-15-plus",
                "defaultColor": "green",
                "colors": [
                        {
                                "key": "green",
                                "slug": "green",
                                "name": "Xanh Lá (Green)",
                                "short": "Xanh Lá",
                                "hex": "#ADE0CD",
                                "src": "images/colors/iphone-15-plus/green.webp"
                        },
                        {
                                "key": "pink",
                                "slug": "pink",
                                "name": "Hồng (Pink)",
                                "short": "Hồng",
                                "hex": "#FADDD7",
                                "src": "images/colors/iphone-15-plus/pink.webp"
                        },
                        {
                                "key": "yellow",
                                "slug": "yellow",
                                "name": "Vàng (Yellow)",
                                "short": "Vàng",
                                "hex": "#F9E479",
                                "src": "images/colors/iphone-15-plus/yellow.webp"
                        },
                        {
                                "key": "blue",
                                "slug": "blue",
                                "name": "Xanh Dương (Blue)",
                                "short": "Xanh Dương",
                                "hex": "#276787",
                                "src": "images/colors/iphone-15-plus/blue.webp"
                        },
                        {
                                "key": "black",
                                "slug": "black",
                                "name": "Đen (Black)",
                                "short": "Đen",
                                "hex": "#2B2D2F",
                                "src": "images/colors/iphone-15-plus/black.webp"
                        }
                ]
        },
        "iPhone 15 Pro": {
                "slug": "iphone-15-pro",
                "defaultColor": "natural-titanium",
                "colors": [
                        {
                                "key": "natural_titanium",
                                "slug": "natural-titanium",
                                "name": "Titan Tự Nhiên",
                                "short": "Titan tự nhiên",
                                "hex": "#BEB8AE",
                                "src": "images/colors/iphone-15-pro/natural-titanium.webp"
                        },
                        {
                                "key": "white_titanium",
                                "slug": "white-titanium",
                                "name": "Titan Trắng",
                                "short": "Titan Trắng",
                                "hex": "#F2F1ED",
                                "src": "images/colors/iphone-15-pro/white-titanium.webp"
                        },
                        {
                                "key": "blue_titanium",
                                "slug": "blue-titanium",
                                "name": "Titan Xanh",
                                "short": "Titan Xanh",
                                "hex": "#3D4552",
                                "src": "images/colors/iphone-15-pro/blue-titanium.webp"
                        },
                        {
                                "key": "black_titanium",
                                "slug": "black-titanium",
                                "name": "Titan Đen",
                                "short": "Titan Đen",
                                "hex": "#3C3B37",
                                "src": "images/colors/iphone-15-pro/black-titanium.webp"
                        }
                ]
        },
        "iPhone 15 Pro Max": {
                "slug": "iphone-15-pro-max",
                "defaultColor": "natural-titanium",
                "colors": [
                        {
                                "key": "natural_titanium",
                                "slug": "natural-titanium",
                                "name": "Titan Tự Nhiên",
                                "short": "Titan tự nhiên",
                                "hex": "#BEB8AE",
                                "src": "images/colors/iphone-15-pro-max/natural-titanium.webp"
                        },
                        {
                                "key": "white_titanium",
                                "slug": "white-titanium",
                                "name": "Titan Trắng",
                                "short": "Titan Trắng",
                                "hex": "#F2F1ED",
                                "src": "images/colors/iphone-15-pro-max/white-titanium.webp"
                        },
                        {
                                "key": "blue_titanium",
                                "slug": "blue-titanium",
                                "name": "Titan Xanh",
                                "short": "Titan Xanh",
                                "hex": "#3D4552",
                                "src": "images/colors/iphone-15-pro-max/blue-titanium.webp"
                        },
                        {
                                "key": "black_titanium",
                                "slug": "black-titanium",
                                "name": "Titan Đen",
                                "short": "Titan Đen",
                                "hex": "#3C3B37",
                                "src": "images/colors/iphone-15-pro-max/black-titanium.webp"
                        }
                ]
        },
        "iPhone 16": {
                "slug": "iphone-16",
                "defaultColor": "ultramarine",
                "colors": [
                        {
                                "key": "ultramarine",
                                "slug": "ultramarine",
                                "name": "Xanh Lưu Ly (Ultramarine)",
                                "short": "Xanh Lưu Ly",
                                "hex": "#6C7CE5",
                                "src": "images/colors/iphone-16/ultramarine.webp"
                        },
                        {
                                "key": "pink",
                                "slug": "pink",
                                "name": "Hồng (Pink)",
                                "short": "Hồng",
                                "hex": "#FADDD7",
                                "src": "images/colors/iphone-16/pink.webp"
                        },
                        {
                                "key": "white",
                                "slug": "white",
                                "name": "Trắng (White)",
                                "short": "Trắng",
                                "hex": "#F5F5F7",
                                "src": "images/colors/iphone-16/white.webp"
                        },
                        {
                                "key": "teal",
                                "slug": "teal",
                                "name": "Xanh Mòng Két (Teal)",
                                "short": "Xanh Mòng Két",
                                "hex": "#B0D4D2",
                                "src": "images/colors/iphone-16/teal.webp"
                        },
                        {
                                "key": "black",
                                "slug": "black",
                                "name": "Đen (Black)",
                                "short": "Đen",
                                "hex": "#2B2D2F",
                                "src": "images/colors/iphone-16/black.webp"
                        }
                ]
        },
        "iPhone 16 Plus": {
                "slug": "iphone-16-plus",
                "defaultColor": "ultramarine",
                "colors": [
                        {
                                "key": "ultramarine",
                                "slug": "ultramarine",
                                "name": "Xanh Lưu Ly (Ultramarine)",
                                "short": "Xanh Lưu Ly",
                                "hex": "#6C7CE5",
                                "src": "images/colors/iphone-16-plus/ultramarine.webp"
                        },
                        {
                                "key": "pink",
                                "slug": "pink",
                                "name": "Hồng (Pink)",
                                "short": "Hồng",
                                "hex": "#FADDD7",
                                "src": "images/colors/iphone-16-plus/pink.webp"
                        },
                        {
                                "key": "white",
                                "slug": "white",
                                "name": "Trắng (White)",
                                "short": "Trắng",
                                "hex": "#F5F5F7",
                                "src": "images/colors/iphone-16-plus/white.webp"
                        },
                        {
                                "key": "teal",
                                "slug": "teal",
                                "name": "Xanh Mòng Két (Teal)",
                                "short": "Xanh Mòng Két",
                                "hex": "#B0D4D2",
                                "src": "images/colors/iphone-16-plus/teal.webp"
                        },
                        {
                                "key": "black",
                                "slug": "black",
                                "name": "Đen (Black)",
                                "short": "Đen",
                                "hex": "#2B2D2F",
                                "src": "images/colors/iphone-16-plus/black.webp"
                        }
                ]
        },
        "iPhone 16 Pro": {
                "slug": "iphone-16-pro",
                "defaultColor": "natural-titanium",
                "colors": [
                        {
                                "key": "natural_titanium",
                                "slug": "natural-titanium",
                                "name": "Titan Tự Nhiên",
                                "short": "Titan tự nhiên",
                                "hex": "#BEB8AE",
                                "src": "images/colors/iphone-16-pro/natural-titanium.webp"
                        },
                        {
                                "key": "desert_titanium",
                                "slug": "desert-titanium",
                                "name": "Titan Sa Mạc",
                                "short": "Titan sa mạc",
                                "hex": "#C5B4A0",
                                "src": "images/colors/iphone-16-pro/desert-titanium.webp"
                        },
                        {
                                "key": "white_titanium",
                                "slug": "white-titanium",
                                "name": "Titan Trắng",
                                "short": "Titan Trắng",
                                "hex": "#F2F1ED",
                                "src": "images/colors/iphone-16-pro/white-titanium.webp"
                        },
                        {
                                "key": "black_titanium",
                                "slug": "black-titanium",
                                "name": "Titan Đen",
                                "short": "Titan Đen",
                                "hex": "#3C3B37",
                                "src": "images/colors/iphone-16-pro/black-titanium.webp"
                        }
                ]
        },
        "iPhone 16 Pro Max": {
                "slug": "iphone-16-pro-max",
                "defaultColor": "desert-titanium",
                "colors": [
                        {
                                "key": "desert_titanium",
                                "slug": "desert-titanium",
                                "name": "Titan Sa Mạc",
                                "short": "Titan sa mạc",
                                "hex": "#C5B4A0",
                                "src": "images/colors/iphone-16-pro-max/desert-titanium.webp"
                        },
                        {
                                "key": "white_titanium",
                                "slug": "white-titanium",
                                "name": "Titan Trắng",
                                "short": "Titan Trắng",
                                "hex": "#F2F1ED",
                                "src": "images/colors/iphone-16-pro-max/white-titanium.webp"
                        },
                        {
                                "key": "natural_titanium",
                                "slug": "natural-titanium",
                                "name": "Titan Tự Nhiên",
                                "short": "Titan tự nhiên",
                                "hex": "#BEB8AE",
                                "src": "images/colors/iphone-16-pro-max/natural-titanium.webp"
                        },
                        {
                                "key": "black_titanium",
                                "slug": "black-titanium",
                                "name": "Titan Đen",
                                "short": "Titan Đen",
                                "hex": "#3C3B37",
                                "src": "images/colors/iphone-16-pro-max/black-titanium.webp"
                        }
                ]
        },
        "iPhone 16e": {
                "slug": "iphone-16e",
                "defaultColor": "white",
                "colors": [
                        {
                                "key": "white",
                                "slug": "white",
                                "name": "Trắng (White)",
                                "short": "Trắng",
                                "hex": "#F5F5F7",
                                "src": "images/colors/iphone-16e/white.webp"
                        },
                        {
                                "key": "black",
                                "slug": "black",
                                "name": "Đen (Black)",
                                "short": "Đen",
                                "hex": "#2B2D2F",
                                "src": "images/colors/iphone-16e/black.webp"
                        }
                ]
        },
        "iPhone 17": {
                "slug": "iphone-17",
                "defaultColor": "mist-blue",
                "colors": [
                        {
                                "key": "mist_blue",
                                "slug": "mist-blue",
                                "name": "Xanh Băng (Mist Blue)",
                                "short": "Xanh Băng",
                                "hex": "#BDD2E4",
                                "src": "images/colors/iphone-17/mist-blue.webp"
                        },
                        {
                                "key": "white",
                                "slug": "white",
                                "name": "Trắng (White)",
                                "short": "Trắng",
                                "hex": "#F5F5F7",
                                "src": "images/colors/iphone-17/white.webp"
                        },
                        {
                                "key": "lavender",
                                "slug": "lavender",
                                "name": "Tím Oải Hương (Lavender)",
                                "short": "Tím Lavender",
                                "hex": "#D8CFE6",
                                "src": "images/colors/iphone-17/lavender.webp"
                        },
                        {
                                "key": "sage",
                                "slug": "sage",
                                "name": "Xanh Xô Thơm (Sage)",
                                "short": "Xanh Sage",
                                "hex": "#B6C5B2",
                                "src": "images/colors/iphone-17/sage.webp"
                        },
                        {
                                "key": "black",
                                "slug": "black",
                                "name": "Đen (Black)",
                                "short": "Đen",
                                "hex": "#2B2D2F",
                                "src": "images/colors/iphone-17/black.webp"
                        }
                ]
        },
        "iPhone 17 Pro": {
                "slug": "iphone-17-pro",
                "defaultColor": "cosmic-orange",
                "colors": [
                        {
                                "key": "cosmic_orange",
                                "slug": "cosmic-orange",
                                "name": "Cam Vũ Trụ (Cosmic Orange)",
                                "short": "Cam Vũ Trụ",
                                "hex": "#E37338",
                                "src": "images/colors/iphone-17-pro/cosmic-orange.webp"
                        },
                        {
                                "key": "silver",
                                "slug": "silver",
                                "name": "Bạc (Silver)",
                                "short": "Bạc",
                                "hex": "#EBEBE3",
                                "src": "images/colors/iphone-17-pro/silver.webp"
                        },
                        {
                                "key": "deep_blue",
                                "slug": "deep-blue",
                                "name": "Xanh Đậm (Deep Blue)",
                                "short": "Xanh Deep Blue",
                                "hex": "#293A52",
                                "src": "images/colors/iphone-17-pro/deep-blue.webp"
                        }
                ]
        },
        "iPhone 17 Pro Max": {
                "slug": "iphone-17-pro-max",
                "defaultColor": "cosmic-orange",
                "colors": [
                        {
                                "key": "cosmic_orange",
                                "slug": "cosmic-orange",
                                "name": "Cam Vũ Trụ (Cosmic Orange)",
                                "short": "Cam Vũ Trụ",
                                "hex": "#E37338",
                                "src": "images/colors/iphone-17-pro-max/cosmic-orange.webp"
                        },
                        {
                                "key": "silver",
                                "slug": "silver",
                                "name": "Bạc (Silver)",
                                "short": "Bạc",
                                "hex": "#EBEBE3",
                                "src": "images/colors/iphone-17-pro-max/silver.webp"
                        },
                        {
                                "key": "deep_blue",
                                "slug": "deep-blue",
                                "name": "Xanh Đậm (Deep Blue)",
                                "short": "Xanh Deep Blue",
                                "hex": "#293A52",
                                "src": "images/colors/iphone-17-pro-max/deep-blue.webp"
                        }
                ]
        },
        "iPhone 17e": {
                "slug": "iphone-17e",
                "defaultColor": "white",
                "colors": [
                        {
                                "key": "white",
                                "slug": "white",
                                "name": "Trắng (White)",
                                "short": "Trắng",
                                "hex": "#F5F5F7",
                                "src": "images/colors/iphone-17e/white.webp"
                        },
                        {
                                "key": "pink",
                                "slug": "pink",
                                "name": "Hồng (Pink)",
                                "short": "Hồng",
                                "hex": "#FADDD7",
                                "src": "images/colors/iphone-17e/pink.webp"
                        },
                        {
                                "key": "black",
                                "slug": "black",
                                "name": "Đen (Black)",
                                "short": "Đen",
                                "hex": "#2B2D2F",
                                "src": "images/colors/iphone-17e/black.webp"
                        }
                ]
        },
        "iPhone XR": {
                "slug": "iphone-xr",
                "defaultColor": "red",
                "colors": [
                        {
                                "key": "red",
                                "slug": "red",
                                "name": "Đỏ (Product Red)",
                                "short": "Đỏ",
                                "hex": "#BA0C2F",
                                "src": "images/colors/iphone-xr/red.webp"
                        },
                        {
                                "key": "coral",
                                "slug": "coral",
                                "name": "Cam San Hô (Coral)",
                                "short": "Cam Coral",
                                "hex": "#FF6E5A",
                                "src": "images/colors/iphone-xr/coral.webp"
                        },
                        {
                                "key": "white",
                                "slug": "white",
                                "name": "Trắng (White)",
                                "short": "Trắng",
                                "hex": "#F5F5F7",
                                "src": "images/colors/iphone-xr/white.webp"
                        },
                        {
                                "key": "yellow",
                                "slug": "yellow",
                                "name": "Vàng (Yellow)",
                                "short": "Vàng",
                                "hex": "#F9E479",
                                "src": "images/colors/iphone-xr/yellow.webp"
                        },
                        {
                                "key": "blue",
                                "slug": "blue",
                                "name": "Xanh Dương (Blue)",
                                "short": "Xanh Dương",
                                "hex": "#276787",
                                "src": "images/colors/iphone-xr/blue.webp"
                        },
                        {
                                "key": "black",
                                "slug": "black",
                                "name": "Đen (Black)",
                                "short": "Đen",
                                "hex": "#2B2D2F",
                                "src": "images/colors/iphone-xr/black.webp"
                        }
                ]
        },
        "iPhone Xs": {
                "slug": "iphone-xs",
                "defaultColor": "gold",
                "colors": [
                        {
                                "key": "gold",
                                "slug": "gold",
                                "name": "Vàng Gold",
                                "short": "Vàng Gold",
                                "hex": "#F4E8CE",
                                "src": "images/colors/iphone-xs/gold.webp"
                        },
                        {
                                "key": "silver",
                                "slug": "silver",
                                "name": "Bạc (Silver)",
                                "short": "Bạc",
                                "hex": "#EBEBE3",
                                "src": "images/colors/iphone-xs/silver.webp"
                        },
                        {
                                "key": "spacegray",
                                "slug": "spacegray",
                                "name": "Xám Không Gian (Space Gray)",
                                "short": "Xám Space Gray",
                                "hex": "#535150",
                                "src": "images/colors/iphone-xs/spacegray.webp"
                        }
                ]
        }
}
      },
      // Biên độ chênh lệch giữa giá thu dự kiến tối thiểu và tối đa
      SPREAD: 200000,
      // Giá sàn tối thiểu; nếu giá sau trừ thấp hơn mức này thì chuyển sang Cần nhân viên kiểm tra trực tiếp
      MIN_TRADE_VALUE: 500000,
      // Trợ giá thu cũ lên đời cố định
      TRADE_IN_SUBSIDY: 300000,
      // Chênh lệch giá thu theo mã vùng máy cũ
      REGION_DELTAS: {
        vna: 0,
        lla_esim14Plus: -500000,
        lla_default: -200000,
        other: -200000
      },
      // Tỷ lệ khấu trừ theo % giá gốc (Phương án A) và trần tổng khoản trừ tối đa 60%
      DEDUCTION_RATES: {
        MAX_TOTAL_DEDUCTION_PCT: 0.60,
        BATTERY: {
          bat_85_plus: 0,
          bat_80_84: 0.03,
          bat_under80: 0.06
        },
        APPEARANCE: {
          app_99: 0,
          app_light: 0.04,
          app_heavy: 0.10
        },
        PARTS: {
          part_zin: 0,
          part_rep: 0.05,
          part_unknown: 0.12,
          part_severe: 0.20,
          part_inspect_null: null
        },
        SELF_CHECKS: {
          chk_faceid: 0.15,
          chk_truetone: 0.02,
          chk_speaker: 0.03,
          chk_mic: 0.03,
          chk_camera: 0.08,
          chk_charge: 0.03,
          chk_buttons: 0.02,
          chk_network: 0.05,
          chk_touch: 0.11,
          chk_body: 0.03
        }
      },
      // Hỏi Techcombank/hợp đồng đối tác để biết kiểu nào (UNKNOWN, PER_MONTH hoặc ONE_TIME)
      TECHCOMBANK_INSTALLMENT: {
        IS_PARTNER: false,
        TENORS: [3, 6, 9, 12],
        MIN_AMOUNT: 3000000,
        FEE_MODE: "UNKNOWN",
        FEE_PCT_BY_TENOR_SPEC: { 3: null, 6: null, 9: null, 12: null },
        HOTLINE: "1800.588.822"
      },
      // URL API nhận phiếu; server phải tự tính lại giá, không tin finalMin/finalMax từ trình duyệt
      LEAD_ENDPOINT: CT_PUBLIC.leadEndpoint,
      // Tên miền chính thức và ảnh chia sẻ OpenGraph 1200x630 khi triển khai
      SITE_URL: CT_PUBLIC.siteUrl,
      // Thông tin doanh nghiệp (điền để hiện ở footer; để trống thì tự ẩn)
      BUSINESS: {legalName:CT_PUBLIC.business.tenPhapLy,address:CT_PUBLIC.business.diaChi,taxCode:CT_PUBLIC.business.maSoThue,email:CT_PUBLIC.business.email,mapUrl:CT_PUBLIC.business.mapUrl},
      // Mã theo dõi (để trống thì không tải): GA4 dạng G-XXXXXXXXXX, Meta Pixel là dãy số
      GA_ID: "",
      META_PIXEL_ID: "",
      OG_IMAGE_URL: "/images/og/og-image.webp",
      // Liên kết Zalo chính thức của cửa hàng
      ZALO_LINK: CT_PUBLIC.zaloUrl,
      // Khóa lưu trữ localStorage cho mã phiếu và bản nháp 24h
      TICKET_STORAGE_KEY: "ct_apple_ticket_v3",
      DRAFT_STORAGE_KEY: "ct_apple_wizard_draft_v3"
    };

    const STORAGE_LIST = ["64GB", "128GB", "256GB", "512GB", "1TB"];

    function slugifyModelName(name) {
      return String(name || "")
        .toLowerCase()
        .replace(/\(.*?\)/g, "")
        .replace(/[^a-z0-9]+/g, "-")
        .replace(/^-+|-+$/g, "");
    }

    function getProductImage(id) {
      const map = (CONFIG.IMAGE_MAP && CONFIG.IMAGE_MAP.products) || {};
      const src=map[id]&&map[id].src?map[id].src:`images/products/${id}.webp`;return failedImageUrls.has(new URL(src,document.baseURI).href)?"":src;
    }

    function getProductAlt(id, fallbackName) {
      const map = (CONFIG.IMAGE_MAP && CONFIG.IMAGE_MAP.products) || {};
      if (map[id] && map[id].alt) return map[id].alt;
      return `${fallbackName || id} chính hãng tại Chung Tín Apple - CT`;
    }

    function getModelImage(name) {
      const map = (CONFIG.IMAGE_MAP && CONFIG.IMAGE_MAP.models) || {};
      if (Object.prototype.hasOwnProperty.call(map, name)) {
        const src=(map[name] && map[name].src)?map[name].src:"";return src&&!failedImageUrls.has(new URL(src,document.baseURI).href)?src:"";
      }
      const colors = getModelColors(name);
      if (colors.length > 0 && colors[0].src && !failedImageUrls.has(new URL(colors[0].src,document.baseURI).href)) return colors[0].src;
      return "";
    }

    function getModelAlt(name, storage) {
      const map = (CONFIG.IMAGE_MAP && CONFIG.IMAGE_MAP.models) || {};
      const baseAlt = (map[name] && map[name].alt) ? map[name].alt : `${name} chính hãng`;
      return storage ? `${baseAlt} dung lượng ${storage}` : baseAlt;
    }

    function stripViAccents(str) {
      return String(str || "")
        .replace(/đ/g, "d").replace(/Đ/g, "D")
        .normalize("NFD").replace(/[\u0300-\u036f]/g, "")
        .toLowerCase();
    }

    function extractBaseModelFromProductName(prodName) {
      const s = String(prodName || "").trim()
        .replace(/\s+(64GB|128GB|256GB|512GB|1TB)\b.*$/i, "")
        .replace(/\s*\(.*?\)\s*$/g, "")
        .trim();
      const cmap = (CONFIG.IMAGE_MAP && CONFIG.IMAGE_MAP.colors) || {};
      if (cmap[s]) return s;
      const slugTarget = slugifyModelName(s);
      for (const [mTitle, entry] of Object.entries(cmap)) {
        if (entry && entry.slug === slugTarget) return mTitle;
      }
      return s;
    }

    function getModelColors(modelName) {
      const cmap = (CONFIG.IMAGE_MAP && CONFIG.IMAGE_MAP.colors) || {};
      if (cmap[modelName] && Array.isArray(cmap[modelName].colors)) {
        return cmap[modelName].colors;
      }
      const slugTarget = slugifyModelName(modelName);
      for (const entry of Object.values(cmap)) {
        if (entry && entry.slug === slugTarget && Array.isArray(entry.colors)) {
          return entry.colors;
        }
      }
      return [];
    }

    function matchColorOptionByText(colorsList, colorText) {
      if (!Array.isArray(colorsList) || colorsList.length === 0) return null;
      if (!colorText) return colorsList[0];
      const norm = stripViAccents(colorText).replace(/[^a-z0-9\s]+/g, " ").trim();
      for (const c of colorsList) {
        const cSlug = String(c.slug || "").replace(/-/g, " ");
        const cShort = stripViAccents(c.short || "").replace(/[^a-z0-9\s]+/g, " ").trim();
        const cName = stripViAccents(c.name || "").replace(/[^a-z0-9\s]+/g, " ").trim();
        if (cSlug === norm || c.slug === colorText || c.key === colorText) return c;
        if (cShort && (norm.includes(cShort) || cShort.includes(norm))) return c;
        if (cName && (norm.includes(cName) || cName.includes(norm))) return c;
      }
      return colorsList[0];
    }

    function getModelColorImage(modelName, colorSlugOrText) {
      const colors = getModelColors(modelName);
      if (colors.length > 0) {
        const matched = matchColorOptionByText(colors, colorSlugOrText);
        if (matched && matched.src && !failedImageUrls.has(new URL(matched.src,document.baseURI).href)) return matched.src;
      }
      return getModelImage(modelName);
    }

    const failedImageUrls = new Set();
    window.ctFailedImages=failedImageUrls;
    window.handleCtImageError = function(imgEl) {
      if (!imgEl) return;
      failedImageUrls.add(imgEl.currentSrc||imgEl.src);
      imgEl.onerror = null;
      imgEl.style.display = "none";
      const fallback = imgEl.nextElementSibling;
      if (fallback && fallback.classList.contains("ct-svg-fallback")) {
        fallback.style.display = "flex";
      }
    };

    function calcPctDeductionAmount(basePrice, pct) {
      if (pct === null || pct === undefined) return null;
      if (!pct) return 0;
      if (typeof basePrice !== "number" || basePrice <= 0) return 0;
      return -Math.round(basePrice * pct);
    }

    const SELF_CHECK_RULES = [
      { id: "chk_faceid",   label: "Face ID",              get pct() { return CONFIG.DEDUCTION_RATES.SELF_CHECKS.chk_faceid; } },
      { id: "chk_truetone", label: "True Tone",            get pct() { return CONFIG.DEDUCTION_RATES.SELF_CHECKS.chk_truetone; } },
      { id: "chk_speaker",  label: "Loa trong / ngoài",    get pct() { return CONFIG.DEDUCTION_RATES.SELF_CHECKS.chk_speaker; } },
      { id: "chk_mic",      label: "Mic thu âm / gọi",     get pct() { return CONFIG.DEDUCTION_RATES.SELF_CHECKS.chk_mic; } },
      { id: "chk_camera",   label: "Camera trước/sau",     get pct() { return CONFIG.DEDUCTION_RATES.SELF_CHECKS.chk_camera; } },
      { id: "chk_charge",   label: "Cổng sạc / Không dây", get pct() { return CONFIG.DEDUCTION_RATES.SELF_CHECKS.chk_charge; } },
      { id: "chk_buttons",  label: "Nút nguồn / Âm lượng", get pct() { return CONFIG.DEDUCTION_RATES.SELF_CHECKS.chk_buttons; } },
      { id: "chk_network",  label: "Wi-Fi / SIM / Sóng",   get pct() { return CONFIG.DEDUCTION_RATES.SELF_CHECKS.chk_network; } },
      { id: "chk_touch",    label: "Cảm ứng / Màn hình",   get pct() { return CONFIG.DEDUCTION_RATES.SELF_CHECKS.chk_touch; } },
      { id: "chk_body",     label: "Vỏ / Khung sườn",      get pct() { return CONFIG.DEDUCTION_RATES.SELF_CHECKS.chk_body; } }
    ];

    const OVERLAP_RULES = [
      {
        group: "parts",
        optionId: "part_severe",
        checkIds: ["chk_faceid", "chk_camera"],
        noteText: "Đã tính ở mục Linh kiện"
      },
      {
        group: "appearance",
        optionId: "app_heavy",
        checkIds: ["chk_body", "chk_touch"],
        noteText: "Đã tính ở mục Ngoại hình"
      }
    ];

    const GUIDE_CONTENT = {
      pin:    { text: "Vào Cài đặt → Pin → Tình trạng pin & Sạc. Xem Dung lượng tối đa (%) và cảnh báo Bảo trì." },
      part:   { text: "Vào Cài đặt → Cài đặt chung → Giới thiệu → Lịch sử linh kiện & dịch vụ để xem có báo Linh kiện không xác định hay không." },
      icloud: { text: "Vào Cài đặt → Tên Apple ID trên cùng để kiểm tra đã đăng xuất chưa. Shop sẽ hỗ trợ Reset dòng 2 kiểm tra sạch 100%." }
    };

    /*
     * HƯỚNG DẪN 5 DÒNG ĐỂ THÊM MỘT MÁY MỚI VÀO CỬA HÀNG:
     * 1. Mở products.json, thêm 1 object vào mảng "products": { "id": "up_16_128", "name": "iPhone 16 128GB (99%)", "color": "Xanh Lưu Ly", "battery": "Pin 98%+", "cond": "Lướt đẹp 99%", "oldPrice": null, "tag": "Mới về", "group": "used" }.
     * 2. Chọn "group": "new" (chỉ hiện ở khu MÁY MỚI) hoặc "used" (chỉ hiện ở khu MÁY CŨ HOT) — mỗi máy chỉ xuất hiện ở MỘT khu.
     * 3. Mở gia.json -> mục "catalog", thêm giá theo cùng id: "up_16_128": { "price": 17900000, "available": true }.
     * 4. Chép ảnh sản phẩm vào images/products/up_16_128.webp (nếu chưa có file ảnh, web tự động hiển thị hình minh họa SVG).
     * 5. (Dự phòng offline) Đồng bộ object đó vào thẻ <script id="products-data"> hoặc FALLBACK_PRODUCTS_META bên dưới.
     */
    const FALLBACK_PRODUCTS_META = [
      { id: "up_13pm_256",     name: "iPhone 13 Pro Max 256GB (99%)",  color: "Xanh Sierra Blue", battery: "Pin 88%+",   cond: "Zin keng 99% • Pin 88%+", oldPrice: null,     tag: "Sẵn hàng", group: "used" },
      { id: "up_14pro_128",    name: "iPhone 14 Pro 128GB (99%)",      color: "Tím Deep Purple",  battery: "Pin 90%+",   cond: "Zin 99% • Pin 90%+",      oldPrice: 13500000, tag: "Bán chạy", group: "used" },
      { id: "up_14pm_256",     name: "iPhone 14 Pro Max 256GB (99%)",  color: "Tím Deep Purple",  battery: "Pin 89%+",   cond: "Zin 99% • Pin 89%+",      oldPrice: null,     tag: "Sẵn hàng", group: "used" },
      { id: "up_15pm_256",     name: "iPhone 15 Pro Max 256GB (99%)",  color: "Titan tự nhiên",   battery: "Pin 94%+",   cond: "Lướt đẹp 99% • Pin 94%+", oldPrice: 22500000, tag: "Đề xuất",  group: "used" },
      { id: "up_16pro_128",    name: "iPhone 16 Pro 128GB (Lướt 99%)", color: "Titan sa mạc",     battery: "Pin 99%",    cond: "Còn BH Apple • Pin 99%",  oldPrice: null,     tag: "Mới về",   group: "used" },
      { id: "up_16pm_256",     name: "iPhone 16 Pro Max 256GB (99%)",  color: "Titan sa mạc",     battery: "Pin 98%+",   cond: "Lướt keng • Pin 98%+",    oldPrice: 27200000, tag: "Hot",      group: "used" },
      { id: "up_16pm_256_new", name: "iPhone 16 Pro Max 256GB (New)",  color: "Titan sa mạc",     battery: "100% (Mới)", cond: "Mới nguyên seal",         oldPrice: null,     tag: "Giá tốt",  group: "new"  },
      { id: "up_17_256",       name: "iPhone 17 256GB (New)",          color: "Xanh Băng",        battery: "100% (Mới)", cond: "Mới nguyên seal",         oldPrice: null,     tag: "Mới về",   group: "new"  },
      { id: "up_17pro_256",    name: "iPhone 17 Pro 256GB (New)",      color: "Cam Vũ Trụ",       battery: "100% (Mới)", cond: "Mới nguyên seal",         oldPrice: null,     tag: "Bán chạy", group: "new"  },
      { id: "up_17pm_256",     name: "iPhone 17 Pro Max 256GB (New)",  color: "Cam Vũ Trụ",       battery: "100% (Mới)", cond: "Mới nguyên seal",         oldPrice: null,     tag: "Flagship", group: "new"  }
    ];
    const SHOP_UPGRADE_CATALOG_META = [...FALLBACK_PRODUCTS_META];

    let PRICE_DATA_UPDATED_AT = null;
    let LAST_GIA_PARSED = null;
    const TRADE_IN_DATA = {};
    const SHOP_UPGRADE_CATALOG = [];

    function normalizeProductMetaItem(raw) {
      if (!raw || typeof raw !== "object" || !raw.id || !raw.name) return null;
      const id = String(raw.id).trim();
      const name = String(raw.name).trim();
      const color = String(raw.color || raw.mau || "").trim();
      const battery = String(raw.battery || raw.pin || "").trim();
      const rawCond = String(raw.cond || raw.tinhTrang || "").trim();
      const cond = rawCond || [color, battery].filter(Boolean).join(" • ") || "Zin 99%";
      const tag = String(raw.tag || "").trim();
      const oldPrice = (typeof raw.oldPrice === "number" && raw.oldPrice > 0) ? raw.oldPrice : null;
      const rawGroup = String(raw.group || raw.nhom || "").trim().toLowerCase();
      let group = (rawGroup === "new" || rawGroup === "used") ? rawGroup : "";
      if (!group) {
        group = /nguyên seal|\(new\)|new\/seal|mới 100%/i.test(`${name} ${cond} ${tag}`) ? "new" : "used";
      }
      return { id, name, color, battery, cond, oldPrice, tag, group };
    }

    function loadProductsData(externalProducts = null) {
      let list = null;
      if (Array.isArray(externalProducts)) {
        list = externalProducts;
      } else if (externalProducts && typeof externalProducts === "object" && Array.isArray(externalProducts.products)) {
        list = externalProducts.products;
      }
      if (!list || list.length === 0) {
        try {
          const el = document.getElementById("products-data");
          if (el && el.textContent) {
            const parsed = JSON.parse(el.textContent);
            if (Array.isArray(parsed)) list = parsed;
            else if (parsed && Array.isArray(parsed.products)) list = parsed.products;
          }
        } catch (e) {}
      }
      if (!list || list.length === 0) {
        list = FALLBACK_PRODUCTS_META;
      }
      const seenIds = new Set();
      const normalized = [];
      list.forEach((item) => {
        const norm = normalizeProductMetaItem(item);
        if (norm && !seenIds.has(norm.id)) {
          seenIds.add(norm.id);
          normalized.push(norm);
        }
      });
      if (normalized.length > 0) {
        SHOP_UPGRADE_CATALOG_META.length = 0;
        normalized.forEach((it) => SHOP_UPGRADE_CATALOG_META.push(it));
      }
      if (LAST_GIA_PARSED) {
        rebuildShopUpgradeCatalog(LAST_GIA_PARSED);
      }
    }

    function rebuildShopUpgradeCatalog(parsedGia) {
      const catMap = (parsedGia && parsedGia.catalog && typeof parsedGia.catalog === "object") ? parsedGia.catalog : {};
      SHOP_UPGRADE_CATALOG.length = 0;
      const seenIds = new Set();
      SHOP_UPGRADE_CATALOG_META.forEach((meta) => {
        if (!meta || !meta.id || seenIds.has(meta.id)) return;
        if (!Object.prototype.hasOwnProperty.call(catMap, meta.id)) return;
        seenIds.add(meta.id);
        const cEntry = catMap[meta.id] || {};
        const hasValidPrice = typeof cEntry.price === "number" && cEntry.price > 0;
        const isAvail = cEntry.available !== undefined ? Boolean(cEntry.available && hasValidPrice) : hasValidPrice;
        const rawOldPrice = (typeof cEntry.oldPrice === "number" && cEntry.oldPrice > 0)
          ? cEntry.oldPrice
          : ((typeof meta.oldPrice === "number" && meta.oldPrice > 0) ? meta.oldPrice : null);
        SHOP_UPGRADE_CATALOG.push({
          ...meta,
          price: isAvail ? cEntry.price : null,
          oldPrice: null,
          available: isAvail
        });
      });
    }

    function loadGiaHomNayData(externalParsed = null) {
      let parsed = externalParsed;
      if (!parsed || typeof parsed !== "object") {
        parsed = { updatedAt: null, tradeIn: {}, catalog: {} };
        try {
          const el = document.getElementById("gia-hom-nay");
          if (el && el.textContent) {
            parsed = JSON.parse(el.textContent);
          }
        } catch (e) {}
      }
      LAST_GIA_PARSED = parsed;
      PRICE_DATA_UPDATED_AT = parsed && parsed.updatedAt !== undefined ? parsed.updatedAt : null;

      Object.keys(TRADE_IN_DATA).forEach((k) => { delete TRADE_IN_DATA[k]; });
      if (parsed && parsed.tradeIn && typeof parsed.tradeIn === "object") {
        Object.entries(parsed.tradeIn).forEach(([k, v]) => {
          TRADE_IN_DATA[k] = v;
        });
      }

      rebuildShopUpgradeCatalog(parsed);
    }

    function loadQuyTacData(externalRules = null) {
      let parsed = externalRules;
      if (!parsed || typeof parsed !== "object") {
        try {
          const el = document.getElementById("quy-tac-data");
          if (el && el.textContent) {
            parsed = JSON.parse(el.textContent);
          }
        } catch (e) {}
      }
      if (!parsed || typeof parsed !== "object") return;

      const scalarKeys = [
        "PRICE_WARN_HOURS", "PRICE_MAX_AGE_HOURS", "SPREAD", "MIN_TRADE_VALUE",
        "TRADE_IN_SUBSIDY", "LOCAL_AREA_LABEL", "LOCAL_DELIVERY_LABEL", "LOCAL_FEE",
        "LOCAL_NOTE", "REMOTE_RECEIVE_NOTE", "SHIP_FEE_DEFAULT", "STOCK_REGION",
        "__NO_MARKETING_OVERRIDE"
      ];
      scalarKeys.forEach((k) => {
        if (parsed[k] !== undefined) CONFIG[k] = parsed[k];
      });
      if (parsed.REGION_DELTAS && typeof parsed.REGION_DELTAS === "object") {
        CONFIG.REGION_DELTAS = Object.assign({}, CONFIG.REGION_DELTAS || {}, parsed.REGION_DELTAS);
      }
      if (parsed.DEDUCTION_RATES && typeof parsed.DEDUCTION_RATES === "object") {
        CONFIG.DEDUCTION_RATES = CONFIG.DEDUCTION_RATES || {};
        if (parsed.DEDUCTION_RATES.MAX_TOTAL_DEDUCTION_PCT !== undefined) {
          CONFIG.DEDUCTION_RATES.MAX_TOTAL_DEDUCTION_PCT = parsed.DEDUCTION_RATES.MAX_TOTAL_DEDUCTION_PCT;
        }
        ["BATTERY", "APPEARANCE", "PARTS", "SELF_CHECKS"].forEach((sub) => {
          if (parsed.DEDUCTION_RATES[sub] && typeof parsed.DEDUCTION_RATES[sub] === "object") {
            CONFIG.DEDUCTION_RATES[sub] = Object.assign({}, CONFIG.DEDUCTION_RATES[sub] || {}, parsed.DEDUCTION_RATES[sub]);
          }
        });
      }
      if (parsed.TECHCOMBANK_INSTALLMENT && typeof parsed.TECHCOMBANK_INSTALLMENT === "object") {
        CONFIG.TECHCOMBANK_INSTALLMENT = Object.assign({}, CONFIG.TECHCOMBANK_INSTALLMENT || {}, parsed.TECHCOMBANK_INSTALLMENT);
      }
      if (Array.isArray(parsed.OVERLAP_RULES) && typeof OVERLAP_RULES !== "undefined") {
        OVERLAP_RULES.length = 0;
        parsed.OVERLAP_RULES.forEach((r) => OVERLAP_RULES.push(r));
      }
    }

    loadQuyTacData();
    loadProductsData();
    loadGiaHomNayData();

    const STORE_TECH_SPECS = {
      "up_13pm_256":     { series: "13", storage: "256GB", screen: "6.7 inch Super Retina XDR 120Hz ProMotion", chip: "Apple A15 Bionic 5 nhân GPU", camera: "3 Camera 12MP (Tele 3x, Macro)", port: "Lightning" },
      "up_14pro_128":    { series: "14", storage: "128GB", screen: "6.1 inch OLED 120Hz • Dynamic Island", chip: "Apple A16 Bionic (4nm)", camera: "Chính 48MP ProRAW + Tele 3x", port: "Lightning" },
      "up_14pm_256":     { series: "14", storage: "256GB", screen: "6.7 inch OLED 120Hz • Dynamic Island", chip: "Apple A16 Bionic (4nm)", camera: "Chính 48MP ProRAW + Tele 3x", port: "Lightning" },
      "up_15pm_256":     { series: "15", storage: "256GB", screen: "6.7 inch OLED 120Hz • Viền Titan siêu mỏng", chip: "Apple A17 Pro (3nm)", camera: "48MP + Tele Tiềm vọng 5x", port: "USB-C 3.0 (10Gbps)" },
      "up_16pro_128":    { series: "16", storage: "128GB", screen: "6.3 inch OLED 120Hz • Camera Control", chip: "Apple A18 Pro (3nm thế hệ 2)", camera: "48MP Fusion + 48MP Ultra Wide + Tele 5x", port: "USB-C 3.0" },
      "up_16pm_256":     { series: "16", storage: "256GB", screen: "6.9 inch OLED 120Hz • Camera Control", chip: "Apple A18 Pro (3nm thế hệ 2)", camera: "48MP Fusion + 48MP Ultra Wide + Tele 5x", port: "USB-C 3.0" },
      "up_16pm_256_new": { series: "16", storage: "256GB", screen: "6.9 inch OLED 120Hz • Camera Control", chip: "Apple A18 Pro (3nm thế hệ 2)", camera: "48MP Fusion + 48MP Ultra Wide + Tele 5x", port: "USB-C 3.0" },
      "up_17_256":       { series: "17", storage: "256GB", screen: "6.3 inch Super Retina XDR 120Hz ProMotion", chip: "Apple A19 (3nm thế hệ 3)", camera: "48MP Fusion 2x Tele + 12MP Ultra Wide", port: "USB-C" },
      "up_17pro_256":    { series: "17", storage: "256GB", screen: "6.3 inch ProMotion OLED chống phản chiếu", chip: "Apple A19 Pro", camera: "48MP Fusion + 48MP Ultra Wide + 48MP Tele 4x (zoom quang 8x)", port: "USB-C (USB 3, 10Gb/s)" },
      "up_17pm_256":     { series: "17", storage: "256GB", screen: "6.9 inch ProMotion OLED chống phản chiếu", chip: "Apple A19 Pro", camera: "48MP Fusion + 48MP Ultra Wide + 48MP Tele 4x (zoom quang học chất lượng 8x)", port: "USB-C (USB 3, tốc độ tối đa 10Gb/s)" }
    };

    const ALL_SERIES_DEFS = [
      { key: "ALL",   navLabel: "TẤT CẢ SERIES",    shortLabel: "Tất cả Series" },
      { key: "17",    navLabel: "IPHONE 17 SERIES", shortLabel: "iPhone 17 Series" },
      { key: "16",    navLabel: "IPHONE 16 SERIES", shortLabel: "iPhone 16 Series" },
      { key: "15",    navLabel: "IPHONE 15 SERIES", shortLabel: "iPhone 15 Series" },
      { key: "14",    navLabel: "IPHONE 14 SERIES", shortLabel: "iPhone 14 Series" },
      { key: "13",    navLabel: "IPHONE 13 SERIES", shortLabel: "iPhone 13 Series" },
      { key: "12",    navLabel: "IPHONE 12 SERIES", shortLabel: "iPhone 12 Series" },
      { key: "11",    navLabel: "IPHONE 11 SERIES", shortLabel: "iPhone 11 Series" },
      { key: "OTHER", navLabel: "MÁY KHÁC",         shortLabel: "Máy khác (Xs / XR / SE)" }
    ];

    function getModelSeriesKey(modelName) {
      const m = String(modelName || "").match(/iPhone\s+(\d+)/i);
      if (m) return m[1];
      if (/Air/i.test(modelName)) return "17";
      return "OTHER";
    }

    function getAvailableSeriesDefs() {
      const activeSet = new Set(["ALL"]);
      SHOP_UPGRADE_CATALOG.forEach((item) => {
        const sp = getProductSpec(item.id, item);
        if (sp && sp.series) activeSet.add(sp.series);
      });
      Object.keys(TRADE_IN_DATA).forEach((mName) => {
        if (hasAnyPrice(TRADE_IN_DATA[mName])) {
          activeSet.add(getModelSeriesKey(mName));
        }
      });
      return ALL_SERIES_DEFS.filter((def) => activeSet.has(def.key));
    }

    const REGION_OPTIONS = [
      { id: "vna",   label: "VN/A (Chính hãng Việt Nam)", delta: () => Number((CONFIG.REGION_DELTAS && CONFIG.REGION_DELTAS.vna) ?? 0) },
      { id: "lla",   label: "LL/A (Bản Mỹ - eSIM)", delta: (info) => (info.esim14Plus ? Number((CONFIG.REGION_DELTAS && CONFIG.REGION_DELTAS.lla_esim14Plus) ?? -500000) : Number((CONFIG.REGION_DELTAS && CONFIG.REGION_DELTAS.lla_default) ?? -200000)) },
      { id: "other", label: "Khác (ZA/A 2 SIM vật lý, J/A, KH/A...)", delta: () => Number((CONFIG.REGION_DELTAS && CONFIG.REGION_DELTAS.other) ?? -200000) }
    ];

    const ELIGIBILITY_OPTIONS = [
      { id: "clean",  label: "Quốc tế sạch, đã thoát iCloud, không MDM, không Panic-full", reject: false, badge: "Đạt chuẩn", type: "neutral" },
      { id: "reject", label: "Còn iCloud ẩn / Khóa mạng (Lock) / MDM / Lỗi Panic-full", reject: true, badge: "Từ chối thu", type: "reject" }
    ];

    const BATTERY_OPTIONS = [
      { id: "bat_85_plus", label: "Pin từ 85% trở lên (Pin zin hoạt động ổn định)", get pct() { return CONFIG.DEDUCTION_RATES.BATTERY.bat_85_plus; } },
      { id: "bat_80_84",   label: "Pin từ 80% – 84% (Hao mòn tự nhiên)", get pct() { return CONFIG.DEDUCTION_RATES.BATTERY.bat_80_84; } },
      { id: "bat_under80", label: "Pin dưới 80% hoặc báo Bảo trì (Cần thay pin mới)", get pct() { return CONFIG.DEDUCTION_RATES.BATTERY.bat_under80; } }
    ];

    const APPEARANCE_OPTIONS = [
      { id: "app_99",    label: "Đẹp keng 99% (Không cấn móp, kính không trầy)", get pct() { return CONFIG.DEDUCTION_RATES.APPEARANCE.app_99; } },
      { id: "app_light", label: "Phẩy nhẹ viền / Xước lông mèo (97–98%)", get pct() { return CONFIG.DEDUCTION_RATES.APPEARANCE.app_light; } },
      { id: "app_heavy", label: "Trầy cấn góc / Xước màn hình sâu", get pct() { return CONFIG.DEDUCTION_RATES.APPEARANCE.app_heavy; } }
    ];

    const PARTS_OPTIONS = [
      { id: "part_zin",          label: "Zin nguyên bản 100% (Chưa tháo mở, full chức năng)", get pct() { return CONFIG.DEDUCTION_RATES.PARTS.part_zin; } },
      { id: "part_rep",          label: "Đã thay pin/ép kính (Không báo linh kiện lạ)", get pct() { return CONFIG.DEDUCTION_RATES.PARTS.part_rep; } },
      { id: "part_unknown",      label: 'Màn hình/Pin/Camera báo "Linh kiện không xác định" trong Cài đặt', get pct() { return CONFIG.DEDUCTION_RATES.PARTS.part_unknown; } },
      { id: "part_severe",       label: "Mất Face ID, lỗi Camera hoặc đã sửa main", get pct() { return CONFIG.DEDUCTION_RATES.PARTS.part_severe; } },
      { id: "part_inspect_null", label: "Tình trạng đặc biệt khác (Cong khung / Ẩm nước nhẹ - Chưa có số trừ cố định)", get pct() { return CONFIG.DEDUCTION_RATES.PARTS.part_inspect_null; } }
    ];

    const TRADE_OPTIONS = [
      {
        id: "trade_up",
        label: "Thu cũ lên đời máy khác tại Chung Tín Apple - CT",
        get delta() { return Number(CONFIG.TRADE_IN_SUBSIDY ?? 300000); },
        get badge() {
          const sub = Math.max(0, Math.round(Number(CONFIG.TRADE_IN_SUBSIDY ?? 300000)));
          return `+${sub.toString().replace(/\B(?=(\d{3})+(?!\d))/g, ".")}đ Trợ giá`;
        },
        type: "plus"
      },
      { id: "sell_cash", label: "Bán đứt — phương thức nhận tiền cần xác nhận", delta: 0, badge: "+0đ", type: "neutral" }
    ];

    const DELIVERY_OPTIONS = [
      {
        id: "local",
        get label() { return CONFIG.LOCAL_DELIVERY_LABEL; },
        get badge() { return "Phí cần xác nhận"; },
        type: "neutral"
      },
      {
        id: "cod",
        label: "Đề nghị tư vấn giao xa (chưa chốt phí)",
        get badge() { return "Phí cần xác nhận"; },
        type: "plus"
      }
    ];

    const CHANNEL_OPTIONS = ["Chưa rõ", "TikTok", "Facebook", "Zalo / Bạn bè", "Google", "Instagram", "YouTube"];
    const PHOTO_SLOTS = [
      { id: "front", label: "Mặt trước" },
      { id: "back", label: "Mặt sau" },
      { id: "frame", label: "Viền & 4 góc" },
      { id: "screen", label: "Màn hình sáng" }
    ];

    function getVNDateParts(dateObj = new Date()) {
      try {
        const fmt = new Intl.DateTimeFormat("en-GB", {
          timeZone: "Asia/Ho_Chi_Minh",
          year: "numeric",
          month: "2-digit",
          day: "2-digit",
          hour: "2-digit",
          minute: "2-digit",
          second: "2-digit",
          hour12: false
        });
        const parts = {};
        fmt.formatToParts(dateObj).forEach((p) => { parts[p.type] = p.value; });
        const yyyy = parts.year;
        const yy = String(yyyy).slice(-2);
        const mm = parts.month;
        const dd = parts.day;
        return {
          yyyy: Number(yyyy),
          mm: Number(mm),
          dd: Number(dd),
          yyStr: yy,
          mmStr: mm,
          ddStr: dd,
          yymmdd: `${yy}${mm}${dd}`,
          ddmmyyyy: `${dd}/${mm}/${yyyy}`,
          timeStr: `${parts.hour}:${parts.minute}:${parts.second}`
        };
      } catch (e) {
        const d = dateObj;
        const yyyy = d.getFullYear();
        const mm = String(d.getMonth() + 1).padStart(2, "0");
        const dd = String(d.getDate()).padStart(2, "0");
        return {
          yyyy,
          mm: Number(mm),
          dd: Number(dd),
          yyStr: String(yyyy).slice(-2),
          mmStr: mm,
          ddStr: dd,
          yymmdd: `${String(yyyy).slice(-2)}${mm}${dd}`,
          ddmmyyyy: `${dd}/${mm}/${yyyy}`,
          timeStr: d.toTimeString().slice(0, 8)
        };
      }
    }

    function evaluatePriceFreshness(updatedAtIso = PRICE_DATA_UPDATED_AT, nowDate = new Date()) {
  const status=CTCore.freshness(updatedAtIso,nowDate.getTime(),CONFIG.PRICE_WARN_HOURS,CONFIG.PRICE_MAX_AGE_HOURS);
  const valid=status!=='INVALID', ts=Date.parse(updatedAtIso);
  return {valid,status:valid?status:'EXPIRED',ageHours:valid?(nowDate.getTime()-ts)/3600000:Infinity,
    formatted:valid?'Bảng giá cập nhật: '+new Date(ts).toLocaleString('vi-VN',{timeZone:'Asia/Ho_Chi_Minh'}):'Chưa có thời điểm giá hợp lệ'};
}

    function isPriceExpired() {
      return evaluatePriceFreshness(PRICE_DATA_UPDATED_AT).status === "EXPIRED";
    }

    function calculateWarrantyEnd(startDdmmyyyy, monthsToAdd = 6) {
      const m = String(startDdmmyyyy || "").trim().match(/^(\d{2})\/(\d{2})\/(\d{4})$/);
      if (!m) return "";
      const startDay = Number(m[1]);
      const startMonth = Number(m[2]);
      const startYear = Number(m[3]);

      const totalMonths = (startYear * 12 + (startMonth - 1)) + monthsToAdd;
      const targetYear = Math.floor(totalMonths / 12);
      const targetMonthIndex = totalMonths % 12;

      const maxDaysInTargetMonth = new Date(Date.UTC(targetYear, targetMonthIndex + 1, 0)).getUTCDate();
      const targetDay = Math.min(startDay, maxDaysInTargetMonth);

      return `${String(targetDay).padStart(2, "0")}/${String(targetMonthIndex + 1).padStart(2, "0")}/${targetYear}`;
    }

    function isValidVNPhone(phone) {
      const c = String(phone || "").replace(/[\s.\-()]/g, "");
      return !c || /^(0|\+84)(3|5|7|8|9)[0-9]{8}$/.test(c);
    }

    function isValidImeiOrSerial(val) {
      const c = String(val || "").trim();
      return !c || /^\d{15}$/.test(c) || /^[A-Za-z0-9]{8,12}$/.test(c);
    }

    function validateSubmissionPure(params) {
      const requireCaptcha = Boolean(params.requireCaptcha);
      if (requireCaptcha && params.honeypot && String(params.honeypot).trim() !== "") {
        return { valid: false, reason: "HONEYPOT_TRIGGERED" };
      }
      const rawPhone = String(params.phone || "").trim();
      const requirePhone = Boolean(params.requirePhone || (CONFIG.LEAD_ENDPOINT && String(CONFIG.LEAD_ENDPOINT).trim() !== ""));
      if ((requirePhone && !rawPhone) || !isValidVNPhone(rawPhone)) {
        return { valid: false, reason: "INVALID_PHONE" };
      }
      if (!isValidImeiOrSerial(params.imei)) {
        return { valid: false, reason: "INVALID_IMEI" };
      }
      if (requireCaptcha) {
        const parsedAns = Number(params.captchaInput);
        if (String(params.captchaInput ?? "").trim() === "" || Number.isNaN(parsedAns) || parsedAns !== params.expectedCaptcha) {
          return { valid: false, reason: "INVALID_CAPTCHA" };
        }
      }
      const requireConsent = Boolean(params.requireConsent);
      if (requireConsent && !params.consent) {
        return { valid: false, reason: "MISSING_CONSENT" };
      }
      return { valid: true, reason: "OK" };
    }

    function normalizeDeliveryId(id) {
      if (id === "meetup" || !id) return "local";
      return id === "cod" ? "cod" : "local";
    }

    function getRemoteReceiveNoteDisplay() {
      const raw = String(CONFIG.REMOTE_RECEIVE_NOTE || "").trim();
      const placeholderPrefix = "[" + "ĐIỀN";
      if (!raw || raw.startsWith(placeholderPrefix)) {
        return "Shop sẽ gửi địa chỉ nhận máy qua Zalo sau khi chốt giá";
      }
      return raw;
    }

    const BELOW_FLOOR_TEXT = "Máy cần nhân viên kiểm tra trực tiếp – liên hệ Zalo 0000 000 000";

    function calculateTradeIn(input) {
      const modelName = input.model;
      const info = TRADE_IN_DATA[modelName] || TRADE_IN_DATA["iPhone 13 Pro Max"] || { tier: 2, esim14Plus: false, prices: {} };
      const tier = info.tier;
      const basePrice = info.prices ? info.prices[input.storage] : null;
      const isUnpriced = basePrice === null || basePrice === undefined;
      const isRejected = input.eligibilityId === "reject";

      const reg = REGION_OPTIONS.find((r) => r.id === input.regionId) || REGION_OPTIONS[0];
      const regDelta = reg.delta(info);
      const bat = BATTERY_OPTIONS.find((b) => b.id === input.batteryId) || BATTERY_OPTIONS[0];
      const app = APPEARANCE_OPTIONS.find((a) => a.id === input.appearanceId) || APPEARANCE_OPTIONS[0];
      const part = PARTS_OPTIONS.find((p) => p.id === input.partsId) || PARTS_OPTIONS[0];
      const trade = TRADE_OPTIONS.find((t) => t.id === input.tradeId) || TRADE_OPTIONS[0];
      const normDelivId = normalizeDeliveryId(input.deliveryId);
      const delivery = DELIVERY_OPTIONS.find((d) => d.id === normDelivId) || DELIVERY_OPTIONS[0];
      const upgradeItem = SHOP_UPGRADE_CATALOG.find((u) => u.id === input.upgradeId) || null;

      const batDelta = calcPctDeductionAmount(basePrice, bat.pct);
      const appDelta = calcPctDeductionAmount(basePrice, app.pct);
      const partDelta = calcPctDeductionAmount(basePrice, part.pct);

      const staffInspectionItems = [];
      if (batDelta === null) staffInspectionItems.push(`Pin: ${bat.label}`);
      if (appDelta === null) staffInspectionItems.push(`Ngoại hình: ${app.label}`);
      if (partDelta === null) staffInspectionItems.push(`Linh kiện: ${part.label}`);

      const numericBatDelta = batDelta ?? 0;
      const numericAppDelta = appDelta ?? 0;
      const numericPartDelta = partDelta ?? 0;

      const failedChecks = Array.isArray(input.failedChecks) ? input.failedChecks : [];
      const overlappedCheckIds = new Set();
      const overlapNotesByCheckId = {};
      let overlapAdjustmentDelta = 0;

      OVERLAP_RULES.forEach((ov) => {
        const isPrimarySelected =
          (ov.group === "parts" && part.id === ov.optionId) ||
          (ov.group === "appearance" && app.id === ov.optionId);
        if (!isPrimarySelected) return;

        const primaryAbs = ov.group === "parts" ? Math.abs(numericPartDelta) : Math.abs(numericAppDelta);
        let sumGroupChecksAbs = 0;

        ov.checkIds.forEach((cid) => {
          overlapNotesByCheckId[cid] = ov.noteText;
          if (failedChecks.includes(cid)) {
            overlappedCheckIds.add(cid);
            const ruleObj = SELF_CHECK_RULES.find((r) => r.id === cid);
            const checkAbs = ruleObj ? Math.abs(calcPctDeductionAmount(basePrice, ruleObj.pct) || 0) : 0;
            sumGroupChecksAbs += checkAbs;
          }
        });

        const groupTotalAbs = Math.max(primaryAbs, sumGroupChecksAbs);
        if (groupTotalAbs > primaryAbs) {
          overlapAdjustmentDelta -= (groupTotalAbs - primaryAbs);
        }
      });

      const nonOverlappedSelfCheckDelta = failedChecks.reduce((sum, id) => {
        if (overlappedCheckIds.has(id)) return sum;
        const r = SELF_CHECK_RULES.find((x) => x.id === id);
        return sum + (r ? (calcPctDeductionAmount(basePrice, r.pct) || 0) : 0);
      }, 0);

      const selfCheckDelta = nonOverlappedSelfCheckDelta + overlapAdjustmentDelta;

      const maxPct = Number(CONFIG.DEDUCTION_RATES?.MAX_TOTAL_DEDUCTION_PCT ?? 0.60);
      const maxTotalAllowedDeduction = (!isUnpriced && basePrice > 0) ? Math.round(basePrice * maxPct) : 0;

      let rawMaxPossibleCheckDeduction = 0;
      const allOverlappedIdsWhenActive = new Set();
      OVERLAP_RULES.forEach((ov) => {
        const isPrimarySelected =
          (ov.group === "parts" && part.id === ov.optionId) ||
          (ov.group === "appearance" && app.id === ov.optionId);
        if (!isPrimarySelected) return;
        const primaryAbs = ov.group === "parts" ? Math.abs(numericPartDelta) : Math.abs(numericAppDelta);
        let sumAllGroupChecksAbs = 0;
        ov.checkIds.forEach((cid) => {
          allOverlappedIdsWhenActive.add(cid);
          const ruleObj = SELF_CHECK_RULES.find((r) => r.id === cid);
          const checkAbs = ruleObj ? Math.abs(calcPctDeductionAmount(basePrice, ruleObj.pct) || 0) : 0;
          sumAllGroupChecksAbs += checkAbs;
        });
        const groupMaxAbs = Math.max(primaryAbs, sumAllGroupChecksAbs);
        if (groupMaxAbs > primaryAbs) {
          rawMaxPossibleCheckDeduction += (groupMaxAbs - primaryAbs);
        }
      });
      SELF_CHECK_RULES.forEach((r) => {
        if (!allOverlappedIdsWhenActive.has(r.id)) {
          rawMaxPossibleCheckDeduction += Math.abs(calcPctDeductionAmount(basePrice, r.pct) || 0);
        }
      });

      const conditionDeductionAbs = Math.abs(numericBatDelta) + Math.abs(numericAppDelta) + Math.abs(numericPartDelta);
      const rawTotalDeductionAbs = conditionDeductionAbs + Math.abs(selfCheckDelta);
      const cappedTotalDeductionAbs = maxTotalAllowedDeduction > 0
        ? Math.min(rawTotalDeductionAbs, maxTotalAllowedDeduction)
        : rawTotalDeductionAbs;
      const isDeductionCapped = maxTotalAllowedDeduction > 0 && rawTotalDeductionAbs > maxTotalAllowedDeduction;

      const maxPossibleCheckDeduction = maxTotalAllowedDeduction > 0
        ? Math.min(rawMaxPossibleCheckDeduction, Math.max(0, maxTotalAllowedDeduction - conditionDeductionAbs))
        : rawMaxPossibleCheckDeduction;

      const uncappedNetPrice = (isRejected || isUnpriced)
        ? 0
        : (basePrice + regDelta - rawTotalDeductionAbs + trade.delta);
      const cappedNetPrice = (isRejected || isUnpriced)
        ? 0
        : (basePrice + regDelta - cappedTotalDeductionAbs + trade.delta);

      const minTradeVal = Number(CONFIG.MIN_TRADE_VALUE ?? 500000);
      const belowFloor = !isRejected && !isUnpriced && (cappedNetPrice < minTradeVal || uncappedNetPrice < minTradeVal || (tier === 1 && isDeductionCapped));

      const finalMax = (isRejected || isUnpriced || belowFloor)
        ? 0
        : Math.max(0, cappedNetPrice);
      const finalMin = (isRejected || isUnpriced || belowFloor)
        ? 0
        : Math.max(0, finalMax - CONFIG.SPREAD);

      let diffMin = 0, diffMax = 0;
      if (!isRejected && !isUnpriced && !belowFloor && input.tradeId === "trade_up" && upgradeItem && upgradeItem.available !== false && typeof upgradeItem.price === "number") {
        diffMin = upgradeItem.price - finalMax;
        diffMax = upgradeItem.price - finalMin;
      }

      return {
        tier,
        basePrice,
        isUnpriced,
        isRejected,
        belowFloor,
        isDeductionCapped,
        cappedTotalDeductionAbs,
        rawTotalDeductionAbs,
        requiresStaffInspection: staffInspectionItems.length > 0,
        staffInspectionItems,
        overlappedCheckIds: Array.from(overlappedCheckIds),
        overlapNotesByCheckId,
        reg,
        regDelta,
        bat,
        batDelta,
        app,
        appDelta,
        part,
        partDelta,
        selfCheckDelta,
        maxPossibleCheckDeduction,
        trade,
        delivery,
        upgradeItem,
        finalMin,
        finalMax,
        diffMin,
        diffMax
      };
    }

    function detectInAppBrowser() {
      try {
        const ua = navigator.userAgent || "";
        const match = ua.match(/\b(Zalo|FBAN|FBAV|Instagram|BytedanceWebview|TikTok|Musical\.ly|Line)\b/i);
        if (match) {
          const isIOS = /iPhone|iPad|iPod/i.test(ua);
          const appName = /Zalo/i.test(match[0]) ? "Zalo" : /FB/i.test(match[0]) ? "Facebook" : /TikTok|Bytedance|Musical/i.test(match[0]) ? "TikTok" : "ứng dụng";
          document.getElementById("inapp-name").textContent = appName;
          document.getElementById("inapp-browser-target").textContent = isIOS ? "Mở bằng Safari" : "Mở bằng Chrome";
          document.getElementById("inapp-banner").style.display = "block";
        }
      } catch (e) {}
    }

    function detectUtmInfo() {
      let channel = "Chưa rõ", utmCampaign = "";
      try {
        const params = new URLSearchParams(window.location.search);
        const utm = (params.get("utm_source") || params.get("src") || "").toLowerCase();
        utmCampaign = params.get("utm_campaign") || "";
        if (utm.includes("tiktok")) channel = "TikTok";
        else if (utm.includes("fb") || utm.includes("facebook")) channel = "Facebook";
        else if (utm.includes("zalo")) channel = "Zalo / Bạn bè";
        else if (utm.includes("google")) channel = "Google";
        else if (utm.includes("ig") || utm.includes("instagram")) channel = "Instagram";
        else if (utm.includes("yt") || utm.includes("youtube")) channel = "YouTube";
      } catch (e) {}
      return { channel, utmCampaign };
    }

    function generateTicketMeta() {
      const vn = getVNDateParts(new Date());
      const rand = Math.floor(1000 + Math.random() * 9000);
      return {
        code: `CT-${vn.yymmdd}-${rand}`,
        expiresAt: Date.now() + 24 * 60 * 60 * 1000
      };
    }

/* PD03-R5 STORAGE ENGINE BEGIN
 * Proposal only. Single cooperative writer; immutable journal before a multi-key update.
 * No pricing calculations. No automatic deletion of evidence or old malformed records.
 */
function createTradeStorageV5(options) {
  "use strict";
  const D = options.draftKey, T = options.ticketKey;
  const M = D + ":storage-review-transaction";
  const PREFIX = D + ":storage-review:v5:";
  const lockName = "ct-trade-draft-v5:" + D;
  let expected = null, held = false, busy = false, holdResolve = null;
  let claimEpoch = 0, pendingClaim = false, lastError = "", lastArchive = null;
  const rawOK = v => v === null || typeof v === "string";
  const copy = o => o === null ? null : JSON.parse(JSON.stringify(o));
  const fail = code => { throw new Error(code); };
  const storage = () => options.getStorage();
  function readRaw(key) {
    const v = storage().getItem(key);
    if (!rawOK(v)) fail("INVALID_STORAGE_RESULT");
    return v;
  }
  function capture() {
    const a = {draft:readRaw(D), ticket:readRaw(T), marker:readRaw(M)};
    const b = {draft:readRaw(D), ticket:readRaw(T), marker:readRaw(M)};
    if (!same(a,b)) fail("STORAGE_CHANGED_DURING_READ");
    return a;
  }
  function same(a,b) {
    return !!a && !!b && a.draft===b.draft && a.ticket===b.ticket && a.marker===b.marker;
  }
  function pairSame(a,b) { return a.draft===b.draft && a.ticket===b.ticket; }
  function archiveFor(markerRaw) {
    let m, a, encoded;
    try { m = JSON.parse(markerRaw); } catch (_) { fail("MALFORMED_TRANSACTION_MARKER"); }
    if (!m || m.version!==5 || typeof m.id!=="string" ||
        typeof m.archiveKey!=="string" || m.archiveKey!==PREFIX+m.id ||
        !["PENDING","ROLLING_BACK","COMMITTED","ROLLED_BACK"].includes(m.phase))
      fail("UNSUPPORTED_TRANSACTION_MARKER");
    encoded=readRaw(m.archiveKey);
    try { a=JSON.parse(encoded); } catch (_) { fail("MALFORMED_ARCHIVE"); }
    if (!a || a.version!==5 || a.id!==m.id || a.draftKey!==D || a.ticketKey!==T ||
        !a.before || !a.after || !rawOK(a.before.draft) || !rawOK(a.before.ticket) ||
        !rawOK(a.before.marker) || !rawOK(a.after.draft) || !rawOK(a.after.ticket))
      fail("INCOMPLETE_ARCHIVE");
    return {m,a,encoded};
  }
  function classify(s) {
    if (s.marker===null) return "READY";
    const {m,a}=archiveFor(s.marker);
    if (m.phase==="PENDING" || m.phase==="ROLLING_BACK") return "RECOVERY_REQUIRED";
    const target=m.phase==="COMMITTED"?a.after:a.before;
    if (!pairSame(s,target)) fail("TERMINAL_RECORD_DATA_MISMATCH");
    return "READY";
  }
  function read() {
    try {
      const s=capture(), status=classify(s);
      expected=s; lastError=status==="READY"?"":"RECOVERY_REQUIRED";
      return {ok:status==="READY",status,snapshot:copy(s),writer:held};
    } catch(e) {
      expected=null; lastError=String(e.message||e);
      return {ok:false,status:"BLOCKED_READ",error:lastError,snapshot:null,writer:held};
    }
  }
  function check() {
    try {
      if (!expected) fail("READ_REQUIRED");
      const now=capture();
      if (!same(now,expected)) fail("STALE_VIEW_RELOAD_REQUIRED");
      if (classify(now)!=="READY") fail("RECOVERY_REQUIRED");
      return true;
    } catch(e) { lastError=String(e.message||e);return false; }
  }
  function claim() {
    if (held) return Promise.resolve(true);
    if (pendingClaim) return Promise.resolve(false);
    let locks;
    try { locks=options.getLocks(); } catch (_) {}
    if (!locks || typeof locks.request!=="function") {
      lastError="WEB_LOCKS_UNAVAILABLE_READ_ONLY";return Promise.resolve(false);
    }
    pendingClaim=true;
    const epoch=++claimEpoch;
    return new Promise(resolve => {
      let settled=false;
      const finish=ok=>{if(!settled){settled=true;clearTimeout(timer);pendingClaim=false;resolve(ok);}};
      const timer=setTimeout(()=>{lastError="LOCK_REQUEST_TIMEOUT";++claimEpoch;finish(false);},options.claimTimeoutMs||2500);
      try {
        Promise.resolve(locks.request(lockName,{mode:"exclusive",ifAvailable:true}, lock=>{
          if (settled || epoch!==claimEpoch) return;
          if (!lock) {lastError="ANOTHER_TAB_WRITING";finish(false);return;}
          held=true;lastError="";
          const hold = new Promise(r=>{holdResolve=r;});
          finish(true);
          return hold;
        })).catch(e=>{
          // A late rejection from an expired request must not revoke a newer writer.
          if (epoch===claimEpoch) {
            held=false;holdResolve=null;lastError="LOCK_FAILED:"+String(e.message||e);
          }
          finish(false);
        });
      } catch(e) {lastError="LOCK_FAILED:"+String(e.message||e);finish(false);}
    });
  }
  function release() {
    ++claimEpoch;held=false;
    if (holdResolve) {const r=holdResolve;holdResolve=null;r();}
  }
  function verifyWrite(key,raw) {
    if (raw===null) storage().removeItem(key); else storage().setItem(key,raw);
    if (readRaw(key)!==raw) fail("WRITE_VERIFY_FAILED:"+key);
  }
  function marker(a,phase) {
    return JSON.stringify({version:5,id:a.id,archiveKey:PREFIX+a.id,phase});
  }
  function writeMarker(a,phase) { verifyWrite(M,marker(a,phase)); }
  function rollback(a) {
    // Establish a durable recovery state BEFORE trying either original key.
    writeMarker(a,"ROLLING_BACK");
    let bad=false;
    for (const [key,field] of [[D,"draft"],[T,"ticket"]]) {
      try {
        const v=readRaw(key);
        if (v!==a.before[field] && v!==a.after[field]) fail("EXTERNAL_WRITE_CONFLICT:"+field);
        if (v!==a.before[field]) verifyWrite(key,a.before[field]);
      } catch (_) { bad=true; }
    }
    const now=capture();
    if (bad || !pairSame(now,a.before)) fail("ROLLBACK_NOT_VERIFIED");
    writeMarker(a,"ROLLED_BACK");
    const final=capture();
    if (!pairSame(final,a.before) || final.marker!==marker(a,"ROLLED_BACK")) fail("ROLLBACK_FINAL_VERIFY");
    expected=final;
    return true;
  }
  function commit(next, reason, context) {
    if (busy || !held) {lastError=busy?"WRITE_BUSY":"WRITER_REQUIRED";return {ok:false,error:lastError};}
    if (!next || !rawOK(next.draft) || !rawOK(next.ticket)) {
      lastError="INVALID_NEXT_PAIR";return {ok:false,error:lastError};
    }
    busy=true;
    let a=null, pendingAttempted=false, committed=false, archiveKey=null, archiveVerified=false;
    try {
      if (!check()) fail(lastError);
      const before=copy(expected);
      if (pairSame(before,next)) return {ok:true,noChange:true,snapshot:copy(expected)};
      const id=options.newId();
      if (typeof id!=="string" || !/^[A-Za-z0-9-]{16,100}$/.test(id)) fail("BAD_TRANSACTION_ID");
      archiveKey=PREFIX+id;
      if (readRaw(archiveKey)!==null) fail("ARCHIVE_COLLISION");
      a={version:5,id,draftKey:D,ticketKey:T,createdAt:options.now(),
         reason:String(reason||"edit"),context:String(context||""),before,after:{draft:next.draft,ticket:next.ticket}};
      const encoded=JSON.stringify(a);
      verifyWrite(archiveKey,encoded);archiveVerified=true;lastArchive=archiveKey;
      if (!same(capture(),before)) fail("CHANGED_DURING_ARCHIVE");
      pendingAttempted=true;
      writeMarker(a,"PENDING");
      const observed=capture();
      if (!pairSame(observed,before) || observed.marker!==marker(a,"PENDING")) fail("CHANGED_BEFORE_WRITE");
      verifyWrite(T,next.ticket);
      verifyWrite(D,next.draft);
      if (!pairSame(capture(),next)) fail("PAIR_VERIFY_FAILED");
      writeMarker(a,"COMMITTED");
      const final=capture();
      if (!pairSame(final,next) || final.marker!==marker(a,"COMMITTED")) fail("COMMIT_FINAL_VERIFY");
      expected=final;lastError="";committed=true;
      return {ok:true,committed:true,archiveKey,snapshot:copy(final)};
    } catch(e) {
      lastError=String(e.message||e);
      let rollbackVerified=false;
      if (a && pendingAttempted && !committed) {
        try {
          const observed=readRaw(M);
          if ([marker(a,"PENDING"),marker(a,"ROLLING_BACK"),marker(a,"COMMITTED")].includes(observed)) {
            rollbackVerified=rollback(a);
          }
        } catch (_) { /* Keep durable marker. Never advertise a verified rollback. */ }
      }
      return {ok:false,error:lastError,archiveKey:archiveVerified?archiveKey:null,rollbackVerified};
    } finally {busy=false;}
  }
  function recover() {
    if (!held || busy) return {ok:false,error:!held?"WRITER_REQUIRED":"WRITE_BUSY"};
    busy=true;
    try {
      const s=capture();
      if (s.marker===null) fail("NO_PENDING_TRANSACTION");
      const {m,a,encoded}=archiveFor(s.marker);
      if (!["PENDING","ROLLING_BACK"].includes(m.phase)) fail("NO_PENDING_TRANSACTION");
      // The immutable record must remain exactly the one read before rollback.
      if (readRaw(m.archiveKey)!==encoded) fail("ARCHIVE_CHANGED");
      for (const field of ["draft","ticket"])
        if (s[field]!==a.before[field] && s[field]!==a.after[field]) fail("EXTERNAL_WRITE_CONFLICT:"+field);
      rollback(a);lastError="";
      return {ok:true,rolledBack:true,archiveKey:m.archiveKey,snapshot:copy(expected)};
    } catch(e) {
      lastError=String(e.message||e);
      return {ok:false,error:lastError};
    } finally {busy=false;}
  }
  return {read,check,claim,release,commit,recover,
    info:()=>({writer:held,busy,pendingClaim,error:lastError,archiveKey:lastArchive,snapshot:copy(expected)}),
    keys:Object.freeze({draft:D,ticket:T,marker:M,prefix:PREFIX,lock:lockName})};
}
/* PD03-R5 STORAGE ENGINE END */


    // R5 proposal: storage writes are centralized in tradeStorage.commit/recover.
    const tradeStorage = createTradeStorageV5({
      draftKey: CONFIG.DRAFT_STORAGE_KEY, ticketKey: CONFIG.TICKET_STORAGE_KEY,
      getStorage: () => window.localStorage,
      getLocks: () => navigator.locks,
      newId: () => crypto.randomUUID(),
      now: () => Date.now()
    });
    const bootstrapStorage = tradeStorage.read();
    function parseTradeRaw(raw) {
      if (raw === null) return null;
      return JSON.parse(raw);
    }
    function validTicketMeta(meta) {
      return !!meta && /^CT-\d{6}-\d{4}$/.test(meta.code) &&
        Number.isFinite(meta.expiresAt) && meta.expiresAt > Date.now();
    }
    function getOrCreateTicketMeta(forceNew = false) {
      // Read-only bootstrap. Never create/renew persisted storage here.
      if (!forceNew && bootstrapStorage.snapshot) {
        try {
          const saved = parseTradeRaw(bootstrapStorage.snapshot.ticket);
          if (validTicketMeta(saved)) return saved;
        } catch (_) { /* malformed bytes remain untouched and require explicit review */ }
      }
      return generateTicketMeta(); // in-memory preview identity only
    }

    const initialUtm = detectUtmInfo();
    const initialTicket = getOrCreateTicketMeta(false);

    const DEFAULT_STATE = {
      activeView: "wizard",
      model: "iPhone 13 Pro Max",
      storage: "256GB",
      regionId: "vna",
      eligibilityId: "clean",
      batteryId: "bat_85_plus",
      appearanceId: "app_99",
      partsId: "part_zin",
      failedChecks: [],
      tradeId: "trade_up",
      deliveryId: "local",
      channel: initialUtm.channel,
      utmCampaign: initialUtm.utmCampaign,
      upgradeId: (SHOP_UPGRADE_CATALOG[3] || SHOP_UPGRADE_CATALOG[0] || { id: "up_15pm_256" }).id,
      customerName: "",
      customerPhone: "",
      customerImei: "",
      consent: false,
      note: "",
      photos: {},
      activeGuide: "pin",
      searchQuery: "",
      currentStep: 1,
      showAllSteps: false,
      touched: false,
      valuationCompleted: false,
      ticketCode: initialTicket.code,
      expiresAt: initialTicket.expiresAt
    };

    let state = { ...DEFAULT_STATE, failedChecks: [], photos: {} };

    let p4State = {
      series: "ALL",
      storage: "ALL",
      priceRange: "ALL",
      sort: "featured",
      searchQuery: "",
      compareSkus: [],
      activeDetailSku: "up_15pm_256",
      instType: "FULL_PRICE",
      instMonths: 6,
      instSelected: false,
      showDetail: false,
      selectedColorsBySku: {},
      selectedColorsByModel: {}
    };

    function openDetailPanel() {
      p4State.showDetail = true;
      const d = document.getElementById("p4-product-detail-card");
      if (d) { d.style.display = ""; d.scrollIntoView({ behavior: "smooth" }); }
    }


    function safeDraftFrom(s) {
      return {
        model:s.model, storage:s.storage, regionId:s.regionId, eligibilityId:s.eligibilityId,
        batteryId:s.batteryId, appearanceId:s.appearanceId, partsId:s.partsId,
        failedChecks:Array.isArray(s.failedChecks)?s.failedChecks.slice():[],
        tradeId:s.tradeId, deliveryId:s.deliveryId, channel:s.channel, upgradeId:s.upgradeId,
        ticketCode:s.ticketCode, draftExpiresAt:Date.now()+24*60*60*1000
      };
    }
    function blockTradeStorage(error) {
      const code=String(error||"STORAGE_BLOCKED");
      const writerOnly=["WRITER_REQUIRED","ANOTHER_TAB_WRITING","LOCK_REQUEST_TIMEOUT",
        "WEB_LOCKS_UNAVAILABLE_READ_ONLY"].includes(code) || code.startsWith("LOCK_FAILED:");
      if (writerOnly) {
        if (!state.storageWriterBlock) state.storageWriterBlock={
          required:!!state.storageReviewRequired,blocked:!!state.storageReviewBlocked,
          error:String(state.storageReviewError||"")};
        state.storageWriterError=code;
        if (!state.storageWriterBlock.blocked) state.storageReviewError=code;
      } else {
        state.storageWriterBlock=null;state.storageWriterError="";
        state.storageReviewError=code;
      }
      state.storageReviewBlocked=true;
      state.valuationCompleted=false; state.currentStep=1;
      renderTradeStorageStatus();
      return false;
    }
    function saveDraft() {
      if (state.storageReviewRequired || state.storageReviewBlocked) return false;
      if (state.model==="iPhone 17e" && !["256GB","512GB"].includes(state.storage))
        return blockTradeStorage("INVALID_17E_CAPACITY");
      if (!validTicketMeta({code:state.ticketCode,expiresAt:state.expiresAt}))
        return blockTradeStorage("TICKET_RENEWAL_REQUIRES_EXPLICIT_ACTION");
      const r=tradeStorage.commit({
        draft:JSON.stringify(safeDraftFrom(state)),
        ticket:JSON.stringify({code:state.ticketCode,expiresAt:state.expiresAt})
      },"save-draft",String(state.restoredRawUrl||""));
      if (!r.ok) {
        if(r.archiveKey)state.storageEvidenceArchiveKey=r.archiveKey;
        state.storageRollbackVerified=r.rollbackVerified===true;
        return blockTradeStorage(r.error);
      }
      state.storageEvidenceArchiveKey=r.archiveKey||state.storageEvidenceArchiveKey;
      state.storageReviewError=""; renderTradeStorageStatus();
      return true;
    }

    function getBaseSiteUrl() {
      const cfgUrl = String(CONFIG.SITE_URL || "").trim();
      if (/^https?:\/\//i.test(cfgUrl)) {
        return cfgUrl.split("?")[0];
      }
      return window.location.href.split("?")[0];
    }

    let openedFromSharedTicketUrl = false;


    function restoreFromUrlOrDraft(searchStr = window.location.search) {
      openedFromSharedTicketUrl=false;
      state.storageReviewRequired=false;state.storageReviewBlocked=false;state.storageReviewError="";
      state.storageWriterBlock=null;state.storageWriterError="";
      state.sharedTicketCode="";state.storageUrlError="";
      state.customerName="";state.customerPhone="";state.customerImei="";state.note="";
      state.consent=false;state.valuationCompleted=false;
      const read=tradeStorage.read();
      state.restoredRawUrl=String(searchStr||"");
      state.restoredStorageEvidence={captureVersion:5,captureComplete:!!read.snapshot,
        rawDraft:read.snapshot?read.snapshot.draft:null,rawTicket:read.snapshot?read.snapshot.ticket:null,
        rawMarker:read.snapshot?read.snapshot.marker:null,rawUrl:state.restoredRawUrl};
      if (!read.ok) {
        state.storage="";state.storageReviewRequired=true;
        blockTradeStorage(read.error||read.status);return false;
      }
      let draft=null,ticket=null,malformed=false;
      try {draft=parseTradeRaw(read.snapshot.draft);} catch (_) {malformed=true;}
      try {ticket=parseTradeRaw(read.snapshot.ticket);} catch (_) {malformed=true;}
      const params=new URLSearchParams(searchStr);
      let fromURL=!!(params.get("m") && Object.hasOwn(TRADE_IN_DATA,params.get("m")));
      let consumedURL=false;
      // An exact URL already converted by this verified commit must not replay the old estimate.
      // Other shared links (or the same link in another browser) stay read-only shared views.
      if (fromURL && read.snapshot.marker!==null) {
        try {
          const marker=parseTradeRaw(read.snapshot.marker);
          if (marker.phase==="COMMITTED") {
            const archived=parseTradeRaw(localStorage.getItem(marker.archiveKey));
            consumedURL=!!(archived && archived.context===String(searchStr||"") &&
              ["explicit-capacity","explicit-renew","explicit-reset"].includes(archived.reason) &&
              archived.after.draft===read.snapshot.draft && archived.after.ticket===read.snapshot.ticket);
            if (consumedURL) fromURL=false;
          }
        } catch (_) {return blockTradeStorage("URL_COMMIT_EVIDENCE_READ_FAILED");}
      }
      if (validTicketMeta(ticket)) {state.ticketCode=ticket.code;state.expiresAt=ticket.expiresAt;}
      if (fromURL && /^CT-\d{6}-\d{4}$/.test(params.get("code")||"")) {
        state.sharedTicketCode=params.get("code");
        state.ticketCode=state.sharedTicketCode;state.expiresAt=0;
        openedFromSharedTicketUrl=true; // viewing a link grants no write or completion rights
      }
      const localPresent=read.snapshot.draft!==null;
      const sourceData=fromURL?{
        model:params.get("m"),storage:params.get("s"),
        regionId:params.get("r"),eligibilityId:params.get("el"),batteryId:params.get("bat"),
        appearanceId:params.get("app"),partsId:params.get("part"),
        failedChecks:(params.get("chk")||"").split(",").filter(Boolean),
        tradeId:params.get("tr"),deliveryId:params.get("deliveryId")||params.get("d"),upgradeId:params.get("up")
      }:draft;
      if (sourceData && Object.hasOwn(TRADE_IN_DATA,sourceData.model)) {
        state.model=sourceData.model;
        state.storage=sourceData.storage||"";
        for (const [key,opts] of [["regionId",REGION_OPTIONS],["eligibilityId",ELIGIBILITY_OPTIONS],
          ["batteryId",BATTERY_OPTIONS],["appearanceId",APPEARANCE_OPTIONS],["partsId",PARTS_OPTIONS],
          ["tradeId",TRADE_OPTIONS]]) {
          if (opts.some(x=>x.id===sourceData[key])) state[key]=sourceData[key];
        }
        state.failedChecks=Array.isArray(sourceData.failedChecks)
          ?sourceData.failedChecks.filter(id=>SELF_CHECK_RULES.some(x=>x.id===id)):[];
        state.deliveryId=normalizeDeliveryId(sourceData.deliveryId||"local");
        if (SHOP_UPGRADE_CATALOG.some(x=>x.id===sourceData.upgradeId)) state.upgradeId=sourceData.upgradeId;
        // Local-draft attribution belongs to that draft, not to the current entry URL.
        // Keep this allowlist in parity with CHANNEL_OPTIONS (covered by regression).
        if (!fromURL) {
          const channels=["Chưa rõ","TikTok","Facebook","Zalo / Bạn bè","Google","Instagram","YouTube"];
          state.channel=typeof sourceData.channel==="string" && channels.includes(sourceData.channel)
            ?sourceData.channel:"Chưa rõ";
        }
        state.touched=true;
      }
      state.restoredStorageEvidence.storage=sourceData?.storage??null;
      state.restoredStorageEvidence.model=sourceData?.model??null;
      state.restoredStorageEvidence.origin=fromURL?"url":"draft";
      const bad17=state.model==="iPhone 17e" && !["256GB","512GB"].includes(state.storage);
      const badDraft=localPresent && (!draft || !Object.hasOwn(TRADE_IN_DATA,draft.model) ||
        !Number.isFinite(draft.draftExpiresAt) || draft.draftExpiresAt<=Date.now() ||
        !STORAGE_LIST.includes(draft.storage));
      const badPair=localPresent && (!validTicketMeta(ticket) ||
        (draft && draft.ticketCode && draft.ticketCode!==ticket?.code));
      const badTicket=read.snapshot.ticket!==null && !validTicketMeta(ticket);
      // A URL is a view, not consent to replace whatever is already stored.
      if (fromURL || malformed || badDraft || badPair || badTicket || bad17) {
        state.storageReviewRequired=true;state.storageReviewBlocked=false;
        state.currentStep=1;state.valuationCompleted=false;
        state.restoredStorageOriginal=sourceData?.storage??null;
        state.storageReviewError=fromURL?"URL_REQUIRES_EXPLICIT_NEW_ESTIMATE":
          malformed?"MALFORMED_ORIGINAL_REQUIRES_REVIEW":bad17?"INVALID_17E_CAPACITY":"ORIGINAL_REQUIRES_REVIEW";
        if (bad17) state.storage="";
        if (fromURL && state.sharedTicketCode && !bad17 && STORAGE_LIST.includes(state.storage))
          state.currentStep=7; // read-only shared ticket; exporting still requires resolved capacity
      }
      if (consumedURL) {
        try {
          const cleaned=new URLSearchParams(window.location.search);
          ["m","s","r","el","bat","app","part","chk","tr","d","deliveryId","up","code"].forEach(k=>cleaned.delete(k));
          const query=cleaned.toString();
          window.history.replaceState(window.history.state,"",
            window.location.pathname+(query?"?"+query:"")+(window.location.hash||""));
          state.restoredRawUrl="";
        } catch (_) {
          state.storageUrlError="URL_SYNC_REQUIRED";
          return blockTradeStorage("URL_SYNC_REQUIRED");
        }
      }
      renderTradeStorageStatus();
      return !state.storageReviewBlocked;
    }

    function formatVND(amount) {
      return Math.max(0, Math.round(amount)).toString().replace(/\B(?=(\d{3})+(?!\d))/g, ".") + "đ";
    }
    function formatSigned(num) {
      if (num === null || num === undefined) return "Cần NV kiểm tra thêm";
      if (num === 0) return "+0đ";
      return (num > 0 ? "+" : "-") + Math.abs(num).toString().replace(/\B(?=(\d{3})+(?!\d))/g, ".") + "đ";
    }
    function escapeHTML(str) {
      return String(str).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;");
    }
    function hasAnyPrice(obj) {
      return obj && obj.prices && STORAGE_LIST.some((cap) => obj.prices[cap] !== null && obj.prices[cap] !== undefined);
    }
    function getModelInfo() {
      return TRADE_IN_DATA[state.model] || TRADE_IN_DATA[Object.keys(TRADE_IN_DATA)[0]] || { tier: 2, esim14Plus: false, prices: {} };
    }
    function getValidStorage(modelName, pref) {
      const info = TRADE_IN_DATA[modelName] || {}, prices = info.prices || {};
      if (modelName === "iPhone 17e") {
        // Hardware validity is independent of whether a price is known.
        if (["256GB", "512GB"].includes(pref)) return pref;
        if (pref !== undefined && pref !== null && pref !== "") return "";
        return ["256GB", "512GB"].includes(info.pop) ? info.pop : "256GB";
      }
      if (prices[pref] !== null && prices[pref] !== undefined) return pref;
      return STORAGE_LIST.find((cap) => prices[cap] !== null && prices[cap] !== undefined) || "128GB";
    }

    function reviewRestored17eStorage(rawStorage, origin) {
      if (state.model!=="iPhone 17e" || ["256GB","512GB"].includes(rawStorage)) return;
      state.storageReviewRequired=true;state.storage="";state.valuationCompleted=false;state.currentStep=1;
      state.restoredStorageOriginal=rawStorage??null;
      state.storageReviewError="INVALID_17E_CAPACITY";
      openedFromSharedTicketUrl=false;
    }
    function hasResolvedTradeCapacity() {
      return !state.storageReviewRequired && !state.storageReviewBlocked &&
        tradeStorage.info().writer && tradeStorage.check() &&
        (state.model!=="iPhone 17e" || ["256GB","512GB"].includes(state.storage));
    }
    function requireResolvedTradeCapacity() {
      if (hasResolvedTradeCapacity()) return true;
      state.valuationCompleted=false;state.currentStep=1;
      showToast("Chưa thể hoàn tất: kiểm tra quyền ghi, bản nháp và dung lượng; không tự chuyển hồ sơ cũ.");
      renderTradeStorageStatus();return false;
    }
    function archiveRestoredStorageEvidence() {
      // Read-only validation. Append-only archive is created in commit before any mutation.
      const e=state.restoredStorageEvidence,s=tradeStorage.info().snapshot;
      return tradeStorage.check() && !!e && e.captureComplete===true && !!s &&
        Object.hasOwn(e,"rawDraft") && Object.hasOwn(e,"rawTicket") &&
        (e.rawDraft===null || typeof e.rawDraft==="string") &&
        (e.rawTicket===null || typeof e.rawTicket==="string") &&
        e.rawDraft===s.draft && e.rawTicket===s.ticket && e.rawMarker===s.marker;
    }
    function renderTradeAfterCommit() {
      // A rendering exception must NEVER trigger a storage rollback.
      try {renderAll();renderTradeStorageStatus();state.storageRenderError="";return true;}
      catch(e) {
        state.storageRenderError=String(e.message||e);
        try {renderTradeStorageStatus();showToast("Dữ liệu đã lưu, nhưng hiển thị lỗi. Tải lại để đọc trạng thái đã kiểm.");} catch (_) {}
        return false;
      }
    }
    function newDistinctTradeTicket() {
      const excluded=new Set([state.ticketCode]);
      try {const t=parseTradeRaw(tradeStorage.info().snapshot?.ticket??null);if(t?.code)excluded.add(t.code);}catch(_){}
      const urlCode=new URLSearchParams(state.restoredRawUrl||"").get("code");if(urlCode)excluded.add(urlCode);
      for(let i=0;i<32;i++){const m=generateTicketMeta();if(validTicketMeta(m)&&!excluded.has(m.code))return m;}
      throw Error("NEW_TICKET_ID_UNAVAILABLE");
    }
    function commitTradeState(next, reason, removeDraft=false, outcome=null) {
      // The boolean reports readiness; this caller-local receipt records durable storage success.
      if (outcome) {outcome.storageCommitted=false;outcome.urlSynced=false;}
      // Do not replace a verified commit while its URL still needs reconciliation.
      if (state.storageUrlError==="URL_SYNC_REQUIRED" || state.storageReviewError==="URL_SYNC_REQUIRED")
        return blockTradeStorage("URL_SYNC_REQUIRED");
      if (!tradeStorage.info().writer || !tradeStorage.check())
        return blockTradeStorage(tradeStorage.info().error||"WRITER_REQUIRED");
      let meta;
      try {meta=newDistinctTradeTicket();}catch(e){return blockTradeStorage(e.message);}
      const candidate={...next,ticketCode:meta.code,expiresAt:meta.expiresAt,
        storageReviewRequired:false,storageReviewBlocked:false,storageReviewError:"",
        storageWriterBlock:null,storageWriterError:"",storageUrlError:"",sharedTicketCode:"",
        valuationCompleted:false,currentStep:1};
      if(candidate.model==="iPhone 17e" && !["256GB","512GB"].includes(candidate.storage))
        return blockTradeStorage("INVALID_17E_CAPACITY");
      const r=tradeStorage.commit({draft:removeDraft?null:JSON.stringify(safeDraftFrom(candidate)),
        ticket:JSON.stringify(meta)},reason,String(state.restoredRawUrl||""));
      if(!r.ok) {
        if(r.archiveKey)state.storageEvidenceArchiveKey=r.archiveKey;
        state.storageRollbackVerified=r.rollbackVerified===true;
        return blockTradeStorage(r.error);
      }
      if (outcome) outcome.storageCommitted=true;
      state=candidate;state.storageEvidenceArchiveKey=r.archiveKey;
      openedFromSharedTicketUrl=false;
      // Storage is already committed. History failure must NOT roll it back or announce readiness.
      try {
        const cleaned=new URLSearchParams(window.location.search);
        const consumedKeys=["m","s","r","el","bat","app","part","chk","tr","d","deliveryId","up","code"];
        if (consumedKeys.some(k=>cleaned.has(k))) {
          consumedKeys.forEach(k=>cleaned.delete(k));
          const query=cleaned.toString();
          window.history.replaceState(window.history.state,"",
            window.location.pathname+(query?"?"+query:"")+(window.location.hash||""));
        }
        state.restoredRawUrl="";
      } catch (_) {
        state.storageUrlError="URL_SYNC_REQUIRED";
        return blockTradeStorage("URL_SYNC_REQUIRED");
      }
      if (outcome) outcome.urlSynced=true;
      return true;
    }
    function selectTradeModel(name) {
      if (!Object.hasOwn(TRADE_IN_DATA,name)) return false;
      if (state.storageReviewRequired || state.storageReviewBlocked) {requireResolvedTradeCapacity();return false;}
      if(!tradeStorage.info().writer) return blockTradeStorage("WRITER_REQUIRED");
      const pref=name==="iPhone 17e"&&!["256GB","512GB"].includes(state.storage)?undefined:state.storage;
      state.touched=true;state.model=name;state.storage=getValidStorage(name,pref);
      const ok=saveDraft();renderTradeAfterCommit();return ok;
    }
    function selectTradeCapacity(cap) {
      if (!STORAGE_LIST.includes(cap) || (state.model==="iPhone 17e" && !["256GB","512GB"].includes(cap))) return false;
      if (state.storageReviewBlocked) {requireResolvedTradeCapacity();return false;}
      if(!tradeStorage.info().writer || !tradeStorage.check()) return blockTradeStorage(tradeStorage.info().error||"WRITER_REQUIRED");
      if(state.storageReviewRequired && !archiveRestoredStorageEvidence())
        return blockTradeStorage("INCOMPLETE_ORIGINAL_EVIDENCE");
      let ok;
      if(state.storageReviewRequired) ok=commitTradeState({...state,storage:cap,touched:true},"explicit-capacity");
      else {state.touched=true;state.storage=cap;ok=saveDraft();}
      if(ok)renderTradeAfterCommit();return ok;
    }
    function resetTradeDraft() {
      const fresh={...DEFAULT_STATE,failedChecks:[],photos:{},channel:initialUtm.channel,
        utmCampaign:initialUtm.utmCampaign,touched:false};
      const outcome={storageCommitted:false,urlSynced:false};
      if(!commitTradeState(fresh,"explicit-reset",true,outcome)) {
        if (outcome.storageCommitted)
          showToast("Đã đặt lại dữ liệu lưu; liên kết chưa đồng bộ. Không thao tác tiếp, hãy tải lại để đối chiếu phiếu đã lưu.");
        else if (state.storageUrlError==="URL_SYNC_REQUIRED" || state.storageReviewError==="URL_SYNC_REQUIRED")
          showToast("Chưa thực hiện đặt lại mới: liên kết của dữ liệu đã lưu chưa đồng bộ. Hãy tải lại để đối chiếu.");
        else showToast("Chưa xác minh đặt lại thành công. Kiểm tra trạng thái phục hồi trước khi tiếp tục.");
        return false;
      }
      p4State.instSelected=false;
      ["model-search","customer-name","customer-phone","customer-imei","customer-note","captcha-answer"].forEach(id=>{
        const el=document.getElementById(id);if(el)el.value="";
      });
      const consent=document.getElementById("privacy-consent");if(consent)consent.checked=false;
      try {initCaptcha();}catch(e){state.storageRenderError=String(e.message||e);}
      if(renderTradeAfterCommit())showToast("Đã đặt lại lựa chọn và kiểm tra dữ liệu lưu.");
      return true;
    }
    function renewTradeTicket() {
      if(state.storageReviewRequired || state.storageReviewBlocked) {requireResolvedTradeCapacity();return false;}
      const ok=commitTradeState({...state},"explicit-renew");
      if(ok && renderTradeAfterCommit()) {updateCountdown();showToast("Đã tạo phiếu tham khảo mới và kiểm tra dữ liệu lưu.");}
      return ok;
    }
    async function claimTradeWriter() {
      const ok=await tradeStorage.claim();
      if (!ok) return blockTradeStorage(tradeStorage.info().error||"WRITER_REQUIRED");
      // Acquiring a lock is NOT permission to adopt changed or unresolved data.
      if (!tradeStorage.check()) return blockTradeStorage(tradeStorage.info().error);
      if (state.storageWriterBlock) {
        const prior=state.storageWriterBlock;
        state.storageReviewRequired=prior.required;
        state.storageReviewBlocked=prior.blocked;
        state.storageReviewError=prior.error;
        state.storageWriterBlock=null;state.storageWriterError="";
      }
      renderTradeStorageStatus();return true;
    }
    function releaseTradeWriter() {tradeStorage.release();renderTradeStorageStatus();}
    function recoverTradeDraft() {
      const r=tradeStorage.recover();
      if(!r.ok) {blockTradeStorage(r.error);showToast("Chưa khôi phục được. Không xóa dấu phục hồi hoặc bản cứu hộ.");return false;}
      state={...DEFAULT_STATE,failedChecks:[],photos:{}};
      restoreFromUrlOrDraft("");renderTradeAfterCommit();
      showToast("Đã khôi phục đúng bản trước giao dịch. Kiểm tra lại lựa chọn; chưa chuyển đổi hồ sơ.");return true;
    }
    function renderTradeStorageStatus() {
      const host=document.getElementById("sec-wizard-dinh-gia");if(!host)return;
      let box=document.getElementById("ct-trade-storage-status");
      if(!box) {box=document.createElement("div");box.id="ct-trade-storage-status";box.setAttribute("role","status");host.prepend(box);}
      box.replaceChildren();
      const info=tradeStorage.info(),p=document.createElement("p");
      p.textContent=state.storageUrlError?"Dữ liệu đã lưu nhưng chưa đồng bộ được liên kết. Không tạo phiếu tiếp; tải lại để đối chiếu bản đã lưu.":
        state.storageRenderError?"Dữ liệu và giao diện cần kiểm tra lại. Không thao tác tiếp trước khi tải lại.":
        state.storageReviewBlocked?"Chưa thể ghi: "+String(state.storageReviewError||info.error):
        state.storageReviewRequired?"Bản gốc còn được giữ. Chọn rõ dung lượng để tạo ước tính mới, hoặc dùng Đặt lại.":
        info.writer?"Tab này đang có quyền ghi bản nháp.":"Chế độ chỉ đọc. Một tab khác có thể đang giữ quyền ghi.";
      box.appendChild(p);
      if (state.sharedTicketCode) {
        const shared=document.createElement("p");
        shared.id="ct-shared-ticket-summary";
        shared.textContent="Phiếu chia sẻ "+state.sharedTicketCode+" · "+state.model+" · "+(state.storage||"Dung lượng cần xác nhận")+
          ". Chỉ xem; liên kết không xác nhận giá hoặc gia hạn phiếu. Chọn rõ dung lượng để tạo phiếu mới.";
        box.appendChild(shared);
      }
      for(const [label,action,disabled] of [
        ["Nhận quyền ghi",claimTradeWriter,info.writer],
        ["Nhường quyền ghi",releaseTradeWriter,!info.writer],
        ["Phục hồi giao dịch dang dở",recoverTradeDraft,!info.writer]
      ]) {
        const b=document.createElement("button");b.type="button";b.textContent=label;b.disabled=disabled;
        b.className="btn btn-secondary";b.style.minHeight="44px";b.style.margin="4px";
        b.addEventListener("click",action);box.appendChild(b);
      }
    }

    function ensureValidSelections() {
      if (!TRADE_IN_DATA[state.model]) {
        const keys = Object.keys(TRADE_IN_DATA);
        state.model = keys.includes("iPhone 13 Pro Max") ? "iPhone 13 Pro Max" : (keys[0] || "iPhone 13 Pro Max");
      }
      if (state.storageReviewRequired || state.storageReviewBlocked) {
        // Keep a valid displayed capacity; review status still prevents completion/writes.
        if (!STORAGE_LIST.includes(state.storage) ||
            (state.model === "iPhone 17e" && !["256GB","512GB"].includes(state.storage))) state.storage = "";
      } else if (state.model === "iPhone 17e" && state.storage && !["256GB","512GB"].includes(state.storage)) {
        reviewRestored17eStorage(state.storage, "selection");
        state.storage = "";
      } else {
        state.storage = getValidStorage(state.model, state.storage);
      }
      state.deliveryId = normalizeDeliveryId(state.deliveryId);
      if (SHOP_UPGRADE_CATALOG.length > 0 && !SHOP_UPGRADE_CATALOG.some((u) => u.id === state.upgradeId)) {
        state.upgradeId = SHOP_UPGRADE_CATALOG[0].id;
      }
      const availSeries = getAvailableSeriesDefs();
      if (!availSeries.some((s) => s.key === p4State.series)) {
        p4State.series = "ALL";
      }
    }

    function getCalculation() {
      return calculateTradeIn(state);
    }

    /* ════════ RENDER PROMO STRIP, TRUST BANNER, SERIES NAV & FOOTER ════════ */
    function renderTopPromoAndTrustBanner() {
      const promoCont = document.getElementById("top-promo-inner");
      if (promoCont && Array.isArray(CONFIG.PROMO_STRIP) && CONFIG.PROMO_STRIP.length > 0) {
        promoCont.innerHTML = CONFIG.PROMO_STRIP.slice(0, 3).map((item) => `
          <div class="promo-item">
            <span>${escapeHTML(item.label || "")}</span>
            ${item.pill ? `<span class="promo-pill">${escapeHTML(item.pill)}</span>` : ""}
            ${item.note ? `<span class="promo-note">${escapeHTML(item.note)}</span>` : ""}
          </div>
        `).join("");
      }

      const trustCont = document.getElementById("ct-trust-banner");
      if (trustCont && Array.isArray(CONFIG.TRUST_BANNER) && CONFIG.TRUST_BANNER.length > 0) {
        trustCont.innerHTML = CONFIG.TRUST_BANNER.slice(0, 3).map((item) => `
          <div class="ct-trust-cell">
            <div class="ct-trust-title">${escapeHTML(item.title || "")}</div>
            <div class="ct-trust-sub">${escapeHTML(item.sub || "")}</div>
          </div>
        `).join("");
      }
    }

    function selectSeriesAndScroll(seriesKey, shouldScroll = true) {
      p4State.series = seriesKey || "ALL";
      closeMegaMenu();
      closeMobileDrawer();
      renderStorefrontView();
      if (shouldScroll) {
        document.getElementById("ct-catalog")?.scrollIntoView({ behavior: "smooth", block: "start" });
      }
    }

    function renderSeriesMenus() {
      const availDefs = getAvailableSeriesDefs().filter(def=>def.key==='ALL'||SHOP_UPGRADE_CATALOG.some(item=>CTCatalog.series(item.name)===def.key));const focusedSeries=document.activeElement?.matches('.nav-series-link')?document.activeElement.dataset.series:null;

      // 1. Thanh series ở nav bar
      const navBarCont = document.getElementById("p4-series-pills");
      if (navBarCont) {
        navBarCont.innerHTML = availDefs.map((def) => `
          <button type="button" class="nav-series-link ${p4State.series === def.key ? "active" : ""}" data-series="${escapeHTML(def.key)}" aria-pressed="${p4State.series===def.key}">
            ${escapeHTML(def.key==='ALL'?'Tất cả iPhone':def.key==='OTHER'?'Dòng khác':'iPhone '+def.key)}
          </button>
        `).join("");
        navBarCont.querySelectorAll(".nav-series-link").forEach((btn) => {
          btn.addEventListener("click", () => {
            selectSeriesAndScroll(btn.dataset.series, false);
          });
        });
      }

      if(focusedSeries)navBarCont.querySelector('[data-series="'+focusedSeries+'"]')?.focus({preventScroll:true});
      // 2. Cột phải của Mega-menu
      const megaSeriesCont = document.getElementById("ct-mega-series-list");
      if (megaSeriesCont) {
        megaSeriesCont.innerHTML = availDefs.filter((d) => d.key !== "ALL").map((def) => `
          <button type="button" class="ct-mega-series-btn" data-series="${escapeHTML(def.key)}" role="menuitem">
            <span>${escapeHTML(def.shortLabel)}</span>
            <span>›</span>
          </button>
        `).join("");
        megaSeriesCont.querySelectorAll(".ct-mega-series-btn").forEach((btn) => {
          btn.addEventListener("click", () => {
            selectSeriesAndScroll(btn.dataset.series, true);
          });
        });
      }

      // 3. Ngăn kéo mobile (Drawer)
      const drawerSeriesCont = document.getElementById("ct-drawer-series-list");
      if (drawerSeriesCont) {
        drawerSeriesCont.innerHTML = availDefs.map((def) => `
          <button type="button" class="ct-drawer-link" data-series="${escapeHTML(def.key)}">
            📱 ${escapeHTML(def.shortLabel)}
          </button>
        `).join("");
        drawerSeriesCont.querySelectorAll(".ct-drawer-link").forEach((btn) => {
          btn.addEventListener("click", () => {
            selectSeriesAndScroll(btn.dataset.series, true);
          });
        });
      }

      // 4. Cột 3 Footer & Dải cuối Footer
      const footerColList = document.getElementById("footer-series-col-list");
      if (footerColList) {
        footerColList.innerHTML = availDefs.filter((d) => d.key !== "ALL").map((def) => `
          <li><button type="button" class="footer-series-jump" data-series="${escapeHTML(def.key)}">${escapeHTML(def.shortLabel)}</button></li>
        `).join("");
        footerColList.querySelectorAll(".footer-series-jump").forEach((btn) => {
          btn.addEventListener("click", () => selectSeriesAndScroll(btn.dataset.series, true));
        });
      }

      const footerStrip = document.getElementById("footer-bottom-series-strip");
      if (footerStrip) {
        footerStrip.innerHTML = availDefs.map((def) => `
          <button type="button" class="footer-series-jump" data-series="${escapeHTML(def.key)}">${escapeHTML(def.key==='ALL'?'Tất cả iPhone':def.key==='OTHER'?'Dòng khác':'iPhone '+def.key)}</button>
        `).join("");
        footerStrip.querySelectorAll(".footer-series-jump").forEach((btn) => {
          btn.addEventListener("click", () => selectSeriesAndScroll(btn.dataset.series, true));
        });
      }
    }

    function renderReviewsSection() {
      const revWrap = document.getElementById("sec-reviews-wrap");
      const revGrid = document.getElementById("ct-reviews-grid");
      if (!revWrap || !revGrid) return;
      const rawList = Array.isArray(CONFIG.REVIEWS) ? CONFIG.REVIEWS : [];
      const validReviews = rawList.filter((r) => r && typeof r === "object" && String(r.name || r.ten || "").trim() && String(r.content || r.noiDung || r.text || "").trim());
      if (validReviews.length === 0) {
        revWrap.style.display = "none";
        revGrid.innerHTML = "";
        revGrid.classList.remove("ct-grid-centered");
        return;
      }
      revWrap.style.display = "block";
      revGrid.classList.toggle("ct-grid-centered", validReviews.length < 4);
      revGrid.innerHTML = validReviews.map((r) => {
        const name = String(r.name || r.ten || "").trim();
        const content = String(r.content || r.noiDung || r.text || "").trim();
        const img = String(r.image || r.anh || r.avatar || "").trim();
        const initial = name.charAt(0).toUpperCase() || "K";
        const avatarHtml = img
          ? `<img class="ct-review-avatar" src="${escapeHTML(img)}" alt="${escapeHTML(name)}" loading="lazy" decoding="async" onerror="this.style.display='none'" />`
          : `<span class="ct-review-avatar" aria-hidden="true">${escapeHTML(initial)}</span>`;
        const photoHtml = (r.photo || (img && r.showPhoto))
          ? `<img class="ct-review-photo" src="${escapeHTML(r.photo || img)}" alt="Ảnh đánh giá từ ${escapeHTML(name)}" loading="lazy" decoding="async" onerror="this.style.display='none'" />`
          : "";
        return `
          <article class="ct-review-card">
            <div class="ct-review-header">
              ${avatarHtml}
              <div>
                <div class="ct-review-author">${escapeHTML(name)}</div>
                <div style="font-size:12px;color:var(--gold);">★★★★★ Khách hàng đã giao dịch</div>
              </div>
            </div>
            <p class="ct-review-content">${escapeHTML(content)}</p>
            ${photoHtml}
          </article>
        `;
      }).join("");
    }

    function renderTrackingPrivacyNotice() {
      const noticeEl = document.getElementById("footer-tracking-notice");
      if (!noticeEl) return;
      const hasGa = Boolean(CONFIG.GA_ID && String(CONFIG.GA_ID).trim() !== "");
      const hasPixel = Boolean(CONFIG.META_PIXEL_ID && String(CONFIG.META_PIXEL_ID).trim() !== "");
      noticeEl.style.display = (hasGa || hasPixel) ? "block" : "none";
    }

    function renderNewsAndFooterDynamic() {
      renderReviewsSection();
      renderTrackingPrivacyNotice();
      // B13: Tin tức mới (Ẩn hoàn toàn nếu CONFIG.NEWS rỗng)
      const newsWrap = document.getElementById("sec-tin-tuc-wrap");
      const newsGrid = document.getElementById("ct-news-grid");
      const newsList = Array.isArray(CONFIG.NEWS) ? CONFIG.NEWS.filter((n) => n && n.title) : [];
      if (newsWrap && newsGrid) {
        if (newsList.length === 0) {
          newsWrap.style.display = "none";
          newsGrid.innerHTML = "";
        } else {
          newsWrap.style.display = "block";
          newsGrid.innerHTML = newsList.slice(0, 4).map((item) => `
            <a class="ct-news-card" href="${escapeHTML(item.url || "#sec-tin-tuc")}">
              <div class="ct-news-thumb">
                <img src="${escapeHTML(item.image || "")}" alt="${escapeHTML(item.title)}" width="800" height="450" loading="lazy" decoding="async" onerror="this.style.display='none'" />
              </div>
              <div class="ct-news-body">
                <span class="ct-news-date">${escapeHTML(item.date || "")}</span>
                <h3 class="ct-news-title">${escapeHTML(item.title)}</h3>
                <p class="ct-news-excerpt">${escapeHTML(item.excerpt || "")}</p>
              </div>
            </a>
          `).join("");
        }
      }

      // B14: Branches & Social links
      const branchesEl = document.getElementById("footer-branches-list");
      if (branchesEl) {
        const branches = Array.isArray(CONFIG.BRANCHES) ? CONFIG.BRANCHES.map((b) => String(b || "").trim()).filter(Boolean) : [];
        const fullAddr = String(CONFIG.SHOP_ADDRESS_FULL || "").trim();
        if (branches.length > 0) {
          branchesEl.textContent = branches.join(" | ");
        } else if (fullAddr) {
          branchesEl.textContent = fullAddr;
        } else {
          branchesEl.textContent = "Liên hệ để thống nhất địa điểm và lịch hẹn";
        }
      }

      const socialCont = document.getElementById("footer-social-links");
      if (socialCont) {
        const soc = CONFIG.SOCIAL || {};
        const items = [];
        if (soc.facebook && String(soc.facebook).trim()) {
          items.push(`<a class="ct-social-btn" href="${escapeHTML(soc.facebook.trim())}" target="_blank" rel="noopener noreferrer" aria-label="Facebook"><svg width="15" height="15" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M18 2h-3a5 5 0 0 0-5 5v3H7v4h3v8h4v-8h3l1-4h-4V7a1 1 0 0 1 1-1h3z"/></svg><span>Facebook</span></a>`);
        }
        if (soc.tiktok && String(soc.tiktok).trim()) {
          items.push(`<a class="ct-social-btn" href="${escapeHTML(soc.tiktok.trim())}" target="_blank" rel="noopener noreferrer" aria-label="TikTok"><svg width="15" height="15" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M19.59 6.69a4.83 4.83 0 0 1-3.77-4.25V2h-3.45v13.67a2.89 2.89 0 0 1-5.2 1.74 2.89 2.89 0 0 1 2.31-4.64 2.93 2.93 0 0 1 .88.13V9.4a6.84 6.84 0 0 0-1-.05A6.33 6.33 0 0 0 5 20.1a6.34 6.34 0 0 0 10.86-4.43v-7a8.16 8.16 0 0 0 4.77 1.52v-3.4a4.85 4.85 0 0 1-1-.1z"/></svg><span>TikTok</span></a>`);
        }
        if (soc.youtube && String(soc.youtube).trim()) {
          items.push(`<a class="ct-social-btn" href="${escapeHTML(soc.youtube.trim())}" target="_blank" rel="noopener noreferrer" aria-label="YouTube"><svg width="15" height="15" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M22.54 6.42a2.78 2.78 0 0 0-1.94-2C18.88 4 12 4 12 4s-6.88 0-8.6.46a2.78 2.78 0 0 0-1.94 2A29 29 0 0 0 1 11.75a29 29 0 0 0 .46 5.33A2.78 2.78 0 0 0 3.4 19c1.72.46 8.6.46 8.6.46s6.88 0 8.6-.46a2.78 2.78 0 0 0 1.94-2 29 29 0 0 0 .46-5.25 29 29 0 0 0-.46-5.33zM9.75 15.02l5.75-3.27-5.75-3.27v6.54z"/></svg><span>YouTube</span></a>`);
        }
        if (soc.instagram && String(soc.instagram).trim()) {
          items.push(`<a class="ct-social-btn" href="${escapeHTML(soc.instagram.trim())}" target="_blank" rel="noopener noreferrer" aria-label="Instagram"><svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><rect x="2" y="2" width="20" height="20" rx="5" ry="5"/><path d="M16 11.37A4 4 0 1 1 12.63 8 4 4 0 0 1 16 11.37z"/><line x1="17.5" y1="6.5" x2="17.51" y2="6.5"/></svg><span>Instagram</span></a>`);
        }
        socialCont.innerHTML = items.join("");
      }

      // B11: Mid promo banner text (No 0% unless IS_PARTNER = true)
      const midSubEl = document.getElementById("mid-promo-sub");
      if (midSubEl) {
        const isPartner = Boolean(CONFIG.TECHCOMBANK_INSTALLMENT && CONFIG.TECHCOMBANK_INSTALLMENT.IS_PARTNER);
        midSubEl.textContent = isPartner
          ? "Trợ giá lên đời +300.000đ • Giao tận nơi TP.HCM • Trả góp 0% lãi suất thẻ Techcombank"
          : "Tư vấn trực tiếp • Định giá tham khảo • Kiểm tra chiếc thực tế";
      }
    }

    function renderWizardNavigation() {
      const step5Next = document.getElementById("btn-step5-next");
      step5Next.dataset.next = state.tradeId === "trade_up" ? "6" : "7";
      step5Next.textContent = state.tradeId === "trade_up" ? "Tiếp tục: Chọn máy lên đời →" : "Xem Phiếu Định Giá →";

      const pillsCont = document.getElementById("step-pills");
      pillsCont.innerHTML = "";
      const labels = state.tradeId === "trade_up"
        ? [{ s: 1, t: "B1 Máy" }, { s: 2, t: "B2 Pin" }, { s: 3, t: "B3 Vỏ" }, { s: 4, t: "B4 Test" }, { s: 5, t: "B5 GD" }, { s: 6, t: "B6 Đổi" }, { s: 7, t: "Phiếu" }]
        : [{ s: 1, t: "B1 Máy" }, { s: 2, t: "B2 Pin" }, { s: 3, t: "B3 Vỏ" }, { s: 4, t: "B4 Test" }, { s: 5, t: "B5 GD" }, { s: 7, t: "Phiếu" }];

      labels.forEach((item) => {
        const b = document.createElement("button");
        b.type = "button";
        b.className = "step-pill" + (state.currentStep === item.s ? " active" : item.s < state.currentStep ? " done" : "");
        b.textContent = item.t;
        b.setAttribute("aria-current", state.currentStep === item.s ? "step" : "false");
        b.setAttribute("aria-label", "Bước " + item.s + ": " + item.t.replace(/^B\d+ /, ""));
        const sharedReadOnly=!!state.sharedTicketCode && !state.storageReviewBlocked &&
          STORAGE_LIST.includes(state.storage) &&
          (state.model!=="iPhone 17e" || ["256GB","512GB"].includes(state.storage));
        b.disabled = item.s > 1 && !hasResolvedTradeCapacity() && !(item.s===7 && sharedReadOnly);
        b.addEventListener("click", () => goToStep(item.s));
        pillsCont.appendChild(b);
      });

      const pct = state.showAllSteps ? 100 : Math.min(100, Math.round((labels.findIndex((x) => x.s === state.currentStep) + 1) / labels.length * 100));
      document.getElementById("progress-fill").style.width = pct + "%";
      const progress=document.querySelector(".progress-track");progress.setAttribute("role","progressbar");progress.setAttribute("aria-label","Tiến trình định giá");progress.setAttribute("aria-valuemin","0");progress.setAttribute("aria-valuemax","100");progress.setAttribute("aria-valuenow",String(pct));
      const curLabel = labels.find((x) => x.s === state.currentStep)?.t || "Phiếu";
      document.getElementById("progress-label").textContent = state.showAllSteps ? "Đang hiển thị toàn bộ các bước" : `${curLabel} • Hoàn thành ${pct}%`;
      document.getElementById("btn-toggle-all").textContent = state.showAllSteps ? "Chế độ Từng bước" : "Xem tất cả bước";

      document.querySelectorAll(".wizard-step").forEach((sec) => {
        const stepNum = Number(sec.dataset.step);
        if (stepNum === 6 && state.tradeId !== "trade_up") {
          sec.classList.add("hidden-step");
          return;
        }
        const sharedReadOnly=!!state.sharedTicketCode && !state.storageReviewBlocked &&
          STORAGE_LIST.includes(state.storage) &&
          (state.model!=="iPhone 17e" || ["256GB","512GB"].includes(state.storage));
        if (stepNum === 7 && !hasResolvedTradeCapacity() && !sharedReadOnly) { sec.classList.add("hidden-step"); return; }
        if (state.showAllSteps || stepNum === state.currentStep) sec.classList.remove("hidden-step");
        else sec.classList.add("hidden-step");
      });
    }

    let wizardExpanded = false;

    function setWizardExpanded(expanded, scrollTargetId = "") {
      wizardExpanded = Boolean(expanded);
      const bodyEl = document.getElementById("wizard-expanded-body");
      const boxEl = document.getElementById("wizard-collapsed-box");
      const startBtn = document.getElementById("btn-start-wizard");
      const collapseBtn = document.getElementById("btn-collapse-wizard");
      if (bodyEl) bodyEl.classList.toggle("is-collapsed", !wizardExpanded);
      if (boxEl) boxEl.style.display = wizardExpanded ? "none" : "flex";
      if (startBtn) startBtn.setAttribute("aria-expanded", wizardExpanded ? "true" : "false");
      if (collapseBtn) collapseBtn.style.display = wizardExpanded ? "inline-flex" : "none";
      if (scrollTargetId) {
        document.getElementById(scrollTargetId)?.scrollIntoView({ behavior: window.matchMedia("(prefers-reduced-motion: reduce)").matches ? "auto" : "smooth", block: "start" });
      }
    }

    function openWizard(scrollTargetId = "sec-wizard-dinh-gia") {
      setWizardExpanded(true, scrollTargetId);
    }

    function collapseWizard() {
      setWizardExpanded(false);
    }

    function goToStep(stepNum) {
      if ((stepNum===1 || stepNum===7) && state.sharedTicketCode && !state.storageReviewBlocked &&
          STORAGE_LIST.includes(state.storage) &&
          (state.model!=="iPhone 17e" || ["256GB","512GB"].includes(state.storage))) {
        state.currentStep=stepNum;state.valuationCompleted=false;
        setWizardExpanded(true);renderWizardNavigation();renderStorefrontView();
        return true; // viewing the original shared ticket or returning to choices never saves a draft
      }
      if (stepNum > 1 && !requireResolvedTradeCapacity()) { renderWizardNavigation(); return false; }
      setWizardExpanded(true);
      if (stepNum === 7 && !state.touched) {
        state.currentStep = 1;
        renderWizardNavigation();
        document.getElementById("sec-wizard-dinh-gia")?.scrollIntoView({ behavior: window.matchMedia("(prefers-reduced-motion: reduce)").matches ? "auto" : "smooth", block: "start" });
        showToast("Anh/chị hãy chọn dòng máy trước nhé");
        return;
      }
      state.currentStep = stepNum;
      if (stepNum === 7 && state.touched) {
        state.valuationCompleted = true;
      }
      if (!saveDraft()) return false;
      renderWizardNavigation();
      renderStorefrontView();
      const targetEl = document.getElementById(stepNum === 7 ? "ticket-card" : "sec-wizard-dinh-gia");
      if (targetEl) {targetEl.scrollIntoView({ behavior: window.matchMedia("(prefers-reduced-motion: reduce)").matches ? "auto" : "smooth", block: "start" });const title=document.querySelector(`.wizard-step[data-step="${stepNum}"] .step-title, .wizard-step[data-step="${stepNum}"] .ticket-title`);if(title){title.tabIndex=-1;title.focus({preventScroll:true});}}
    }

    function renderModels() {
      const cont = document.getElementById("model-grid");
      const notFound = document.getElementById("not-found-box");
      cont.innerHTML = "";
      const q = state.searchQuery.trim().toLowerCase();
      const keys = Object.keys(TRADE_IN_DATA).filter((name) => !q || name.toLowerCase().includes(q));

      notFound.style.display = keys.length === 0 ? "block" : "none";
      keys.forEach((name) => {
        const priced = hasAnyPrice(TRADE_IN_DATA[name]);
        const btn = document.createElement("button");
        btn.type = "button";
        btn.className = "model-btn" + (state.model === name ? " active" : "");
        btn.innerHTML = `<span>${escapeHTML(name)}</span>${!priced ? '<span class="model-tag-unpriced">Liên hệ báo giá</span>' : ""}`;
        btn.addEventListener("click", () => {
          selectTradeModel(name);
        });
        cont.appendChild(btn);
      });
      renderWizardAppleShowcase();
    }

    function renderWizardAppleShowcase() {
      const imgEl = document.getElementById("wizard-live-model-img");
      const svgEl = document.getElementById("wizard-live-model-svg");
      const titleEl = document.getElementById("wizard-live-model-title");
      const priceEl = document.getElementById("wizard-live-base-price");
      const colorBarEl = document.getElementById("wizard-color-bar");
      const colorLabelEl = document.getElementById("wizard-selected-color-label");
      const colorPillsEl = document.getElementById("wizard-color-pills");
      if (!imgEl || !titleEl) return;

      const modelName = state.model;
      const info = getModelInfo();
      const baseP = info && info.prices ? info.prices[state.storage] : null;
      const expired = isPriceExpired();
      const colors = getModelColors(modelName);
      let activeColorObj = null;

      if (colors.length > 0) {
        const savedSlug = p4State.selectedColorsByModel[modelName] || state.colorSlug;
        activeColorObj = colors.find((c) => c.slug === savedSlug) || colors[0];
        p4State.selectedColorsByModel[modelName] = activeColorObj.slug;
        state.colorSlug = activeColorObj.slug;
        state.colorName = activeColorObj.short || activeColorObj.name;
      } else {
        state.colorSlug = "";
        state.colorName = "";
      }

      titleEl.textContent = `${modelName} • ${state.storage}${activeColorObj ? " • " + activeColorObj.short : ""}`;
      if (priceEl) {
        if (expired) {
          priceEl.textContent = "Giá đã quá hạn – nhắn Zalo báo giá";
        } else if (baseP !== null && baseP !== undefined) {
          priceEl.textContent = `Giá thu chuẩn: ${formatVND(baseP)}`;
        } else {
          priceEl.textContent = "Giá thu: Liên hệ báo giá Zalo";
        }
      }

      const targetSrc = (activeColorObj && activeColorObj.src) ? activeColorObj.src : getModelImage(modelName);
      if (svgEl) {
        svgEl.innerHTML = buildPhoneSvgIllustration(modelName);
      }
      if (targetSrc) {
        imgEl.style.display = "block";
        if (svgEl) svgEl.style.display = "none";
        imgEl.src = targetSrc;
        imgEl.alt = `${modelName} ${activeColorObj ? activeColorObj.name : ""}`.trim();
      } else {
        imgEl.removeAttribute("src");
        imgEl.style.display = "none";
        if (svgEl) svgEl.style.display = "flex";
      }

      if (colorBarEl && colorPillsEl && colorLabelEl) {
        if (colors.length === 0) {
          colorBarEl.style.display = "none";
          colorPillsEl.innerHTML = "";
        } else {
          colorBarEl.style.display = "flex";
          colorLabelEl.innerHTML = `Màu sắc: <strong style="color:#FFF;">${escapeHTML(activeColorObj.name)}</strong> (${colors.length} màu chuẩn Apple)`;
          colorPillsEl.innerHTML = colors.map((c) => {
            const isAct = activeColorObj && activeColorObj.slug === c.slug;
            return `
              <button type="button" class="wizard-color-pill ${isAct ? "active" : ""}" data-color-slug="${escapeHTML(c.slug)}" role="radio" aria-checked="${isAct ? "true" : "false"}">
                <span class="wizard-color-swatch-circle" style="--dot-bg:${escapeHTML(c.hex)};"></span>
                <span>${escapeHTML(c.short)}</span>
              </button>
            `;
          }).join("");
          colorPillsEl.querySelectorAll(".wizard-color-pill").forEach((pill) => {
            pill.addEventListener("click", () => {
              const cSlug = pill.getAttribute("data-color-slug");
              p4State.selectedColorsByModel[modelName] = cSlug;
              state.colorSlug = cSlug;
              renderWizardAppleShowcase();
              renderTradeInQuickGrid();
              renderTicketAndSticky();
            });
          });
        }
      }
    }

    function renderStorages() {
      const cont = document.getElementById("storage-grid");
      cont.innerHTML = "";
      const info = getModelInfo();
      const prices = info.prices || {};
      const modelHasAnyPrice = hasAnyPrice(info);

      if (state.storageReviewRequired) {
        const warning = document.createElement("p");
        warning.setAttribute("role", "alert");
        warning.textContent = "Bản nháp hoặc liên kết cần xác nhận rõ. Dữ liệu gốc chưa bị chuyển đổi. Chọn dung lượng hợp lệ để lập ước tính mới.";
        cont.appendChild(warning);
      }
      const validStorages = state.model === 'iPhone 17e' ? ['256GB','512GB'] : STORAGE_LIST;
      validStorages.forEach((cap) => {
        const available = state.model === "iPhone 17e" ||
          (modelHasAnyPrice ? (prices[cap] !== null && prices[cap] !== undefined) : true);
        const isPop = info.pop === cap && available;
        const btn = document.createElement("button");
        btn.type = "button";
        btn.className = "storage-btn" + (state.storage === cap && available ? " active" : "");
        btn.disabled = !available;
        btn.innerHTML = `<span>${cap}</span>${!available ? '<span class="storage-na">Không có</span>' : isPop ? '<span class="storage-pop">' + (state.model === 'iPhone 17e' ? 'Mặc định' : 'Phổ biến') + '</span>' : ""}`;
        btn.addEventListener("click", () => {
          if (!available) return;
          selectTradeCapacity(cap);
        });
        cont.appendChild(btn);
      });
    }

    function renderRegions() {
      const cont = document.getElementById("region-grid");
      cont.innerHTML = "";
      const info = getModelInfo();
      REGION_OPTIONS.forEach((reg) => {
        const delta = reg.delta(info);
        const btn = document.createElement("button");
        btn.type = "button";
        btn.className = "option-btn" + (state.regionId === reg.id ? " active" : "");
        const deltaTxt = isPriceExpired() ? "" : formatSigned(delta);
        btn.innerHTML = `<div class="option-left"><span class="radio-circle"></span><span class="option-label">${reg.label}</span></div>${deltaTxt ? `<span class="option-delta ${delta === 0 ? "delta-neutral" : "delta-minus"}">${deltaTxt}</span>` : ""}`;
        btn.addEventListener("click", () => { state.touched = true; state.regionId = reg.id; if (!saveDraft()) return; renderAll(); });
        cont.appendChild(btn);
      });
    }

    function renderEligibility() {
      const cont = document.getElementById("eligibility-options");
      cont.innerHTML = "";
      ELIGIBILITY_OPTIONS.forEach((opt) => {
        const isActive = state.eligibilityId === opt.id;
        const btn = document.createElement("button");
        btn.type = "button";
        btn.className = "option-btn" + (isActive ? (opt.reject ? " reject-active" : " active") : "");
        btn.innerHTML = `<div class="option-left"><span class="radio-circle"></span><span class="option-label">${opt.label}</span></div><span class="option-delta delta-${opt.type}">${opt.badge}</span>`;
        btn.addEventListener("click", () => { state.touched = true; state.eligibilityId = opt.id; if (!saveDraft()) return; renderAll(); });
        cont.appendChild(btn);
      });
    }

    function renderTieredOptions(containerId, options, stateKey) {
      const cont = document.getElementById(containerId);
      cont.innerHTML = "";
      const info = getModelInfo();
      const basePrice = info && info.prices ? info.prices[state.storage] : null;
      options.forEach((opt) => {
        const pct = opt.pct;
        const delta = calcPctDeductionAmount(basePrice, pct);
        const isNullDelta = pct === null || pct === undefined;
        const badgeClass = isNullDelta ? "delta-inspect" : delta === 0 ? "delta-neutral" : "delta-minus";
        const btn = document.createElement("button");
        btn.type = "button";
        btn.className = "option-btn" + (state[stateKey] === opt.id ? " active" : "");
        let deltaTxt = "";
        if (isNullDelta) {
          deltaTxt = "Cần NV kiểm tra thêm";
        } else if (!isPriceExpired()) {
          deltaTxt = pct === 0 ? "+0đ" : (basePrice ? `${formatSigned(delta)} (-${Math.round(pct * 100)}%)` : `-${Math.round(pct * 100)}%`);
        }
        btn.innerHTML = `<div class="option-left"><span class="radio-circle"></span><span class="option-label">${opt.label}</span></div>${deltaTxt ? `<span class="option-delta ${badgeClass}">${deltaTxt}</span>` : ""}`;
        btn.addEventListener("click", () => { state.touched = true; state[stateKey] = opt.id; if (!saveDraft()) return; renderAll(); });
        cont.appendChild(btn);
      });
    }

    function renderSelfChecks(calc) {
      const cont = document.getElementById("self-check-grid");
      cont.innerHTML = "";
      const info = getModelInfo();
      const basePrice = info && info.prices ? info.prices[state.storage] : null;
      const overlapNotes = calc ? calc.overlapNotesByCheckId : {};

      SELF_CHECK_RULES.forEach((rule) => {
        const isFailed = state.failedChecks.includes(rule.id);
        const overlapNote = overlapNotes[rule.id];
        const delta = calcPctDeductionAmount(basePrice, rule.pct);
        const btn = document.createElement("button");
        btn.type = "button";
        btn.className = "check10-btn " + (isFailed ? "fail" : "ok");
        const statusText = isFailed
          ? (overlapNote ? "Đã gộp mức lớn hơn" : (isPriceExpired() ? "Báo lỗi" : `${formatSigned(delta)} (-${Math.round(rule.pct * 100)}%)`))
          : "✓ Đạt";
        btn.innerHTML = `
          <div class="check10-top">
            <span class="check10-name">${escapeHTML(rule.label)}</span>
            <span class="check10-status">${escapeHTML(statusText)}</span>
          </div>
          ${overlapNote ? `<div class="check10-overlap-note">↳ ${escapeHTML(overlapNote)}</div>` : ""}
        `;
        btn.addEventListener("click", () => {
          state.touched = true;
          if (isFailed) state.failedChecks = state.failedChecks.filter((id) => id !== rule.id);
          else state.failedChecks.push(rule.id);
          if (!saveDraft()) return false;
          renderAll();
        });
        cont.appendChild(btn);
      });
    }

    function renderGuide() {
      document.querySelectorAll("#guide-tabs .guide-tab").forEach((tab) => tab.classList.toggle("active", tab.dataset.guide === state.activeGuide));
      const item = GUIDE_CONTENT[state.activeGuide];
      document.getElementById("guide-panel").innerHTML = `<p>${escapeHTML(item.text)}</p>`;
    }

    function compressImageFile(file, callback) {
      const reader = new FileReader();
      reader.onload = (ev) => {
        const img = new Image();
        img.onload = () => {
          const scale = img.width > 960 ? 960 / img.width : 1;
          const c = document.createElement("canvas");
          c.width = Math.round(img.width * scale);
          c.height = Math.round(img.height * scale);
          c.getContext("2d").drawImage(img, 0, 0, c.width, c.height);
          const dataUrl = c.toDataURL("image/jpeg", 0.72);
          callback(dataUrl, Math.round((dataUrl.length * 3) / 4 / 1024));
        };
        img.src = ev.target.result;
      };
      reader.readAsDataURL(file);
    }

    function renderPhotoUploads() {
      const cont = document.getElementById("upload-grid");
      cont.innerHTML = "";
      PHOTO_SLOTS.forEach((slot) => {
        const photo = state.photos[slot.id];
        const box = document.createElement("div");
        box.className = "upload-slot";
        if (photo) {
          box.innerHTML = `<img class="upload-thumb" src="${photo.dataUrl}" alt="${slot.label}" /><small>${slot.label} (${photo.sizeKB} KB)</small><button type="button" class="btn-del-photo">Xóa ảnh</button>`;
          box.querySelector(".btn-del-photo").addEventListener("click", (e) => {
            e.stopPropagation();
            delete state.photos[slot.id];
            renderPhotoUploads();
            renderTicketAndSticky();
          });
        } else {
          box.innerHTML = `<span>📷 ${slot.label}</span><small>Chạm để tải ảnh</small><input type="file" accept="image/*" hidden />`;
          const inp = box.querySelector("input");
          box.addEventListener("click", () => inp.click());
          inp.addEventListener("change", (e) => {
            const file = e.target.files[0];
            if (!file) return;
            compressImageFile(file, (dataUrl, sizeKB) => {
              state.photos[slot.id] = { dataUrl, sizeKB };
              renderPhotoUploads();
              renderTicketAndSticky();
            });
          });
        }
        cont.appendChild(box);
      });
    }

    function renderStaticOptions(containerId, options, stateKey) {
      const cont = document.getElementById(containerId);
      cont.innerHTML = "";
      options.forEach((opt) => {
        const btn = document.createElement("button");
        btn.type = "button";
        btn.className = "option-btn" + (state[stateKey] === opt.id ? " active" : "");
        btn.innerHTML = `<div class="option-left"><span class="radio-circle"></span><span class="option-label">${opt.label}</span></div><span class="option-delta delta-${opt.type}">${opt.badge}</span>`;
        btn.addEventListener("click", () => { state.touched = true; state[stateKey] = opt.id; if (!saveDraft()) return; renderAll(); });
        cont.appendChild(btn);
      });
    }

    function renderChannels() {
      const cont = document.getElementById("channel-grid");
      cont.innerHTML = "";
      CHANNEL_OPTIONS.forEach((ch) => {
        const btn = document.createElement("button");
        btn.type = "button";
        btn.className = "model-btn" + (state.channel === ch ? " active" : "");
        btn.textContent = ch;
        btn.addEventListener("click", () => { state.channel = ch; if (!saveDraft()) return; renderChannels(); renderTicketAndSticky(); });
        cont.appendChild(btn);
      });
    }

    function renderUpgradeStep(calc) {
      const expired = isPriceExpired();
      const sel = document.getElementById("upgrade-select");
      sel.innerHTML = "";
      SHOP_UPGRADE_CATALOG.forEach((item) => {
        const opt = document.createElement("option");
        opt.value = item.id;
        const priceLabel = (!expired && item.available !== false && typeof item.price === "number")
          ? formatVND(item.price)
          : "Liên hệ báo giá";
        opt.textContent = `${item.name} — ${priceLabel}`;
        if (item.id === state.upgradeId) opt.selected = true;
        sel.appendChild(opt);
      });

      const list = document.getElementById("smart-upgrade-list");
      list.innerHTML = "";
      const _sameModel = (u) => typeof u.name === "string" && u.name.startsWith(state.model + " ") && /^\d+\s?(GB|TB)/i.test(u.name.slice(state.model.length + 1));
      const availItems = SHOP_UPGRADE_CATALOG.filter((u) => u.available !== false && typeof u.price === "number" && !_sameModel(u));
      const suggested = (!expired ? availItems.filter((u) => u.price > calc.finalMax) : []).slice(0, 3);
      const displayList = suggested.length ? suggested : (availItems.length ? availItems.slice(0, 3) : SHOP_UPGRADE_CATALOG.slice(0, 3));
      displayList.forEach((item) => {
        const hasPrice = !expired && item.available !== false && typeof item.price === "number";
        const diffMin = hasPrice ? Math.max(0, item.price - calc.finalMax) : 0;
        const card = document.createElement("div");
        card.className = "smart-card" + (state.upgradeId === item.id ? " active" : "");
        card.innerHTML = `
          <div class="smart-card-left"><strong>${escapeHTML(item.name)}</strong><small>${escapeHTML(item.cond || "Sẵn hàng")} • ${escapeHTML(item.tag || "")}</small></div>
          <div class="smart-card-right">${hasPrice ? `${formatVND(item.price)}<br /><small style="color:var(--success);">Bù từ ${formatVND(diffMin)}</small>` : `<span style="color:var(--gold-light);">Liên hệ báo giá</span>`}</div>
        `;
        card.addEventListener("click", () => { state.touched = true; state.upgradeId = item.id; if (!saveDraft()) return; renderAll(); });
        list.appendChild(card);
      });
    }

    function renderTicketAndSticky() {
      const calc = getCalculation();

      document.getElementById("ticket-code").textContent = state.ticketCode;
      document.getElementById("ref-code-lbl").textContent = "REF-" + state.ticketCode;
      document.getElementById("ticket-device-summary").textContent = `${state.model}${state.colorName ? " (" + state.colorName + ")" : ""} • ${state.storage} • ${calc.reg.id.toUpperCase()} • Kênh: ${state.channel}`;
      const codEl = document.getElementById("cod-guide");
      if (codEl) {
        codEl.style.display = state.deliveryId === "cod" ? "block" : "none";
        const receiveNote = getRemoteReceiveNoteDisplay();
        codEl.innerHTML = `📦 <strong>Đề nghị tư vấn giao xa — chưa chốt phí:</strong><br />${escapeHTML(receiveNote)}<br />Liên hệ shop để thống nhất cách gửi và nhận máy, phí, kiểm tra thực tế và thời điểm thanh toán trước khi thực hiện. Phiếu này chưa xác nhận giao nhận hoặc chi trả.`;
      }
      const keepNoteEl = document.getElementById("keep-price-note");
      if (keepNoteEl) {
        keepNoteEl.innerHTML = `📌 <strong>Lưu ý:</strong> Mức giá trên là giá dự kiến khi máy đúng mô tả. Shop cần kiểm tra thực tế và xác nhận báo giá riêng. Cách giao nhận, phí và thời điểm thanh toán cần được hai bên thống nhất; các khoản điều chỉnh sẽ được giải thích trước khi chốt.`;
      }

      const expired = isPriceExpired();
      const stickyBar = document.getElementById("sticky-live-bar");
      if (stickyBar) {
        stickyBar.style.display = state.touched ? "flex" : "none";
      }
      document.body.classList.toggle("has-sticky-bar", Boolean(state.touched));
      const stickyVal = document.getElementById("sticky-val");
      const stickySub = document.getElementById("sticky-sub");
      if (calc.isRejected) {
        stickySub.textContent = "Trạng thái máy";
        stickyVal.textContent = "Từ chối thu mua";
      } else if (expired) {
        stickySub.textContent = `${state.model} ${state.storage}`;
        stickyVal.textContent = "Giá đã quá hạn – liên hệ Zalo để báo giá hôm nay";
      } else if (calc.isUnpriced) {
        stickySub.textContent = `${state.model} ${state.storage}`;
        stickyVal.textContent = "Liên hệ báo giá";
      } else if (calc.belowFloor) {
        stickySub.textContent = `${state.model} ${state.storage}`;
        stickyVal.textContent = BELOW_FLOOR_TEXT;
      } else {
        stickySub.textContent = `${state.model} ${state.storage} • Dự kiến`;
        stickyVal.textContent = `${formatVND(calc.finalMin)} – ${formatVND(calc.finalMax)}${calc.requiresStaffInspection ? " (Cần NV kiểm tra thêm)" : ""}`;
      }

      const countdownBar = document.getElementById("countdown-bar");
      if (countdownBar) {
        countdownBar.style.display = (expired || calc.isRejected || calc.isUnpriced || calc.belowFloor) ? "none" : "flex";
      }

      const ticketCard = document.getElementById("ticket-card");
      const priceArea = document.getElementById("price-area");
      const unpricedBanner = document.getElementById("unpriced-banner");
      const rejectBanner = document.getElementById("reject-banner");
      const inspectBanner = document.getElementById("inspect-banner");
      const topupBox = document.getElementById("topup-box");
      const breakdownBox = document.getElementById("breakdown-box");

      if (calc.isRejected) {
        ticketCard.classList.add("rejected");
        priceArea.style.display = "none";
        unpricedBanner.style.display = "none";
        inspectBanner.style.display = "none";
        rejectBanner.style.display = "block";
        topupBox.style.display = "none";
        breakdownBox.style.display = "none";
        return;
      }
      ticketCard.classList.remove("rejected");
      rejectBanner.style.display = "none";

      if (expired) {
        priceArea.style.display = "block";
        unpricedBanner.style.display = "none";
        inspectBanner.style.display = "none";
        topupBox.style.display = "none";
        breakdownBox.style.display = "none";
        document.getElementById("ticket-price-range").textContent = "Giá đã quá hạn – liên hệ Zalo để báo giá hôm nay";
        document.getElementById("price-final-note").textContent = "Anh/chị vẫn có thể bấm Sao chép hoặc Lưu ảnh bên dưới để gửi thông tin tình trạng máy sang Zalo 0000 000 000.";
        renderUpgradeStep(calc);
        renderPrintContractSheet(calc);
        return;
      }

      if (calc.isUnpriced) {
        priceArea.style.display = "none";
        unpricedBanner.style.display = "block";
        inspectBanner.style.display = "none";
        topupBox.style.display = "none";
        breakdownBox.style.display = "none";
        return;
      }

      if (calc.belowFloor) {
        priceArea.style.display = "block";
        unpricedBanner.style.display = "none";
        inspectBanner.style.display = "none";
        topupBox.style.display = "none";
        breakdownBox.style.display = "none";
        document.getElementById("ticket-price-range").textContent = BELOW_FLOOR_TEXT;
        document.getElementById("price-final-note").textContent = "Máy có nhiều hạng mục khấu trừ vượt ngưỡng định giá tự động. Kỹ thuật viên sẽ kiểm tra thực tế và báo mức giá thu tốt nhất qua Zalo 0000 000 000.";
        renderUpgradeStep(calc);
        renderPrintContractSheet(calc);
        return;
      }

      priceArea.style.display = "block";
      unpricedBanner.style.display = "none";
      breakdownBox.style.display = "block";
      document.getElementById("ticket-price-range").textContent = `${formatVND(calc.finalMin)} – ${formatVND(calc.finalMax)}`;
      const maxCapPct = Math.round(Number(CONFIG.DEDUCTION_RATES?.MAX_TOTAL_DEDUCTION_PCT ?? 0.60) * 100);
      document.getElementById("price-final-note").textContent = `Khoản trừ tình trạng đang áp dụng: ${formatVND(calc.cappedTotalDeductionAbs)}. Các mục trùng ảnh hưởng được xử lý theo quy tắc; tổng khoản trừ tình trạng không vượt quá ${maxCapPct}% giá cơ sở. Đây là giá dự kiến, cần shop kiểm tra thực tế trước khi chốt.`;

      if (calc.requiresStaffInspection) {
        inspectBanner.style.display = "block";
        inspectBanner.innerHTML = `⚠️ <strong>CẦN NHÂN VIÊN KIỂM TRA THÊM:</strong> Khoảng giá trên chưa trừ mục <em>"${escapeHTML(calc.staffInspectionItems.join(", "))}"</em> do chưa có mức trừ cố định. Kỹ thuật viên sẽ kiểm tra thực tế và báo mức trừ minh bạch.`;
      } else {
        inspectBanner.style.display = "none";
      }

      if (state.tradeId === "trade_up" && calc.upgradeItem && calc.upgradeItem.available !== false && typeof calc.upgradeItem.price === "number") {
        topupBox.style.display = "block";
        const lbl = document.getElementById("topup-label"), amt = document.getElementById("topup-amount");
        if (calc.diffMin >= 0) {
          lbl.textContent = `Số tiền dự kiến cần bù thêm để lên đời ${calc.upgradeItem.name}:`;
          amt.textContent = `${formatVND(calc.diffMin)} – ${formatVND(calc.diffMax)}`;
        } else if (calc.diffMax <= 0) {
          lbl.textContent = `Số tiền Shop hoàn lại (tiền thừa) khi đổi sang ${calc.upgradeItem.name}:`;
          amt.textContent = `${formatVND(Math.abs(calc.diffMax))} – ${formatVND(Math.abs(calc.diffMin))}`;
        } else {
          lbl.textContent = `Đổi sang ${calc.upgradeItem.name} (Đổi ngang):`;
          amt.textContent = `Đổi ngang (Chênh lệch trong biên độ ±${formatVND(CONFIG.SPREAD)})`;
        }
      } else {
        topupBox.style.display = "none";
      }

      const rows = [
        { label: `Giá thu chuẩn (Nhóm ${calc.tier}):`, val: formatVND(calc.basePrice) },
        { label: "Bản máy:", val: formatSigned(calc.regDelta) },
        { label: "Pin:", val: formatSigned(calc.batDelta) },
        { label: "Ngoại hình:", val: formatSigned(calc.appDelta) },
        { label: "Linh kiện:", val: formatSigned(calc.partDelta) },
        { label: `Tự kiểm tra (${10 - state.failedChecks.length}/10):`, val: formatSigned(calc.selfCheckDelta) },
        { label: "Trợ giá lên đời:", val: calc.trade.delta > 0 ? `+${formatVND(calc.trade.delta)}` : "+0đ" },
        { label: "Giao dịch:", val: calc.delivery.label },
        { label: "Ảnh đính kèm:", val: `${Object.keys(state.photos).length}/4 ảnh` }
      ];
      if (calc.requiresStaffInspection) {
        rows.push({ label: "Lưu ý kiểm tra:", val: "Cần NV kiểm tra thêm" });
      }
      if (state.customerName.trim()) rows.push({ label: "Khách hàng:", val: state.customerName.trim() });
      if (state.customerPhone.trim()) rows.push({ label: "SĐT:", val: state.customerPhone.trim() });
      if (state.customerImei.trim()) rows.push({ label: "IMEI/Serial:", val: state.customerImei.trim() });
      if (state.note.trim()) rows.push({ label: "Ghi chú:", val: state.note.trim() });

      breakdownBox.innerHTML = rows.map((r) => `<div class="breakdown-row"><span>${r.label}</span><strong>${escapeHTML(r.val)}</strong></div>`).join("");
      renderUpgradeStep(calc);
      renderPrintContractSheet(calc);
    }

    function updateCountdown() {
  const bar=document.getElementById('countdown-bar'),txt=document.getElementById('countdown-text'),btn=document.getElementById('btn-renew-24h');
  if(btn)btn.style.display='none'; if(!bar||!txt)return;bar.style.display='flex';
  txt.textContent=isPriceExpired()?'Bảng giá đã hết hạn hoặc không hợp lệ. Liên hệ để kiểm tra giá mới.':'Phiếu tham khảo, chưa giữ giá hoặc giữ máy. Shop kiểm tra thực tế trước khi xác nhận.';
}

    function getSimSpecByStockRegion(seriesStr) {
      const reg = String(CONFIG.STOCK_REGION || "").trim().toUpperCase();
      const seriesNum = Number(seriesStr) || 0;
      if (reg === "VN/A") {
        return "Bản chính hãng VN/A • 1 Nano SIM + 1 eSIM (Quốc tế trọn đời)";
      }
      if (reg === "LL/A") {
        return seriesNum >= 14
          ? "Bản Mỹ LL/A • 2 eSIM kép (Không khay SIM vật lý • Quốc tế trọn đời)"
          : "Bản Mỹ LL/A • 1 Nano SIM + 1 eSIM (Quốc tế trọn đời)";
      }
      if (reg) {
        return `Bản quốc tế (${reg}) • 1 Nano SIM + 1 eSIM`;
      }
      return "Bản máy: shop báo rõ khi tư vấn";
    }

    function isNewProductItem(item) {
      if (!item) return false;
      if (item.group === "new" || item.group === "used") {
        return item.group === "new";
      }
      return /nguyên seal|\(new\)|new\/seal|mới 100%/i.test(`${item.name || ""} ${item.cond || ""} ${item.tag || ""}`);
    }

    function getProductSpec(sku, item) {
      const base = STORE_TECH_SPECS[sku];
      const resolvedItem = item || SHOP_UPGRADE_CATALOG.find((x) => x.id === sku) || null;
      const m = (resolvedItem && resolvedItem.name ? resolvedItem.name : "").match(/iPhone\s+(\d+)/i);
      const cap = (resolvedItem && resolvedItem.name ? resolvedItem.name : "").match(/(64GB|128GB|256GB|512GB|1TB)/i);
      const series = base ? base.series : (m ? m[1] : "ALL");
      const isNew = isNewProductItem(resolvedItem);
      return {
        series,
        storage: base ? base.storage : (cap ? cap[1].toUpperCase() : "256GB"),
        screen: base ? base.screen : "Super Retina XDR OLED 120Hz",
        chip: base ? base.chip : "Apple Silicon Bionic/Pro",
        camera: base ? base.camera : "Hệ thống Camera Pro chống rung quang học",
        sim: getSimSpecByStockRegion(series),
        port: base ? base.port : "USB-C / Lightning chuẩn Apple",
        warranty: isNew ? CONFIG.WARRANTY_TEXT_NEW : CONFIG.WARRANTY_TEXT
      };
    }

    function restoreStoreFiltersFromUrl(searchStr = window.location.search) {
      Object.assign(p4State,CTCatalog.fromQuery(searchStr));ctSyncFilterFields();
    }
    function syncStoreFiltersToUrl(searchStr = window.location.search) {
      const query=CTCatalog.toQuery(p4State),fullParams=new URLSearchParams(searchStr);
      CTCatalog.keys.forEach(k=>fullParams.delete(k==='searchQuery'?'q':k==='priceRange'?'price':k));
      new URLSearchParams(query).forEach((v,k)=>fullParams.set(k,v));
      const preview=document.getElementById('p4-url-preview');if(preview)preview.textContent=query?'?'+query:'';
      try{window.history.replaceState(null,'',window.location.pathname+(fullParams.size?'?'+fullParams.toString():'')+window.location.hash);}catch(e){/* Opaque local previews cannot change their URL. */}
    }
    function getFilteredStoreCatalog() {
      return CTCatalog.select(SHOP_UPGRADE_CATALOG,p4State,{expired:isPriceExpired(),verifiedUnits:ctVerifiedUnits});
    }

    function getStoreTradeInDisplay(item, calc) {
      const expired = isPriceExpired();
      const itemAvail = !expired && item && item.available !== false && typeof item.price === "number";
      if (!itemAvail) {
        return {
          mode: "ITEM_UNPRICED",
          cardHtml: "Liên hệ báo giá",
          compareCellHtml: `<td style="color:var(--gold-light);font-weight:700;">Liên hệ báo giá</td>`,
          detailLabel: "Thu cũ đổi mới:",
          detailText: "Liên hệ báo giá",
          diffMin: null,
          diffMax: null
        };
      }
      const itemPrice = item.price;
      if (!state.touched || !state.valuationCompleted) {
        return {
          mode: "NOT_VALUATED",
          cardHtml: "🔄 Thu cũ đổi mới – <strong>có trợ giá lên đời</strong>",
          compareCellHtml: "",
          detailLabel: "Thu cũ đổi mới:",
          detailText: "Hãy định giá máy cũ ở khung Định giá để xem tiền bù",
          diffMin: null,
          diffMax: null
        };
      }
      if (calc.isRejected) {
        return {
          mode: "REJECTED",
          cardHtml: "Không tính tiền bù (Máy cũ thuộc diện từ chối thu mua)",
          compareCellHtml: `<td style="color:var(--danger);">Máy cũ thuộc diện từ chối thu mua</td>`,
          detailLabel: `Áp dụng Phiếu Thu Cũ ${state.ticketCode} (${state.model} ${state.storage}):`,
          detailText: "Không hiển thị tiền bù (Máy cũ thuộc diện từ chối thu mua)",
          diffMin: null,
          diffMax: null
        };
      }
      if (calc.isUnpriced) {
        return {
          mode: "UNPRICED",
          cardHtml: `Không tính tiền bù (${escapeHTML(state.model)} chưa có giá tự động – Liên hệ báo giá)`,
          compareCellHtml: `<td style="color:var(--warning);">Máy cũ chưa có giá tự động (Liên hệ báo giá)</td>`,
          detailLabel: `Áp dụng Phiếu Thu Cũ ${state.ticketCode} (${state.model} ${state.storage}):`,
          detailText: "Không hiển thị tiền bù (Dòng máy cũ chưa có giá niêm yết tự động)",
          diffMin: null,
          diffMax: null
        };
      }
      if (calc.belowFloor) {
        return {
          mode: "BELOW_FLOOR",
          cardHtml: escapeHTML(BELOW_FLOOR_TEXT),
          compareCellHtml: `<td style="color:var(--warning);">${escapeHTML(BELOW_FLOOR_TEXT)}</td>`,
          detailLabel: `Áp dụng Phiếu Thu Cũ ${state.ticketCode} (${state.model} ${state.storage}):`,
          detailText: BELOW_FLOOR_TEXT,
          diffMin: null,
          diffMax: null
        };
      }
      if (state.tradeId === "sell_cash") {
        return {
          mode: "SELL_CASH",
          cardHtml: "Không tính tiền bù (Đang chọn hình thức Bán đứt ở Bước 5)",
          compareCellHtml: `<td style="color:var(--text-muted);">Đang chọn hình thức Bán đứt (không tính tiền bù)</td>`,
          detailLabel: `Áp dụng Phiếu Thu Cũ ${state.ticketCode} (${state.model} ${state.storage}):`,
          detailText: "Không hiển thị tiền bù (Đang chọn hình thức Bán đứt)",
          diffMin: null,
          diffMax: null
        };
      }
      const dMin = itemPrice - calc.finalMax;
      const dMax = itemPrice - calc.finalMin;
      if (dMin >= 0) {
        return {
          mode: "TOPUP",
          cardHtml: `🔄 Thu cũ <strong>${escapeHTML(state.model)}</strong> bù dự kiến: <strong>${formatVND(dMin)} – ${formatVND(dMax)}</strong>`,
          compareCellHtml: `<td style="color:var(--success);font-weight:800;">Bù ${formatVND(dMin)} – ${formatVND(dMax)}</td>`,
          detailLabel: `Áp dụng Phiếu Thu Cũ ${state.ticketCode} (${state.model} ${state.storage}):`,
          detailText: `Khách chỉ cần bù: ${formatVND(dMin)} – ${formatVND(dMax)}`,
          diffMin: dMin,
          diffMax: dMax
        };
      }
      if (dMax <= 0) {
        const refMin = Math.abs(dMax);
        const refMax = Math.abs(dMin);
        return {
          mode: "REFUND",
          cardHtml: `💸 Thu cũ <strong>${escapeHTML(state.model)}</strong>: <strong>Shop hoàn lại ${formatVND(refMin)} – ${formatVND(refMax)}</strong>`,
          compareCellHtml: `<td style="color:var(--gold-light);font-weight:800;">Shop hoàn lại ${formatVND(refMin)} – ${formatVND(refMax)}</td>`,
          detailLabel: `Áp dụng Phiếu Thu Cũ ${state.ticketCode} (${state.model} ${state.storage}):`,
          detailText: `Shop hoàn lại: ${formatVND(refMin)} – ${formatVND(refMax)}`,
          diffMin: dMin,
          diffMax: dMax
        };
      }
      return {
        mode: "EVEN",
        cardHtml: `⚖️ Thu cũ <strong>${escapeHTML(state.model)}</strong>: <strong>Đổi ngang (±${formatVND(CONFIG.SPREAD)})</strong>`,
        compareCellHtml: `<td>Đổi ngang (±${formatVND(CONFIG.SPREAD)})</td>`,
        detailLabel: `Áp dụng Phiếu Thu Cũ ${state.ticketCode} (${state.model} ${state.storage}):`,
        detailText: `Đổi ngang (Chênh lệch trong biên độ ±${formatVND(CONFIG.SPREAD)})`,
        diffMin: dMin,
        diffMax: dMax
      };
    }

    let showAllTradeInCards = false;

    function buildPhoneSvgIllustration(modelTitle) {
      const t = String(modelTitle || "").toUpperCase();
      let backColor = "#374151", frameColor = "#9CA3AF", screenGrad1 = "#1E3A8A", screenGrad2 = "#93C5FD";
      if (t.includes("17 PRO")) {
        backColor = "#EA580C"; frameColor = "#FDBA74"; screenGrad1 = "#431407"; screenGrad2 = "#FB923C";
      } else if (t.includes("AIR")) {
        backColor = "#E0F2FE"; frameColor = "#38BDF8"; screenGrad1 = "#082F49"; screenGrad2 = "#7DD3FC";
      } else if (t.includes("17")) {
        backColor = "#E0F2FE"; frameColor = "#7DD3FC"; screenGrad1 = "#0C4A6E"; screenGrad2 = "#38BDF8";
      } else if (t.includes("13 MINI")) {
        backColor = "#F5F0E6"; frameColor = "#D6CFC2"; screenGrad1 = "#1E293B"; screenGrad2 = "#94A3B8";
      } else if (t.includes("12 MINI")) {
        backColor = "#1E3A8A"; frameColor = "#60A5FA"; screenGrad1 = "#0F172A"; screenGrad2 = "#3B82F6";
      } else if (t.includes("SE")) {
        backColor = "#1F2937"; frameColor = "#6B7280"; screenGrad1 = "#111827"; screenGrad2 = "#EF4444";
      } else if (t.includes("16 PRO")) {
        backColor = "#D6C4B0"; frameColor = "#A89078"; screenGrad1 = "#292524"; screenGrad2 = "#D6C4B0";
      } else if (t.includes("16")) {
        backColor = "#C7D2FE"; frameColor = "#818CF8"; screenGrad1 = "#1E1B4B"; screenGrad2 = "#818CF8";
      } else if (t.includes("15 PRO")) {
        backColor = "#A8A29E"; frameColor = "#78716C"; screenGrad1 = "#1C1917"; screenGrad2 = "#78716C";
      } else if (t.includes("15")) {
        backColor = "#DCFCE7"; frameColor = "#86EFAC"; screenGrad1 = "#14532D"; screenGrad2 = "#4ADE80";
      } else if (t.includes("14 PRO")) {
        backColor = "#4C1D95"; frameColor = "#A78BFA"; screenGrad1 = "#2E1065"; screenGrad2 = "#C4B5FD";
      } else if (t.includes("13 PRO")) {
        backColor = "#93C5FD"; frameColor = "#60A5FA"; screenGrad1 = "#1E3A8A"; screenGrad2 = "#60A5FA";
      }
      const isTriple = t.includes("PRO");
      const isWideBar = t.includes("17 PRO");
      return `
        <svg width="116" height="136" viewBox="0 0 116 136" fill="none" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
          <rect x="48" y="10" width="56" height="116" rx="11" fill="#111827" stroke="${frameColor}" stroke-width="2"/>
          <rect x="51" y="13" width="50" height="110" rx="9" fill="${screenGrad1}"/>
          <circle cx="76" cy="58" r="22" fill="${screenGrad2}" fill-opacity="0.35"/>
          <rect x="68" y="16" width="16" height="4.5" rx="2.2" fill="#000000"/>
          <rect x="12" y="10" width="58" height="116" rx="11" fill="${backColor}" stroke="${frameColor}" stroke-width="2"/>
          <rect x="16" y="14" width="28" height="28" rx="7" fill="${backColor}" stroke="rgba(0,0,0,0.28)" stroke-width="1.5"/>
          ${isWideBar ? `<rect x="16" y="14" width="50" height="28" rx="7" fill="${backColor}" stroke="rgba(0,0,0,0.32)" stroke-width="1.5"/>` : ""}
          <circle cx="23" cy="21" r="5" fill="#111827" stroke="${frameColor}" stroke-width="1.2"/>
          <circle cx="23" cy="34" r="5" fill="#111827" stroke="${frameColor}" stroke-width="1.2"/>
          ${isTriple ? `<circle cx="35" cy="27.5" r="5" fill="#111827" stroke="${frameColor}" stroke-width="1.2"/>` : ""}
          <circle cx="${isWideBar ? "59" : "35"}" cy="20" r="2.2" fill="#FEF08A"/>
          <circle cx="41" cy="68" r="4.5" fill="rgba(255,255,255,0.45)"/>
        </svg>
      `;
    }

    function buildProductCardHtml(item, calc, expired, isNewSection = false) {
      const isCompared=p4State.compareSkus.includes(item.id),priced=CTCatalog.validPrice(item,expired);
      const colors=getModelColors(extractBaseModelFromProductName(item.name)),def=matchColorOptionByText(colors,item.color),active=colors.find(c=>c.slug===p4State.selectedColorsBySku[item.id])||def;
      let src=active&&def&&active.slug!==def.slug?active.src:getProductImage(item.id)||(active?active.src:'');
      if(src&&failedImageUrls.has(new URL(src,document.baseURI).href))src='';
      const swatches=colors.map(c=>`<button type="button" class="ct-color-dot p4-card-color-dot ${active&&active.slug===c.slug?'active':''}" data-sku="${escapeHTML(item.id)}" data-color-slug="${escapeHTML(c.slug)}" data-color-src="${escapeHTML(c.src)}" data-color-name="${escapeHTML(c.short)}" aria-label="Xem màu minh họa ${escapeHTML(c.name)}" title="Ảnh minh họa ${escapeHTML(c.name)}" style="--dot-bg:${escapeHTML(c.hex)}"></button>`).join('');
      const title=item.name.replace(/\s*\([^)]*\)/g,''),capacity=CTCatalog.storage(item.name);
      const realMatches=p4State.stock==='VERIFIED'?CTCatalog.matchingUnits(item,p4State,{verifiedUnits:ctVerifiedUnits}):[];
      const fact=realMatches.length?'Chiếc xác minh: '+realMatches[0].color+' · '+(realMatches[0].batteryVerified===false?'Pin cần kiểm tra':realMatches[0].battery||'Pin cần kiểm tra'):'Màu mẫu: '+(item.color||'Liên hệ');
      const detailSuffix=realMatches.length?'?unitId='+encodeURIComponent(realMatches[0].id):'';
      return `<article class="ct-card product-card" data-catalog-id="${escapeHTML(item.id)}"><div class="ct-thumb-box ratio-1-1"><span class="ct-photo-label">Ảnh minh họa</span><button type="button" class="rc3a-compare p4-btn-toggle-compare" data-sku="${escapeHTML(item.id)}" aria-pressed="${isCompared}" aria-label="${isCompared?'Bỏ so sánh':'So sánh'} ${escapeHTML(title)}" title="${isCompared?'Bỏ so sánh':'So sánh máy'}">${isCompared?'✓':'＋'}</button><img class="ct-thumb-img" ${src?`src="${escapeHTML(src)}"`:'style="display:none"'} alt="${escapeHTML(item.name)} — ảnh minh họa" width="800" height="800" loading="lazy" decoding="async"><div class="ct-svg-fallback" style="display:${src?'none':'flex'}">${buildPhoneSvgIllustration(item.name)}</div></div><div class="ct-card-body"><div class="rc3a-card-meta"><span class="ct-card-kind">${isNewProductItem(item)?'Máy mới':'Đã qua sử dụng'}</span><span class="rc3a-storage">${escapeHTML(capacity)}</span></div><h3 class="ct-card-title p-title"><a href="may/${encodeURIComponent(item.id)}.html${detailSuffix}">${escapeHTML(title)}</a></h3><p class="ct-card-summary" title="${escapeHTML(fact)}">${escapeHTML(fact)}</p><div class="ct-price-row"><span class="p-price-main ${priced?'ct-price-regular':'ct-price-contact'}">${priced?formatVND(item.price):'Liên hệ báo giá'}</span></div><details class="ct-card-colors"><summary>Xem màu minh họa</summary><div class="ct-color-swatches">${swatches}</div><span class="ct-color-active-label">Đang xem: <strong>${escapeHTML(active?active.short:item.color||'')}</strong></span></details><div class="ct-card-actions"><button type="button" class="btn-next p4-btn-view-detail" data-sku="${escapeHTML(item.id)}">Xem chi tiết</button><a class="rc3a-card-chat" href="${escapeHTML(CT_PUBLIC.zaloUrl)}" target="_blank" rel="noopener noreferrer" aria-label="Tư vấn Zalo về ${escapeHTML(title)}">Tư vấn Zalo ↗</a></div></div></article>`;
    }

    function bindProductCardEvents(containerEl) {
      if (!containerEl) return;
      containerEl.querySelectorAll(".p4-card-color-dot").forEach((dot) => {
        dot.addEventListener("click", (e) => {
          e.stopPropagation();
          const sku = dot.getAttribute("data-sku");
          const cSlug = dot.getAttribute("data-color-slug");
          const cSrc = dot.getAttribute("data-color-src");
          const cName = dot.getAttribute("data-color-name");
          if (!sku || !cSlug) return;
          p4State.selectedColorsBySku[sku] = cSlug;
          const card = dot.closest(".ct-card");
          if (card) {
            const img = card.querySelector(".ct-thumb-img");
            const fallback = card.querySelector(".ct-svg-fallback");
            if (img && cSrc) {
              const failed = failedImageUrls.has(new URL(cSrc, document.baseURI).href);
              if (failed) {
                img.removeAttribute("src");
                img.style.display = "none";
                if (fallback) fallback.style.display = "flex";
              } else {
                img.style.display = "block";
                img.src = cSrc;
                if (fallback) fallback.style.display = "none";
              }
            }
            card.querySelectorAll(".p4-card-color-dot").forEach((d) => {
              d.classList.toggle("active", d.getAttribute("data-color-slug") === cSlug);
            });
            const lbl = card.querySelector(".ct-color-active-label strong");
            if (lbl && cName) lbl.textContent = cName;
          }
          if (p4State.activeDetailSku === sku) {
            renderStorefrontView();
          }
        });
      });
      containerEl.querySelectorAll(".p4-btn-view-detail").forEach((btn) => {
        btn.addEventListener("click", () => {
          p4State.activeDetailSku = btn.dataset.sku;
          renderStorefrontView();
          openDetailPanel();
        });
      });

      containerEl.querySelectorAll(".p4-btn-toggle-compare").forEach((btn) => {
        btn.addEventListener("click", () => {
          const sku = btn.dataset.sku;
          if (p4State.compareSkus.includes(sku)) {
            p4State.compareSkus = p4State.compareSkus.filter((k) => k !== sku);
          } else {
            if (p4State.compareSkus.length >= 3) {
              showToast("⚠️ Chỉ so sánh song song tối đa 3 máy cùng lúc!");
              return;
            }
            p4State.compareSkus.push(sku);
          }
          renderStorefrontView();
        });
      });
    }

    function renderTradeInQuickGrid() {
      const cont = document.getElementById("tradein-quick-grid");
      if (!cont) return;
      const expired = isPriceExpired();
      const q = p4State.searchQuery.trim().toLowerCase();
      const allCards = [];

      const modelNames = Object.keys(TRADE_IN_DATA).slice().reverse();
      modelNames.forEach((mName) => {
        const info = TRADE_IN_DATA[mName];
        if (!info || !info.prices) return;
        const mSeries = getModelSeriesKey(mName);
        if (p4State.series !== "ALL" && mSeries !== p4State.series) return;

        STORAGE_LIST.forEach((cap) => {
          if (p4State.storage !== "ALL" && cap !== p4State.storage) return;
          const baseP = info.prices[cap];
          if (baseP === null || baseP === undefined) return;
          if (q && !`${mName} ${cap}`.toLowerCase().includes(q)) return;
          allCards.push({ model: mName, storage: cap, basePrice: baseP });
        });
      });

      const _byModel = new Map();
      allCards.forEach((c) => {
        const pop = TRADE_IN_DATA[c.model] && TRADE_IN_DATA[c.model].pop;
        const cur = _byModel.get(c.model);
        if (!cur || (c.storage === pop && cur.storage !== pop)) _byModel.set(c.model, c);
      });
      const visibleCards = showAllTradeInCards ? allCards : Array.from(_byModel.values()).slice(0, 10);
      const toggleBtn = document.getElementById("btn-toggle-more-tradein");
      if (toggleBtn) {
        toggleBtn.textContent = showAllTradeInCards
          ? "Thu gọn bảng giá thu cũ ‹"
          : `Xem thêm (${allCards.length} mốc giá) ›`;
      }

      if (visibleCards.length === 0) {
        cont.classList.remove("ct-grid-centered");
        cont.innerHTML = `<div class="step-card" style="grid-column:1/-1;text-align:center;">Không có mốc giá thu cũ nào khớp bộ lọc.</div>`;
        return;
      }
      cont.classList.toggle("ct-grid-centered", visibleCards.length < 4);

      cont.innerHTML = visibleCards.map((c) => {
        const isSelected = state.model === c.model && state.storage === c.storage;
        const priceDisplay = expired
          ? `<span class="ct-price-contact">Liên hệ báo giá</span>`
          : `<span class="ct-price-regular">${formatVND(c.basePrice)}</span>`;
        const mColors = getModelColors(c.model);
        const savedMSlug = p4State.selectedColorsByModel[c.model] || (mColors[0] ? mColors[0].slug : "");
        const actMColor = mColors.find((mc) => mc.slug === savedMSlug) || mColors[0] || null;
        if (actMColor) p4State.selectedColorsByModel[c.model] = actMColor.slug;
        let imgSrc = actMColor ? actMColor.src : getModelImage(c.model);
        const imgAlt = actMColor ? `${c.model} ${c.storage} màu ${actMColor.name}` : getModelAlt(c.model, c.storage);
        const mSwatchesHtml = mColors.length > 0 ? `
          <div class="ct-color-swatches" role="group" aria-label="Màu sắc ${escapeHTML(c.model)}">
            ${mColors.map((mc) => {
              const isAct = actMColor && actMColor.slug === mc.slug;
              return `<button type="button" class="ct-color-dot ti-card-color-dot ${isAct ? "active" : ""}" data-model="${escapeHTML(c.model)}" data-color-slug="${escapeHTML(mc.slug)}" data-color-src="${escapeHTML(mc.src)}" data-color-name="${escapeHTML(mc.short)}" title="Màu ${escapeHTML(mc.name)}" aria-label="Màu ${escapeHTML(mc.name)}" style="--dot-bg:${escapeHTML(mc.hex)};"></button>`;
            }).join("")}
          </div>
          <span class="ct-color-active-label">Màu: <strong>${escapeHTML(actMColor.short)}</strong></span>
        ` : "";
        return `
          <article class="ct-card tradein-quick-card ${isSelected ? "active-detail" : ""}" data-model="${escapeHTML(c.model)}" data-storage="${escapeHTML(c.storage)}" style="cursor:pointer;">
            <div class="ct-thumb-box ratio-4-3">
              <div class="ct-watermark">CT Apple</div>
              ${imgSrc ? `
              <img class="ct-thumb-img" src="${escapeHTML(imgSrc)}" alt="${escapeHTML(imgAlt)}" width="800" height="600" loading="lazy" decoding="async" onerror="window.handleCtImageError(this)" />
              <div class="ct-svg-fallback" style="display:none;">
                ${buildPhoneSvgIllustration(c.model)}
              </div>
              ` : `
              <div class="ct-svg-fallback" style="display:flex;">
                ${buildPhoneSvgIllustration(c.model)}
              </div>
              `}
            </div>
            <div class="ct-card-body">
              <h3 class="ct-card-title">Giá thu cũ ${escapeHTML(c.model)} ${escapeHTML(c.storage)}</h3>
              ${mSwatchesHtml}
              <div class="ct-price-row">${priceDisplay}</div>
            </div>
          </article>
        `;
      }).join("");

      cont.querySelectorAll(".ti-card-color-dot").forEach((dot) => {
        dot.addEventListener("click", (e) => {
          e.stopPropagation();
          const m = dot.getAttribute("data-model");
          const cSlug = dot.getAttribute("data-color-slug");
          const cSrc = dot.getAttribute("data-color-src");
          const cName = dot.getAttribute("data-color-name");
          if (!m || !cSlug) return;
          p4State.selectedColorsByModel[m] = cSlug;
          if (state.model === m) {
            state.colorSlug = cSlug;
            renderWizardAppleShowcase();
          }
          const card = dot.closest(".tradein-quick-card");
          if (card) {
            const img = card.querySelector(".ct-thumb-img");
            const fallback = card.querySelector(".ct-svg-fallback");
            if (img && cSrc) {
              const failed = failedImageUrls.has(new URL(cSrc, document.baseURI).href);
              if (failed) {
                img.removeAttribute("src");
                img.style.display = "none";
                if (fallback) fallback.style.display = "flex";
              } else {
                img.style.display = "block";
                img.src = cSrc;
                if (fallback) fallback.style.display = "none";
              }
            }
            card.querySelectorAll(".ti-card-color-dot").forEach((d) => {
              d.classList.toggle("active", d.getAttribute("data-color-slug") === cSlug);
            });
            const lbl = card.querySelector(".ct-color-active-label strong");
            if (lbl && cName) lbl.textContent = cName;
          }
        });
      });

      cont.querySelectorAll(".tradein-quick-card").forEach((card) => {
        card.addEventListener("click", () => {
          const m = card.dataset.model;
          const sCap = card.dataset.storage;
          if (m && TRADE_IN_DATA[m]) {
            state.touched = true;
            state.model = m;
            state.storage = sCap;
            state.currentStep = 1;
            setWizardExpanded(true);
            if (!saveDraft()) return false;
            renderAll();
            document.getElementById("sec-wizard-dinh-gia")?.scrollIntoView({ behavior: "smooth" });
            showToast(`📱 Đã chọn định giá ${m} ${sCap} – hãy chọn tiếp tình trạng máy!`);
          }
        });
      });
    }

    function renderStorefrontView() {
      syncStoreFiltersToUrl();
      renderSeriesMenus();
      renderTradeInQuickGrid();
      const calc = getCalculation();
      const expired = isPriceExpired();

      const _cs = document.getElementById("p4-compare-section");
      if (_cs) _cs.style.display = p4State.compareSkus.length ? "" : "none";
      const _dc = document.getElementById("p4-product-detail-card");
      if (_dc) _dc.style.display = p4State.showDetail ? "" : "none";

      const filtered = getFilteredStoreCatalog();
      ctFilterStatus(filtered.length);

      // B8: MÁY MỚI (4 cột, chỉ lấy group === "new", mỗi máy chỉ xuất hiện ở MỘT khu; < 4 thẻ thì canh giữa hoặc ẩn)
      const newWrap = document.getElementById("sec-may-moi-wrap");
      const newGrid = document.getElementById("p4-new-grid");
      const newItems = filtered.filter((it) => isNewProductItem(it));
      if (newWrap && newGrid) {
        if (newItems.length === 0) {
          newWrap.style.display = "none";
          newGrid.innerHTML = "";
          newGrid.classList.remove("ct-grid-centered");
        } else {
          newWrap.style.display = "block";
          newGrid.classList.toggle("ct-grid-centered", newItems.length < 4);
          newGrid.innerHTML = newItems.map((item) => buildProductCardHtml(item, calc, expired, true)).join("");
          bindProductCardEvents(newGrid);
        }
      }

      // B9: MÁY CŨ HOT (5 cột, chỉ lấy máy cũ !isNewProductItem(it) để không trùng với MÁY MỚI; < 4 thẻ thì canh giữa)
      const usedWrap = document.getElementById("sec-may-cu-hot-wrap");
      const grid = document.getElementById("p4-store-grid");
      const usedItems = filtered.filter((it) => !isNewProductItem(it));
      if (grid) {
        const allCatalogUsed = SHOP_UPGRADE_CATALOG.filter((it) => !isNewProductItem(it));
        if (allCatalogUsed.length === 0 && usedWrap) {
          usedWrap.style.display = "none";
        } else {
          if (usedWrap) usedWrap.style.display = "block";
          if (usedItems.length === 0) {
            grid.classList.remove("ct-grid-centered");
            grid.innerHTML = '';if(usedWrap)usedWrap.style.display='none';
          } else {
            grid.classList.toggle("ct-grid-centered", usedItems.length < 4);
            grid.innerHTML = usedItems.map((item) => buildProductCardHtml(item, calc, expired, false)).join("");
            bindProductCardEvents(grid);
          }
        }
      }

      // B12: SO SÁNH SONG SONG
      const compCountEl = document.getElementById("p4-compare-count");
      const compTable = document.getElementById("p4-compare-table");
      if (compCountEl && compTable) {
        compCountEl.textContent = String(p4State.compareSkus.length);
        const compItems = p4State.compareSkus
          .map((sku) => SHOP_UPGRADE_CATALOG.find((x) => x.id === sku))
          .filter(Boolean);

        if (compItems.length === 0) {
          compTable.innerHTML = `<tr><td style="text-align:center;padding:14px;color:var(--text-muted);">Chưa có máy nào trong bảng so sánh. Hãy bấm nút <strong>"⚖️ So sánh"</strong> trên thẻ sản phẩm bất kỳ (tối đa 3 máy).</td></tr>`;
        } else {
          const headers = `<tr><th>Tiêu chí so sánh</th>${compItems.map((it) => `<th>${escapeHTML(it.name)}</th>`).join("")}</tr>`;
          const priceRow = `<tr><td><strong>Giá bán niêm yết</strong></td>${compItems.map((it) => {
            const okPrice = !expired && it.available !== false && typeof it.price === "number";
            return `<td style="color:var(--gold-light);font-weight:900;font-size:14px;">${okPrice ? formatVND(it.price) : "Liên hệ báo giá"}</td>`;
          }).join("")}</tr>`;
          const topupRow = (state.valuationCompleted && !expired)
            ? `<tr><td><strong>Thu cũ (${escapeHTML(state.model)})</strong></td>${compItems.map((it) => getStoreTradeInDisplay(it, calc).compareCellHtml).join("")}</tr>`
            : "";
          const condRow = `<tr><td>Tình trạng &amp; Pin</td>${compItems.map((it) => `<td>${escapeHTML(it.cond || "Zin 99%")}</td>`).join("")}</tr>`;
          const screenRow = `<tr><td>Màn hình</td>${compItems.map((it) => `<td>${escapeHTML(getProductSpec(it.id, it).screen)}</td>`).join("")}</tr>`;
          const chipRow = `<tr><td>Chip xử lý</td>${compItems.map((it) => `<td>${escapeHTML(getProductSpec(it.id, it).chip)}</td>`).join("")}</tr>`;
          const camRow = `<tr><td>Hệ thống Camera</td>${compItems.map((it) => `<td>${escapeHTML(getProductSpec(it.id, it).camera)}</td>`).join("")}</tr>`;
          const portRow = `<tr><td>Cổng sạc &amp; SIM</td>${compItems.map((it) => `<td>${escapeHTML(getProductSpec(it.id, it).port)} • ${escapeHTML(getProductSpec(it.id, it).sim)}</td>`).join("")}</tr>`;
          compTable.innerHTML = `<thead>${headers}</thead><tbody>${priceRow}${topupRow}${condRow}${screenRow}${chipRow}${camRow}${portRow}</tbody>`;
        }
      }

      // B12: CHI TIẾT SẢN PHẨM & TƯ VẤN TRẢ GÓP
      const activeItem = SHOP_UPGRADE_CATALOG.find((x) => x.id === p4State.activeDetailSku) || SHOP_UPGRADE_CATALOG[0];
      if (activeItem) {
        const sp = getProductSpec(activeItem.id, activeItem);
        const hasActivePrice = !expired && activeItem.available !== false && typeof activeItem.price === "number";
        const stockReg = String(CONFIG.STOCK_REGION || "").trim();
        const regionMeta = stockReg ? `Mã vùng: ${stockReg}` : sp.sim;

        const baseDetailModel = extractBaseModelFromProductName(activeItem.name);
        const detailColors = getModelColors(baseDetailModel);
        const defDetailColor = matchColorOptionByText(detailColors, activeItem.color);
        const curDetailSlug = p4State.selectedColorsBySku[activeItem.id] || (defDetailColor ? defDetailColor.slug : "");
        const actDetailColor = detailColors.find((c) => c.slug === curDetailSlug) || defDetailColor || null;
        if (actDetailColor) p4State.selectedColorsBySku[activeItem.id] = actDetailColor.slug;

        const detailImgEl = document.getElementById("p4-detail-img");
        const detailSvgEl = document.getElementById("p4-detail-svg-fallback");
        const detailColorLabelEl = document.getElementById("p4-detail-color-label");
        const detailSwatchesEl = document.getElementById("p4-detail-color-swatches");
        if (detailImgEl) {
          const isDefCol = !actDetailColor || !defDetailColor || actDetailColor.slug === defDetailColor.slug;
          detailImgEl.onerror=()=>window.handleCtImageError(detailImgEl);
          const dSrc = (actDetailColor && !isDefCol) ? actDetailColor.src : (getProductImage(activeItem.id) || (actDetailColor ? actDetailColor.src : ""));
          if (detailSvgEl) {
            detailSvgEl.innerHTML = buildPhoneSvgIllustration(activeItem.name);
          }
          if (dSrc && !failedImageUrls.has(new URL(dSrc,document.baseURI).href)) {
            detailImgEl.style.display = "block";
            detailImgEl.src = dSrc;
            detailImgEl.alt = `${activeItem.name} ${actDetailColor ? actDetailColor.name : ""}`.trim();
            if (detailSvgEl) detailSvgEl.style.display = "none";
          } else {
            detailImgEl.removeAttribute("src");
            detailImgEl.style.display = "none";
            if (detailSvgEl) detailSvgEl.style.display = "flex";
          }
        }
        if (detailColorLabelEl) {
          const cDisplayName = actDetailColor ? actDetailColor.name : (activeItem.color || "Tiêu chuẩn");
          const stockColorHint = (activeItem.color && actDetailColor && !stripViAccents(activeItem.color).includes(stripViAccents(actDetailColor.short)))
            ? ` <small style="color:var(--text-muted);">(Màu trong danh mục (cần xác nhận): ${escapeHTML(activeItem.color)})</small>`
            : "";
          detailColorLabelEl.innerHTML = `Màu đang xem: <strong>${escapeHTML(cDisplayName)}</strong>${stockColorHint}`;
        }
        if (detailSwatchesEl) {
          detailSwatchesEl.innerHTML = detailColors.map((c) => {
            const isAct = actDetailColor && actDetailColor.slug === c.slug;
            return `
              <button type="button" class="wizard-color-pill p4-detail-color-btn ${isAct ? "active" : ""}" data-color-slug="${escapeHTML(c.slug)}">
                <span class="wizard-color-swatch-circle" style="--dot-bg:${escapeHTML(c.hex)};"></span>
                <span>${escapeHTML(c.short)}</span>
              </button>
            `;
          }).join("");
          detailSwatchesEl.querySelectorAll(".p4-detail-color-btn").forEach((b) => {
            b.addEventListener("click", () => {
              p4State.selectedColorsBySku[activeItem.id] = b.getAttribute("data-color-slug");
              renderStorefrontView();
            });
          });
        }

        document.getElementById("p4-detail-sku-badge").textContent = activeItem.id;
        document.getElementById("p4-detail-title").textContent = activeItem.name;
        const permalink=document.getElementById('ct-product-link');if(permalink)permalink.href='may/'+activeItem.id+'.html';
        const verifiedDetail=p4State.stock==='VERIFIED'?CTCatalog.matchingUnits(activeItem,p4State,{verifiedUnits:ctVerifiedUnits})[0]:null;
        document.getElementById("p4-detail-meta").textContent=verifiedDetail?'Chiếc '+verifiedDetail.id+' · '+verifiedDetail.color+' · '+verifiedDetail.battery+' · '+verifiedDetail.condition+' (ảnh đang xem là minh họa)':'Mô tả mẫu: '+(activeItem.cond||'Cần kiểm tra')+' · Màu ảnh minh họa: '+(actDetailColor?actDetailColor.short:activeItem.color||'Chưa rõ')+'. Chưa xác nhận chiếc thực tế.';
        if(permalink&&verifiedDetail)permalink.href+='?unitId='+encodeURIComponent(verifiedDetail.id);
        document.getElementById("p4-detail-price").textContent = hasActivePrice ? formatVND(activeItem.price) : "Liên hệ báo giá";

        const tiDetail = getStoreTradeInDisplay(activeItem, calc);
        document.getElementById("p4-detail-tradein-lbl").textContent = tiDetail.detailLabel;
        document.getElementById("p4-detail-tradein-amt").textContent = tiDetail.detailText;

        document.getElementById("p4-detail-specs-box").innerHTML = [
          { l: "Màn hình:", v: sp.screen },
          { l: "Vi xử lý (Chip):", v: sp.chip },
          { l: "Camera:", v: sp.camera },
          { l: "SIM & Kết nối:", v: `${sp.sim} • ${sp.port}` },
          { l: "Chế độ bảo hành:", v: sp.warranty },
          { l: "Phí vận chuyển:", v: "Cửa hàng xác nhận phí và hình thức trước giao dịch" }
        ].map((r) => `<div class="breakdown-row"><span>${r.l}</span><strong>${escapeHTML(r.v)}</strong></div>`).join("");

        const guaranteeEl = document.getElementById("p4-clean-guarantee");
        if (guaranteeEl) {
          const localFeeText = Number(CONFIG.LOCAL_FEE) === 0 ? "Miễn phí" : formatVND(CONFIG.LOCAL_FEE);
          guaranteeEl.textContent = CONFIG.GUARANTEE_LINE + " Giao nhận và phí cần được xác nhận trước giao dịch.";
        }

        const tcb = CONFIG.TECHCOMBANK_INSTALLMENT || {
          IS_PARTNER: false,
          TENORS: [3, 6, 9, 12],
          MIN_AMOUNT: 3000000,
          FEE_MODE: "UNKNOWN",
          FEE_PCT_BY_TENOR_SPEC: { 3: null, 6: null, 9: null, 12: null },
          HOTLINE: "1800.588.822"
        };
        const tenors = Array.isArray(tcb.TENORS) && tcb.TENORS.length > 0 ? tcb.TENORS : [3, 6, 9, 12];
        if (!tenors.includes(Number(p4State.instMonths))) {
          p4State.instMonths = tenors[0];
        }
        const monthsSelectEl = document.getElementById("p4-inst-months");
        if (monthsSelectEl) {
          monthsSelectEl.innerHTML = tenors.map((m) => `<option value="${m}" ${Number(p4State.instMonths) === m ? "selected" : ""}>${m} tháng</option>`).join("");
        }
        const tenorPillsEl = document.getElementById("p4-inst-tenor-pills");
        if (tenorPillsEl) {
          tenorPillsEl.innerHTML = tenors.map((m) => `
            <button type="button" class="p4-inst-tenor-btn ${Number(p4State.instMonths) === m ? "active" : ""}" data-tenor="${m}">
              ${m} tháng
            </button>
          `).join("");
          tenorPillsEl.querySelectorAll(".p4-inst-tenor-btn").forEach((b) => {
            b.addEventListener("click", () => {
              p4State.instMonths = Number(b.getAttribute("data-tenor"));
              p4State.instSelected = true;
              renderStorefrontView();
            });
          });
        }
        const typeSelectEl = document.getElementById("p4-inst-type");
        if (typeSelectEl) {
          typeSelectEl.value = p4State.instType;
        }

        const tenor = Number(p4State.instMonths) || 6;
        const feeMode = String(tcb.FEE_MODE || "UNKNOWN").toUpperCase();
        const feeSpecMap = tcb.FEE_PCT_BY_TENOR_SPEC || tcb.FEE_PCT_BY_TENOR || {};
        const rawFeePct = feeSpecMap[tenor] !== undefined ? feeSpecMap[tenor] : null;
        const hasValidFee = (feeMode === "PER_MONTH" || feeMode === "ONE_TIME") && rawFeePct !== null && rawFeePct !== undefined && !Number.isNaN(Number(rawFeePct));
        const feePctNum = hasValidFee ? Number(rawFeePct) : null;
        const feeLabelSuffix = feeMode === "PER_MONTH" ? `${feePctNum}%/tháng` : `${feePctNum}% một lần`;

        function calcMonthlyFee(principal) {
          if (!hasValidFee) return 0;
          if (feeMode === "PER_MONTH") {
            return Math.round(principal * (feePctNum / 100));
          }
          return Math.round((principal * (feePctNum / 100)) / tenor);
        }

        const partnerHeading = tcb.IS_PARTNER
          ? "Trả góp 0% lãi suất qua thẻ tín dụng Techcombank tại đối tác liên kết"
          : "Trả góp qua thẻ tín dụng Techcombank, có thể phát sinh phí chuyển đổi theo biểu phí của ngân hàng";

        const noteHtml = `
          <div style="margin-top:8px;padding:9px 10px;border-radius:8px;background:rgba(255,255,255,0.04);border:1px solid var(--border-subtle);font-size:12px;color:var(--text-muted);line-height:1.5;">
            • Chỉ áp dụng cho chủ thẻ tín dụng Techcombank còn hạn mức.<br/>
            • Khách báo bên bán và đăng ký kỳ hạn <strong>TRƯỚC khi cà thẻ</strong>.<br/>
            • Sau khi chuyển đổi thành công, muốn hủy phải gọi Techcombank <strong>${escapeHTML(tcb.HOTLINE || "1800.588.822")}</strong>.<br/>
            • Điều kiện và phí do Techcombank quyết định và có thể thay đổi; số liệu trên web chỉ tham khảo.
          </div>
        `;

        let instBodyHtml = "";
        if (!hasActivePrice) {
          instBodyHtml = `<div style="padding:8px 0;color:var(--gold-light);font-weight:700;font-size:13px;">Liên hệ báo giá qua Zalo 0000 000 000 để được tư vấn trả góp hôm nay.</div>`;
        } else if (p4State.instType === "TOPUP_ONLY") {
          if (!state.valuationCompleted) {
            instBodyHtml = `<div style="padding:8px 0;color:var(--gold-light);font-size:12.5px;">Hãy định giá máy cũ ở khung Định giá để xem tiền bù và tính trả góp phần tiền bù.</div>`;
          } else if (tiDetail.mode !== "TOPUP") {
            instBodyHtml = `<div style="padding:8px 0;color:var(--gold-light);font-size:12.5px;">${escapeHTML(tiDetail.detailText)} (Không phát sinh khoản tiền bù để trả góp).</div>`;
          } else {
            const amtMin = tiDetail.diffMin;
            const amtMax = tiDetail.diffMax;
            if (amtMin < tcb.MIN_AMOUNT || amtMax < tcb.MIN_AMOUNT) {
              instBodyHtml = `
                <div class="breakdown-row"><span>Khoảng tiền bù sau thu cũ:</span><strong>${formatVND(amtMin)} – ${formatVND(amtMax)}</strong></div>
                <div style="padding:8px 0;color:var(--warning);font-weight:700;font-size:12.5px;">Chưa đạt mức tối thiểu ${formatVND(tcb.MIN_AMOUNT)} để trả góp thẻ</div>
              `;
            } else {
              const basePerMonthMin = Math.round(amtMin / tenor);
              const basePerMonthMax = Math.round(amtMax / tenor);
              const feePerMonthMin = calcMonthlyFee(amtMin);
              const feePerMonthMax = calcMonthlyFee(amtMax);
              const monthMin = basePerMonthMin + feePerMonthMin;
              const monthMax = basePerMonthMax + feePerMonthMax;
              const feeRowHtml = hasValidFee
                ? `<div class="breakdown-row"><span>Phí chuyển đổi (${feeLabelSuffix}):</span><strong>+${formatVND(feePerMonthMin)} – ${formatVND(feePerMonthMax)} / tháng</strong></div>`
                : `<div class="breakdown-row"><span>Phí chuyển đổi (nếu có):</span><strong>theo thông báo của Techcombank/Shop trước khi thanh toán</strong></div>`;
              instBodyHtml = `
                <div class="breakdown-row"><span>Khoảng tiền bù cà thẻ:</span><strong>${formatVND(amtMin)} – ${formatVND(amtMax)}</strong></div>
                ${feeRowHtml}
                <div class="breakdown-row" style="border-top:1px dashed var(--border);margin-top:4px;padding-top:6px;">
                  <span style="color:#FFF;font-weight:700;">Số tiền/tháng (${tenor} tháng):</span>
                  <strong style="color:var(--success);font-size:15px;">${formatVND(monthMin)} – ${formatVND(monthMax)} / tháng</strong>
                </div>
              `;
            }
          }
        } else {
          const amt = activeItem.price;
          if (amt < tcb.MIN_AMOUNT) {
            instBodyHtml = `
              <div class="breakdown-row"><span>Số tiền trả góp:</span><strong>${formatVND(amt)}</strong></div>
              <div style="padding:8px 0;color:var(--warning);font-weight:700;font-size:12.5px;">Chưa đạt mức tối thiểu ${formatVND(tcb.MIN_AMOUNT)} để trả góp thẻ</div>
            `;
          } else {
            const basePerMonth = Math.round(amt / tenor);
            const feePerMonth = calcMonthlyFee(amt);
            const monthPay = basePerMonth + feePerMonth;
            const feeRowHtml = hasValidFee
              ? `<div class="breakdown-row"><span>Phí chuyển đổi (${feeLabelSuffix}):</span><strong>+${formatVND(feePerMonth)} / tháng</strong></div>`
              : `<div class="breakdown-row"><span>Phí chuyển đổi (nếu có):</span><strong>theo thông báo của Techcombank/Shop trước khi thanh toán</strong></div>`;
            instBodyHtml = `
              <div class="breakdown-row"><span>Số tiền cà thẻ trả góp:</span><strong>${formatVND(amt)}</strong></div>
              ${feeRowHtml}
              <div class="breakdown-row" style="border-top:1px dashed var(--border);margin-top:4px;padding-top:6px;">
                <span style="color:#FFF;font-weight:700;">Số tiền/tháng (${tenor} tháng):</span>
                <strong style="color:var(--success);font-size:16px;">${formatVND(monthPay)} / tháng</strong>
              </div>
            `;
          }
        }

        document.getElementById("p4-inst-result-box").innerHTML = `
          <div style="font-size:12px;color:var(--gold-light);font-weight:700;margin-bottom:6px;">${escapeHTML(partnerHeading)}</div>
          ${instBodyHtml}
          ${noteHtml}
        `;
      }
    }

    function renderAll() {
      ensureValidSelections();
      renderTopPromoAndTrustBanner();
      renderNewsAndFooterDynamic();

      const freshness = evaluatePriceFreshness(PRICE_DATA_UPDATED_AT);
      const dateBadgeEl = document.getElementById("live-date-badge");
      const staleWarnEl = document.getElementById("stale-price-warning");
      if (freshness.valid) {
        dateBadgeEl.style.display = "inline-block";
        dateBadgeEl.textContent = freshness.formatted;
        if (freshness.status === "WARN") {
          staleWarnEl.style.display = "block";
          staleWarnEl.textContent = "⚠️ Giá có thể đã thay đổi – vui lòng nhắn Zalo xác nhận.";
        } else if (freshness.status === "EXPIRED") {
          staleWarnEl.style.display = "block";
          staleWarnEl.textContent = "⚠️ Giá đã quá hạn – liên hệ Zalo để báo giá hôm nay.";
        } else {
          staleWarnEl.style.display = "none";
        }
      } else {
        dateBadgeEl.style.display = "none";
        dateBadgeEl.textContent = "";
        staleWarnEl.style.display = "none";
      }

      // B2: Tooltip địa điểm
      const locTooltip = document.getElementById("header-location-tooltip");
      if (locTooltip) {
        const rawAddr = String(CONFIG.SHOP_ADDRESS_FULL || "").trim();
        const placeholderPrefix = "[" + "ĐIỀN";
        locTooltip.textContent = (rawAddr && !rawAddr.startsWith(placeholderPrefix))
          ? rawAddr
          : "Giao tận nơi TP.HCM";
      }

      const footerLocEl = document.getElementById("footer-address-line");
      if (footerLocEl) footerLocEl.textContent = `Hotline / Zalo: ${CT_PUBLIC.hotlineDisplay}`;
      const legalCtrlEl = document.getElementById("legal-controller-line");
      if (legalCtrlEl) {
        const B = CONFIG.BUSINESS || {};
        const who = B.legalName ? `${escapeHTML(B.legalName)} (thương hiệu CHUNG TÍN APPLE - CT)` : "CHUNG TÍN APPLE - CT";
        const cleanTax = (B.taxCode && !/^(chưa đăng ký|chưa có|đang cập nhật|—|-)$/i.test(String(B.taxCode).trim())) ? B.taxCode : ""; const extra = [B.address ? "Địa chỉ: " + escapeHTML(B.address) : "", cleanTax ? "MST: " + escapeHTML(cleanTax) : "", B.email ? "Email: " + escapeHTML(B.email) : ""].filter(Boolean).join(" • ");
        legalCtrlEl.innerHTML = `<strong>1. Đơn vị kiểm soát dữ liệu:</strong> ${who} (ĐT/Zalo: 0000 000 000${extra ? " • " + extra : ""}).`;
      }

      const hasLeadEndpoint = Boolean(CONFIG.LEAD_ENDPOINT && String(CONFIG.LEAD_ENDPOINT).trim() !== "");
      const capWrap = document.getElementById("captcha-section-wrap");
      if (capWrap) {
        capWrap.style.display = hasLeadEndpoint ? "block" : "none";
      }

      const calc = getCalculation();
      renderWizardNavigation();
      renderModels();
      renderStorages();
      renderRegions();
      renderEligibility();
      renderTieredOptions("battery-options", BATTERY_OPTIONS, "batteryId");
      renderTieredOptions("appearance-options", APPEARANCE_OPTIONS, "appearanceId");
      renderTieredOptions("parts-options", PARTS_OPTIONS, "partsId");
      renderSelfChecks(calc);
      renderGuide();
      renderPhotoUploads();
      renderStaticOptions("trade-options", TRADE_OPTIONS, "tradeId");
      renderStaticOptions("delivery-options", DELIVERY_OPTIONS, "deliveryId");
      renderChannels();
      renderTicketAndSticky();
      updateCountdown();
      renderStorefrontView();
      syncSeoAndSchema();
    }

    /* ════════ F. SEO VÀ STRUCTURED DATA PRODUCT ════════ */
    function normalizeCanonicalSiteUrl(rawUrl) {
      const trimmed = String(rawUrl || "").trim();
      if (!/^https?:\/\//i.test(trimmed)) return "";
      return trimmed.replace(/\/+$/, "") + "/";
    }

    function syncSeoAndSchema() {
  const org={'@context':'https://schema.org','@type':'Organization',name:CT_PUBLIC.brand,telephone:CT_PUBLIC.phoneInternational,sameAs:[CT_PUBLIC.zaloUrl]};
  if(CT_PUBLIC.siteUrl)org.url=CT_PUBLIC.siteUrl;
  document.getElementById('seo-schema').textContent=JSON.stringify(org);
  document.getElementById('product-list-schema').textContent=JSON.stringify({'@context':'https://schema.org','@type':'ItemList',itemListElement:SHOP_UPGRADE_CATALOG.map((p,i)=>({'@type':'ListItem',position:i+1,name:p.name,url:(CT_PUBLIC.siteUrl||'')+'/may/'+p.id+'.html'}))});
}

    let captchaA = 3, captchaB = 4, captchaCreatedAt = 0;
    let actionTimestamps = [];
    const sentReceiptCodesInSession = new Set();

    function initCaptcha() {
      captchaA = Math.floor(2 + Math.random() * 7);
      captchaB = Math.floor(1 + Math.random() * 7);
      captchaCreatedAt = Date.now();
      const qEl = document.getElementById("captcha-question");
      if (qEl) qEl.textContent = `Câu hỏi bảo mật: ${captchaA} + ${captchaB} = ?`;
      const aEl = document.getElementById("captcha-answer");
      if (aEl) aEl.value = "";
    }

    function checkRateLimit() {
      const now = Date.now();
      actionTimestamps = actionTimestamps.filter((t) => now - t < 60000);
      if (actionTimestamps.length >= 5) {
        showToast("⏳ Thao tác quá nhanh (tối đa 5 lần/phút). Vui lòng thử lại sau ít giây.");
        return false;
      }
      actionTimestamps.push(now);
      return true;
    }

    function sanitizeInputText(str, maxLen = 200) {
      return String(str || "").replace(/[<>]/g, "").slice(0, maxLen);
    }

    function hasPersonalDataEntered() {
      return Boolean(
        state.customerName.trim() ||
        state.customerPhone.trim() ||
        state.customerImei.trim() ||
        Object.keys(state.photos || {}).length > 0
      );
    }

    function validateBeforeAction() {
      if (!requireResolvedTradeCapacity()) return false;
      const hasLeadEndpoint = Boolean(CONFIG.LEAD_ENDPOINT && String(CONFIG.LEAD_ENDPOINT).trim() !== "");
      if (hasLeadEndpoint && captchaCreatedAt > 0 && Date.now() - captchaCreatedAt > 10 * 60 * 1000) {
        initCaptcha();
        showToast("⏳ Câu hỏi bảo mật đã hết hạn 10 phút. Đã tạo câu hỏi mới!");
        return false;
      }
      const hpVal = document.getElementById("hp-trap")?.value || "";
      const ansVal = document.getElementById("captcha-answer")?.value ?? "";
      const hasPersonal = hasPersonalDataEntered();
      const check = validateSubmissionPure({
        honeypot: hpVal,
        phone: state.customerPhone,
        requirePhone: hasLeadEndpoint,
        requireCaptcha: hasLeadEndpoint,
        requireConsent: hasPersonal || hasLeadEndpoint,
        imei: state.customerImei,
        captchaInput: ansVal,
        expectedCaptcha: captchaA + captchaB,
        consent: state.consent
      });

      if (!check.valid) {
        if (check.reason === "INVALID_PHONE") {
          showToast("⚠️ Vui lòng nhập SĐT hợp lệ (10 số Việt Nam) ở Bước 5.");
          document.getElementById("phone-error").style.display = "block";
        } else if (check.reason === "INVALID_IMEI") {
          showToast("⚠️ IMEI gồm 15 chữ số hoặc Serial 8–12 ký tự.");
        } else if (check.reason === "INVALID_CAPTCHA") {
          showToast("⚠️ Kết quả câu hỏi bảo mật chưa đúng. Đã đổi câu hỏi mới!");
          initCaptcha();
        } else if (check.reason === "MISSING_CONSENT") {
          showToast("⚠️ Anh/chị vui lòng tích đồng ý Chính sách bảo mật (thông tin xử lý dữ liệu) & Điều khoản ở Bước 5.");
        }
        return false;
      }
      if (!checkRateLimit()) return false;
      return true;
    }

    const LEAD_FAIL_MSG = "Chưa gửi được thông tin, anh/chị vui lòng nhắn Zalo 0000 000 000";
    let leadSendInFlight = false;

    function updateLeadStatusBanner(mode, text) {
      const el = document.getElementById("lead-send-status");
      if (!el) return;
      el.className = "lead-send-status" + (mode ? " " + mode : "");
      el.textContent = text || "";
      el.style.display = mode ? "block" : "none";
    }

    async function sendLeadIfConfigured() {
  if (!requireResolvedTradeCapacity()) return {configured:!!String(CONFIG.LEAD_ENDPOINT||'').trim(),ok:false,code:'STORAGE_REVIEW_REQUIRED'};
  const endpoint=String(CONFIG.LEAD_ENDPOINT||'').trim();
  if(!endpoint || !CT_PUBLIC.features.leads){updateLeadStatusBanner('err','Bạn có thể sao chép phiếu rồi gửi Zalo để Chung Tín Apple kiểm tra và tư vấn.');return {configured:false,ok:false};}
  if(isPriceExpired()){updateLeadStatusBanner('err','Giá đã hết hạn. Dữ liệu đã nhập vẫn còn; vui lòng liên hệ shop.');return {configured:true,ok:false};}
  if(!validateBeforeAction())return {configured:true,ok:false};
  const calc=getCalculation(), data={};
  ['model','storage','regionId','batteryId','appearanceId','partsId','failedChecks','tradeId','deliveryId','upgradeId','eligibilityId'].forEach(k=>data[k]=state[k]);
  Object.assign(data,{customerName:state.customerName.trim(),customerPhone:state.customerPhone.trim(),note:state.note.trim().slice(0,500),channel:state.channel,
    area:document.getElementById('ct-contact-area')?.value||'',contactTime:document.getElementById('ct-contact-time')?.value||'',
    priceVersion:CT_PUBLIC.priceVersion,ruleVersion:CT_PUBLIC.ruleVersion,clientSeen:{finalMin:calc.finalMin,finalMax:calc.finalMax,diffMin:calc.topupMin,diffMax:calc.topupMax},privacyConsent:true,website:document.getElementById('hp-trap')?.value||''});
  const fingerprint=CTCore.canonical(data), key='ct-trade-handoff';
  let saved=null;
  try{
    saved=JSON.parse(sessionStorage.getItem(key)||'null');
    if(saved&&(!saved.data||!saved.requestId||!saved.accessKey))throw Error('INVALID_HANDOFF');
    if(!saved){
      const digest=Array.from(new Uint8Array(await crypto.subtle.digest('SHA-256',new TextEncoder().encode(fingerprint))),v=>v.toString(16).padStart(2,'0')).join('');
      const legacy=JSON.parse(sessionStorage.getItem('ct-handoff-'+digest)||'null');
      const random=()=>Array.from(crypto.getRandomValues(new Uint8Array(32)),v=>v.toString(16).padStart(2,'0')).join('');
      saved={fingerprint,data:JSON.parse(JSON.stringify(data)),requestId:legacy?.requestId||random(),accessKey:legacy?.accessKey||random(),createdAt:new Date().toISOString()};
      sessionStorage.setItem(key,JSON.stringify(saved));
      if(sessionStorage.getItem(key)!==JSON.stringify(saved))throw Error('STORAGE');
    }
  }catch(e){updateLeadStatusBanner('err','Chưa lưu được mã khôi phục. Chưa gửi phiếu; giữ trang mở hoặc liên hệ Zalo.');return{configured:true,ok:false};}
  if(saved.data.model==='iPhone 17e' && !['256GB','512GB'].includes(saved.data.storage)){
    updateLeadStatusBanner('err','Phiếu đang xác nhận trước đây có dung lượng cần kiểm tra. Giữ nguyên mã và dữ liệu khôi phục; chưa gửi lại hoặc thay bằng phiếu mới.');
    return {configured:true,ok:false,code:'HISTORICAL_HANDOFF_REVIEW_REQUIRED'};
  }
  window.ctHandoff=saved;
  // A changed draft cannot silently replace an unknown prior operation.
  Object.keys(data).forEach(k=>delete data[k]);Object.assign(data,saved.data,{requestId:saved.requestId,accessKey:saved.accessKey});
  document.getElementById('ct-handoff-form')?.remove();const form=document.createElement('form');form.id='ct-handoff-form';form.method='POST';form.action=endpoint;form.target='_blank';form.rel='noopener';
  const input=document.createElement('input');input.type='hidden';input.name='handoff';input.value=JSON.stringify(data);form.append(input);
  const button=document.createElement('button');button.type='submit';button.className='btn-next';button.textContent='Mở trang xác nhận và gửi phiếu';form.append(button);
  document.getElementById('lead-send-status').after(form);
  updateLeadStatusBanner('sending',saved.fingerprint===fingerprint?'Mở trang xác nhận để kiểm tra lần gửi và thông tin. Chỉ coi đã nhận khi có mã PH do shop xác nhận.':'Bạn đã có một phiếu đang xác nhận. Nút bên dưới mở đúng phiếu trước; sau khi tìm được mã PH, chỉnh sửa phiếu tại đó. Bản nháp mới trên trang này vẫn được giữ.');
  return {configured:true,ok:false,handoff:true};
}

    function buildTicketText() {
      if (!requireResolvedTradeCapacity()) return "";
      const calc = getCalculation();
      const expired = isPriceExpired();
      const priceStr = calc.isRejected
        ? "Từ chối thu"
        : expired
          ? "Giá đã quá hạn – liên hệ Zalo để báo giá hôm nay"
          : calc.isUnpriced
            ? "Liên hệ báo giá trực tiếp"
            : calc.belowFloor
              ? BELOW_FLOOR_TEXT
              : `${formatVND(calc.finalMin)} – ${formatVND(calc.finalMax)}`;
      const holdSuffix = (expired || calc.isRejected || calc.isUnpriced || calc.belowFloor) ? "" : " (Phiếu tham khảo kể từ lúc tạo)";
      const lines = [
        `🎫 PHIẾU ĐỊNH GIÁ ${state.ticketCode} - CHUNG TÍN APPLE - CT`,
        `• Máy: ${state.model} - ${state.storage} (${calc.reg.label})`,
        `• Pin: ${calc.bat.label} | Vỏ: ${calc.app.label}`,
        `• Linh kiện: ${calc.part.label} | Tự kiểm tra: ${10 - state.failedChecks.length}/10`,
        `• Hình thức: ${calc.trade.label} | ${calc.delivery.label}`,
        `💰 Giá thu dự kiến: ${priceStr}${holdSuffix}`
      ];
      if (calc.requiresStaffInspection) {
        lines.push(`⚠️ Lưu ý: Có hạng mục cần NV kiểm tra thêm (${calc.staffInspectionItems.join(", ")})`);
      }
      if (!calc.isRejected && !calc.isUnpriced && !calc.belowFloor && !expired && state.tradeId === "trade_up" && calc.upgradeItem && calc.upgradeItem.available !== false && typeof calc.upgradeItem.price === "number") {
        lines.push(`🔄 Đổi sang: ${calc.upgradeItem.name}`);
        if (calc.diffMin >= 0) lines.push(`💵 Dự kiến bù: ${formatVND(calc.diffMin)} – ${formatVND(calc.diffMax)}`);
        else if (calc.diffMax <= 0) lines.push(`💸 Shop hoàn lại: ${formatVND(Math.abs(calc.diffMax))} – ${formatVND(Math.abs(calc.diffMin))}`);
        else lines.push(`⚖️ Đổi ngang`);
      }
      if (p4State.instSelected && p4State.instMonths) {
        lines.push(`• Trả góp thẻ Techcombank: ${p4State.instMonths} tháng (tham khảo)`);
      }
      if (state.customerName.trim() || state.customerPhone.trim()) lines.push(`👤 Khách: ${state.customerName.trim()} - ${state.customerPhone.trim()}`);
      if (state.customerImei.trim()) lines.push(`🔢 IMEI/Serial: ${state.customerImei.trim()}`);
      if (state.note.trim()) lines.push(`📝 Ghi chú: ${state.note.trim()}`);
      return lines.join("\n");
    }

    function copyText(text) {
      if (navigator.clipboard && navigator.clipboard.writeText) {
        return navigator.clipboard.writeText(text).catch(() => fallbackCopy(text));
      }
      fallbackCopy(text);
      return Promise.resolve();
    }
    function fallbackCopy(text) {
      const ta = document.createElement("textarea");
      ta.value = text;
      ta.setAttribute("readonly", "");
      ta.style.position = "fixed";
      ta.style.left = "-9999px";
      document.body.appendChild(ta);
      ta.select();
      try { document.execCommand("copy"); } catch (e) {}
      document.body.removeChild(ta);
    }

    let toastTimer = null;
    function showToast(msg) {
      const el = document.getElementById("toast");
      el.textContent = msg;
      el.classList.add("show");
      clearTimeout(toastTimer);
      toastTimer = setTimeout(() => el.classList.remove("show"), 3200);
    }

    function drawWrappedCanvasText(ctx, text, x, y, maxWidth, lineHeight, dryRun = false) {
      const words = String(text || "").split(" ");
      let line = "";
      let curY = y;
      for (let n = 0; n < words.length; n++) {
        const testLine = line + words[n] + " ";
        const metrics = ctx.measureText(testLine);
        if (metrics.width > maxWidth && n > 0) {
          if (!dryRun) ctx.fillText(line.trim(), x, curY);
          line = words[n] + " ";
          curY += lineHeight;
        } else {
          line = testLine;
        }
      }
      if (line.trim()) {
        if (!dryRun) ctx.fillText(line.trim(), x, curY);
        curY += lineHeight;
      }
      return curY;
    }

    /* ════════ B3. MEGA-MENU & MOBILE DRAWER INTERACTIONS ════════ */
    const navDropdownWrap = document.getElementById("nav-dropdown-wrap");
    const btnNavMenu = document.getElementById("btn-nav-menu");
    const mobileDrawer = document.getElementById("ct-mobile-drawer");
    const drawerBackdrop = document.getElementById("ct-drawer-backdrop");

    function openMegaMenu() {
      if (!navDropdownWrap || !btnNavMenu) return;
      navDropdownWrap.classList.add("open");btnNavMenu.setAttribute('aria-controls','ct-mega-menu');
      btnNavMenu.setAttribute("aria-expanded", "true");
    }

    function closeMegaMenu() {
      if (!navDropdownWrap || !btnNavMenu) return;
      const hadFocus=navDropdownWrap.contains(document.activeElement)&&navDropdownWrap.classList.contains('open');navDropdownWrap.classList.remove("open");if(hadFocus)btnNavMenu.focus();
      btnNavMenu.setAttribute("aria-expanded", "false");
    }

    function openMobileDrawer() {
      if (!mobileDrawer || !drawerBackdrop || !btnNavMenu) return;
      mobileDrawer.inert=false;mobileDrawer.classList.add("open");document.body.classList.add('ct-nav-open');
      drawerBackdrop.classList.add("open");
      mobileDrawer.setAttribute("aria-hidden", "false");btnNavMenu.setAttribute('aria-controls','ct-mobile-drawer');document.getElementById('btn-drawer-close').focus();
      btnNavMenu.setAttribute("aria-expanded", "true");
    }

    function closeMobileDrawer() {
      if (!mobileDrawer || !drawerBackdrop || !btnNavMenu) return;
      const wasOpen=mobileDrawer.classList.contains('open');mobileDrawer.classList.remove("open");mobileDrawer.inert=true;document.body.classList.remove('ct-nav-open');if(wasOpen)btnNavMenu.focus();
      drawerBackdrop.classList.remove("open");
      mobileDrawer.setAttribute("aria-hidden", "true");
      btnNavMenu.setAttribute("aria-expanded", "false");
    }

    window.addEventListener('resize',()=>{closeMobileDrawer();closeMegaMenu();});
    btnNavMenu.addEventListener("click", (e) => {
      e.stopPropagation();
      if (window.innerWidth < 768) {
        if (mobileDrawer.classList.contains("open")) closeMobileDrawer();
        else openMobileDrawer();
      } else {
        if (navDropdownWrap.classList.contains("open")) closeMegaMenu();
        else openMegaMenu();
      }
    });

    document.getElementById("btn-drawer-close")?.addEventListener("click", closeMobileDrawer);
    drawerBackdrop?.addEventListener("click", closeMobileDrawer);

    // Hover/focus trên cột trái Mega-menu
    const megaItems = document.querySelectorAll(".ct-mega-col-left .ct-mega-item");
    const megaRightCol = document.getElementById("ct-mega-series-col");
    megaItems.forEach((item) => {
      const activateItem = () => {
        megaItems.forEach((el) => el.classList.toggle("active-cat", el === item));
        if (megaRightCol) {
          megaRightCol.style.visibility = item.id === "mega-cat-products" ? "visible" : "hidden";
        }
      };
      item.addEventListener("mouseenter", activateItem);
      item.addEventListener("focus", activateItem);
    });

    // Mobile search toggle
    const btnMobileSearchToggle = document.getElementById("btn-mobile-search-toggle");
    const headerSearchBox = document.getElementById("header-search-box");
    btnMobileSearchToggle?.addEventListener("click", () => {
      if (!headerSearchBox) return;
      const isOpen = headerSearchBox.classList.toggle("mobile-open");
      btnMobileSearchToggle.setAttribute("aria-expanded", isOpen ? "true" : "false");
      if (isOpen) {
        document.getElementById("p4-live-search")?.focus();
      }
    });

    // Tooltip địa điểm click/keyboard
    const locTrigger = document.getElementById("header-location-trigger");
    locTrigger?.addEventListener("click", (e) => {
      e.stopPropagation();
      locTrigger.classList.toggle("open");
    });

    // Đóng Mega-menu / Drawer khi nhấn Esc
    document.addEventListener("keydown", (e) => {
      if (e.key === "Escape") {
        closeMegaMenu();
        closeMobileDrawer();
        locTrigger?.classList.remove("open");
        document.getElementById("zalo-modal")?.classList.remove("open");
        document.getElementById("legal-modal")?.classList.remove("open");
      }
    });

    /* ════════ B4. HERO CAROUSEL LOGIC (AUTO-SLIDE 5S, DOTS, SWIPE, PAUSE) ════════ */
    let heroIndex = 0;
    let heroTimer = null;
    let heroPaused = false;
    const heroCarousel = document.getElementById("ct-hero-carousel");
    const heroTrack = document.getElementById("ct-hero-track");
    const heroDots = document.querySelectorAll("#ct-hero-dots .ct-hero-dot");
    const heroSlideCount = 3;

    function initHeroSvgIllustrations() {
      document.querySelectorAll("[data-hero-svg]").forEach((el) => {
        const key = String(el.getAttribute("data-hero-svg") || "17 PRO");
        el.innerHTML = buildPhoneSvgIllustration(key);
      });
    }

    function goToHeroSlide(index) {
      heroIndex = ((index % heroSlideCount) + heroSlideCount) % heroSlideCount;
      if (heroTrack) {
        heroTrack.style.transform = `translateX(-${heroIndex * 100}%)`;
      }
      heroDots.forEach((dot, idx) => {
        const isAct = idx === heroIndex;
        dot.classList.toggle("active", isAct);
        dot.setAttribute("aria-selected", isAct ? "true" : "false");
      });
    }

    function startHeroAutoPlay() {
      stopHeroAutoPlay();
      const reduceMotion = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
      if (reduceMotion) return;
      heroTimer = setInterval(() => {
        if (!heroPaused && !document.hidden) {
          goToHeroSlide(heroIndex + 1);
        }
      }, 5000);
    }

    function stopHeroAutoPlay() {
      if (heroTimer) {
        clearInterval(heroTimer);
        heroTimer = null;
      }
    }

    heroDots.forEach((dot) => {
      dot.addEventListener("click", () => {
        goToHeroSlide(Number(dot.getAttribute("data-slide-to") || 0));
        startHeroAutoPlay();
      });
    });

    if (heroCarousel) {
      heroCarousel.addEventListener("mouseenter", () => { heroPaused = true; });
      heroCarousel.addEventListener("mouseleave", () => { heroPaused = false; });
      heroCarousel.addEventListener("focusin", () => { heroPaused = true; });
      heroCarousel.addEventListener("focusout", () => { heroPaused = false; });

      let touchStartX = 0;
      let touchEndX = 0;
      heroCarousel.addEventListener("touchstart", (e) => {
        heroPaused = true;
        touchStartX = e.changedTouches[0].screenX;
      }, { passive: true });
      heroCarousel.addEventListener("touchend", (e) => {
        touchEndX = e.changedTouches[0].screenX;
        const deltaX = touchEndX - touchStartX;
        if (Math.abs(deltaX) > 40) {
          if (deltaX < 0) goToHeroSlide(heroIndex + 1);
          else goToHeroSlide(heroIndex - 1);
        }
        heroPaused = false;
      }, { passive: true });
    }

    document.addEventListener("visibilitychange", () => {
      if (document.hidden) heroPaused = true;
      else heroPaused = false;
    });

    /* ════════ EVENT LISTENERS CHO WIZARD & STOREFRONT ════════ */
    document.querySelectorAll("[data-next]").forEach((btn) => btn.addEventListener("click", () => goToStep(Number(btn.dataset.next))));
    document.querySelectorAll("[data-prev]").forEach((btn) => btn.addEventListener("click", () => goToStep(Number(btn.dataset.prev))));
    document.getElementById("btn-toggle-all").addEventListener("click", () => { state.showAllSteps = !state.showAllSteps; renderWizardNavigation(); });
    document.getElementById("btn-jump-ticket").addEventListener("click", () => {
      if (!state.touched) {
        state.currentStep = 1;
        renderWizardNavigation();
        document.getElementById("sec-wizard-dinh-gia")?.scrollIntoView({ behavior: "smooth", block: "start" });
        showToast("Anh/chị hãy chọn dòng máy trước nhé");
        return;
      }
      goToStep(7);
    });
    document.getElementById("model-search").addEventListener("input", (e) => { state.searchQuery = e.target.value; renderModels(); });
    document.querySelectorAll("#guide-tabs .guide-tab").forEach((tab) => tab.addEventListener("click", () => { state.activeGuide = tab.dataset.guide; renderGuide(); }));

    let redirectTimer = null;
    document.getElementById("btn-copy-zalo").addEventListener("click", async () => {
      if (!validateBeforeAction()) return;
      const ticketTxt = buildTicketText();
      await copyText(ticketTxt);
      const res = {configured:false,ok:false};
      if (res && res.configured && !res.ok) {
        return;
      }
      const modalTitle = document.querySelector("#zalo-modal .modal-title");
      if (modalTitle) {
        modalTitle.textContent = (res && res.configured && res.ok)
          ? "✅ Đã gửi thông tin & sao chép phiếu vào bộ nhớ tạm!"
          : "✅ Đã sao chép nội dung vào bộ nhớ tạm!";
      }
      document.getElementById("zalo-modal").classList.add("open");
      clearTimeout(redirectTimer);
      // The customer explicitly chooses the Zalo link; copying is not sending.
    });
    document.getElementById("btn-close-modal").addEventListener("click", () => {
      clearTimeout(redirectTimer);
      document.getElementById("zalo-modal").classList.remove("open");
    });
    document.getElementById("btn-copy-only").addEventListener("click", async () => {
      if (!validateBeforeAction()) return;
      await copyText(buildTicketText());
      const res = {configured:false,ok:false};
      if (res && res.configured) {
        if (res.ok) showToast("✅ Đã gửi thông tin & sao chép nội dung Phiếu Định Giá!");
        return;
      }
      showToast("✅ Đã sao chép nội dung Phiếu Định Giá!");
    });

    document.getElementById("btn-share-link").addEventListener("click", () => {
      if (!requireResolvedTradeCapacity()) return;
      const base = getBaseSiteUrl();
      const shareParams = new URLSearchParams();
      shareParams.set("m", state.model);
      shareParams.set("s", state.storage);
      shareParams.set("r", state.regionId);
      shareParams.set("el", state.eligibilityId);
      shareParams.set("bat", state.batteryId);
      shareParams.set("app", state.appearanceId);
      shareParams.set("part", state.partsId);
      shareParams.set("chk", Array.isArray(state.failedChecks) ? state.failedChecks.join(",") : "");
      shareParams.set("tr", state.tradeId);
      shareParams.set("d", state.deliveryId);
      shareParams.set("up", state.upgradeId);
      shareParams.set("code", state.ticketCode);
      const url = `${base}?${shareParams.toString()}`;
      copyText(url).then(() => showToast("🔗 Đã sao chép link Phiếu Định Giá để chia sẻ!"));
    });

    document.getElementById("btn-copy-ref").addEventListener("click", () => {
      if (!requireResolvedTradeCapacity()) return;
      copyText("REF-" + state.ticketCode).then(() => showToast("🤝 Đã sao chép mã giới thiệu bạn bè!"));
    });

    function buildRemindIcsContent() {
      if (!requireResolvedTradeCapacity()) return "";
      const now = new Date();
      const startTarget = new Date(now.getTime() + 180 * 86400000);
      const endTarget = new Date(startTarget.getTime() + 3600000);
      const fmtUtc = (d) => d.toISOString().replace(/[-:]/g, "").slice(0, 15) + "Z";
      const dtStamp = fmtUtc(now);
      const dtStart = fmtUtc(startTarget);
      const dtEnd = fmtUtc(endTarget);
      const uid = `ct-${state.ticketCode}-${now.getTime()}@cta-demo`;
      return [
        "BEGIN:VCALENDAR",
        "VERSION:2.0",
        "PRODID:-//CHUNG TIN APPLE - CT//Trade-In Valuation Reminder//VI",
        "CALSCALE:GREGORIAN",
        "BEGIN:VEVENT",
        `UID:${uid}`,
        `DTSTAMP:${dtStamp}`,
        `DTSTART:${dtStart}`,
        `DTEND:${dtEnd}`,
        "SUMMARY:Tái định giá iPhone tại CHUNG TÍN APPLE - CT",
        "DESCRIPTION:Kiểm tra lại giá thu cũ đổi mới hoặc lên đời máy mới tại Zalo 0000 000 000",
        "END:VEVENT",
        "END:VCALENDAR"
      ].join("\r\n");
    }

    document.getElementById("btn-ics-remind").addEventListener("click", () => {
      if (!requireResolvedTradeCapacity()) return;
      const ics = buildRemindIcsContent();
      const a = document.createElement("a");
      a.href = URL.createObjectURL(new Blob([ics], { type: "text/calendar;charset=utf-8;" }));
      a.download = "Nhac_Tai_Dinh_Gia_ChungTinApple.ics";
      document.body.appendChild(a);
      a.click();
      document.body.removeChild(a);
      showToast("🔔 Đã tải lịch nhắc tái định giá sau 6 tháng!");
    });

    document.getElementById("btn-renew-24h").addEventListener("click", renewTradeTicket);

    document.getElementById("btn-save-img").addEventListener("click", async () => {
      if (!validateBeforeAction()) return;
      const leadPromise = Promise.resolve({configured:false,ok:false});
      const calc = getCalculation();
      const expired = isPriceExpired();
      const hidePriceBreakdown = expired || calc.isRejected || calc.isUnpriced || calc.belowFloor;
      const c = document.createElement("canvas");
      c.width = 900;
      c.height = 1280;
      const ctx = c.getContext("2d");

      const detailLines = hidePriceBreakdown
        ? [
            `• Phân khúc máy: Nhóm ${calc.tier}`,
            `• Bản máy / Mã vùng: ${calc.reg.label}`,
            `• Tình trạng Pin: ${calc.bat.label}`,
            `• Ngoại hình vỏ & kính: ${calc.app.label}`,
            `• Linh kiện: ${calc.part.label}`,
            `• Tự kiểm tra 10 mục chức năng: Đạt ${10 - state.failedChecks.length}/10`,
            `• Hình thức giao dịch: ${calc.trade.label}`,
            `• Phương thức giao dịch: ${calc.delivery.label} (Kênh: ${state.channel})`
          ]
        : [
            `• Giá thu chuẩn (Phân khúc ${calc.tier}): ${calc.basePrice !== null ? formatVND(calc.basePrice) : "Liên hệ"}`,
            `• Bản máy / Mã vùng: ${calc.reg.label} (${formatSigned(calc.regDelta)})`,
            `• Tình trạng Pin: ${calc.bat.label} (${formatSigned(calc.batDelta)})`,
            `• Ngoại hình vỏ & kính: ${calc.app.label} (${formatSigned(calc.appDelta)})`,
            `• Linh kiện: ${calc.part.label} (${formatSigned(calc.partDelta)})`,
            `• Tự kiểm tra 10 mục chức năng: Đạt ${10 - state.failedChecks.length}/10 (${formatSigned(calc.selfCheckDelta)})`,
            `• Hình thức & Trợ giá: ${calc.trade.label} (${calc.trade.delta > 0 ? "+" + formatVND(calc.trade.delta) : "+0đ"})`,
            `• Phương thức giao dịch: ${calc.delivery.label} (Kênh: ${state.channel})`
          ];
      if (state.customerName.trim() || state.customerPhone.trim()) {
        detailLines.push(`• Khách hàng: ${state.customerName.trim()} - ${state.customerPhone.trim()}`);
      }
      if (state.customerImei.trim()) {
        detailLines.push(`• IMEI / Serial: ${state.customerImei.trim()}`);
      }
      if (state.note.trim()) {
        detailLines.push(`• Ghi chú: ${state.note.trim()}`);
      }

      let estY = 195;
      ctx.font = "bold 25px sans-serif";
      estY = drawWrappedCanvasText(ctx, `${state.model} • ${state.storage} • ${calc.reg.label}`, 55, estY, 790, 34, true);
      estY += 12 + 58;
      if (calc.requiresStaffInspection) {
        ctx.font = "bold 20px sans-serif";
        estY = drawWrappedCanvasText(ctx, `⚠️ Cần NV kiểm tra thêm: ${calc.staffInspectionItems.join(", ")}`, 55, estY, 790, 28, true);
        estY += 8;
      }
      if (!calc.isRejected && !calc.isUnpriced && !calc.belowFloor && !expired && state.tradeId === "trade_up" && calc.upgradeItem && calc.upgradeItem.available !== false && typeof calc.upgradeItem.price === "number") {
        estY += 115;
      }
      estY += 34;
      ctx.font = "20px sans-serif";
      detailLines.forEach((line) => {
        estY = drawWrappedCanvasText(ctx, line, 55, estY, 790, 30, true);
        estY += 4;
      });

      const estimatedEndY = estY;
      c.height = Math.max(1280, estimatedEndY + 115);

      ctx.fillStyle = "#161011";
      ctx.fillRect(0, 0, 900, c.height);
      ctx.fillStyle = "#8B1E24";
      ctx.fillRect(28, 28, 844, 120);

      ctx.fillStyle = "#F3D97D";
      ctx.font = "bold 28px sans-serif";
      ctx.fillText("CHUNG TÍN APPLE - CT (@cta-demo.ct)", 55, 76);

      ctx.fillStyle = "#FFFFFF";
      ctx.font = "bold 21px sans-serif";
      const subHeaderTitle = expired
        ? `PHIẾU TIẾP NHẬN THÔNG TIN MÁY • MÃ: ${state.ticketCode}`
        : hidePriceBreakdown
          ? `PHIẾU ĐỊNH GIÁ • MÃ: ${state.ticketCode}`
          : `PHIẾU ĐỊNH GIÁ • MÃ: ${state.ticketCode} • GIÁ CẦN XÁC NHẬN`;
      ctx.fillText(subHeaderTitle, 55, 118);

      let y = 195;
      ctx.fillStyle = "#F7F4F2";
      ctx.font = "bold 25px sans-serif";
      y = drawWrappedCanvasText(ctx, `${state.model} • ${state.storage} • ${calc.reg.label}`, 55, y, 790, 34);

      y += 12;
      ctx.fillStyle = calc.isRejected ? "#F87171" : "#F3D97D";
      ctx.font = calc.belowFloor ? "bold 25px sans-serif" : "bold 44px sans-serif";
      const mainPriceText = calc.isRejected ? "TỪ CHỐI THU MUA" : expired ? "GIÁ ĐÃ QUÁ HẠN - LIÊN HỆ ZALO" : calc.isUnpriced ? "LIÊN HỆ ZALO BÁO GIÁ" : calc.belowFloor ? BELOW_FLOOR_TEXT : `${formatVND(calc.finalMin)} – ${formatVND(calc.finalMax)}`;
      ctx.fillText(mainPriceText, 55, y + 25);
      y += 58;

      if (calc.requiresStaffInspection) {
        ctx.fillStyle = "#FDE68A";
        ctx.font = "bold 20px sans-serif";
        y = drawWrappedCanvasText(ctx, `⚠️ Cần NV kiểm tra thêm: ${calc.staffInspectionItems.join(", ")}`, 55, y, 790, 28);
        y += 8;
      }

      if (!calc.isRejected && !calc.isUnpriced && !calc.belowFloor && !expired && state.tradeId === "trade_up" && calc.upgradeItem && calc.upgradeItem.available !== false && typeof calc.upgradeItem.price === "number") {
        ctx.fillStyle = "rgba(139, 30, 36, 0.45)";
        ctx.fillRect(55, y, 790, 88);
        ctx.strokeStyle = "#D4AF37";
        ctx.lineWidth = 2;
        ctx.strokeRect(55, y, 790, 88);

        ctx.fillStyle = "#FDE68A";
        ctx.font = "bold 20px sans-serif";
        ctx.fillText(`Lên đời: ${calc.upgradeItem.name} (${formatVND(calc.upgradeItem.price)})`, 75, y + 32);

        ctx.fillStyle = "#FFFFFF";
        ctx.font = "bold 25px sans-serif";
        let exText = "";
        if (calc.diffMin >= 0) exText = `Dự kiến khách bù: ${formatVND(calc.diffMin)} – ${formatVND(calc.diffMax)}`;
        else if (calc.diffMax <= 0) exText = `Shop hoàn lại tiền thừa: ${formatVND(Math.abs(calc.diffMax))} – ${formatVND(Math.abs(calc.diffMin))}`;
        else exText = `Hình thức: Đổi ngang (Chênh lệch trong biên độ ±${formatVND(CONFIG.SPREAD)})`;
        ctx.fillText(exText, 75, y + 68);
        y += 115;
      }

      ctx.fillStyle = "#D4AF37";
      ctx.font = "bold 21px sans-serif";
      ctx.fillText("CHI TIẾT TÌNH TRẠNG & QUY TẮC ĐỐI CHIẾU:", 55, y);
      y += 34;

      ctx.fillStyle = "#E5E0DC";
      ctx.font = "20px sans-serif";
      detailLines.forEach((line) => {
        y = drawWrappedCanvasText(ctx, line, 55, y, 790, 30);
        y += 4;
      });

      ctx.fillStyle = "#F3D97D";
      ctx.font = "bold 19px sans-serif";
      drawWrappedCanvasText(ctx, `📍 Giao tận nơi tại ${CONFIG.LOCAL_AREA_LABEL} • Ship COD toàn quốc • Zalo/Hotline: 0000 000 000`, 55, c.height - 60, 790, 26);

      ctx.strokeStyle = "#D4AF37";
      ctx.lineWidth = 6;
      ctx.strokeRect(24, 24, 852, c.height - 48);

      try {
        const a = document.createElement("a");
        a.href = c.toDataURL("image/png");
        a.download = `Phieu_Dinh_Gia_${state.ticketCode}.png`;
        document.body.appendChild(a);
        a.click();
        document.body.removeChild(a);
        const res = await leadPromise;
        if (!res || !res.configured) {
          showToast("🖼️ Đã tải ảnh Phiếu Định Giá PNG!");
        }
      } catch (e) {
        await leadPromise;
        showToast("📸 Anh/chị hãy chụp màn hình phiếu này nhé!");
      }
    });

    document.getElementById("upgrade-select").addEventListener("change", (e) => { state.touched = true; state.upgradeId = e.target.value; if (!saveDraft()) return; renderTicketAndSticky(); });
    document.getElementById("customer-name").addEventListener("input", (e) => { state.customerName = sanitizeInputText(e.target.value, 80); renderTicketAndSticky(); });
    document.getElementById("customer-phone").addEventListener("input", (e) => {
      state.customerPhone = e.target.value;
      document.getElementById("phone-error").style.display = isValidVNPhone(state.customerPhone) ? "none" : "block";
      renderTicketAndSticky();
    });
    document.getElementById("customer-imei").addEventListener("input", (e) => {
      state.customerImei = e.target.value;
      const valid = isValidImeiOrSerial(state.customerImei);
      document.getElementById("imei-error").style.display = valid ? "none" : "block";
      document.getElementById("imei-ok").style.display = (valid && state.customerImei.trim()) ? "block" : "none";
      renderTicketAndSticky();
    });
    document.getElementById("privacy-consent").addEventListener("change", (e) => { state.consent = e.target.checked; });
    document.getElementById("customer-note").addEventListener("input", (e) => { state.note = sanitizeInputText(e.target.value, 500); renderTicketAndSticky(); });

    document.getElementById("btn-reset").addEventListener("click", resetTradeDraft);

    document.getElementById("btn-open-privacy").addEventListener("click", (e) => {
      e.preventDefault();
      document.getElementById("legal-modal").classList.add("open");
    });
    document.getElementById("btn-open-legal-card").addEventListener("click", () => {
      document.getElementById("legal-modal").classList.add("open");
    });
    document.getElementById("btn-close-legal").addEventListener("click", () => {
      document.getElementById("legal-modal").classList.remove("open");
    });
    document.getElementById("btn-accept-legal").addEventListener("click", () => {
      state.consent = true;
      document.getElementById("privacy-consent").checked = true;
      document.getElementById("legal-modal").classList.remove("open");
      showToast("✅ Đã xác nhận đồng ý Chính sách bảo mật & Điều khoản.");
    });

    function renderPrintContractSheet(calcArg) {
      if (!requireResolvedTradeCapacity()) return false;
      const calc = calcArg || getCalculation();
      const vnToday = getVNDateParts(new Date()).ddmmyyyy;
      const printSheet = document.getElementById("print-contract-sheet");
      if (!printSheet) return;
      const rawShopAddr = String(CONFIG.SHOP_ADDRESS_FULL || "").trim();
      const placeholderPrefix = "[" + "ĐIỀN";
      const hasShopAddr = rawShopAddr !== "" && !rawShopAddr.startsWith(placeholderPrefix);
      const buyerInfoHtml = hasShopAddr
        ? `CHUNG TÍN APPLE - CT • ĐT: 0000 000 000 • Địa chỉ: ${escapeHTML(rawShopAddr)}`
        : `CHUNG TÍN APPLE - CT • ĐT: 0000 000 000`;

      printSheet.innerHTML = `
        <div class="print-h1">CỘNG HÒA XÃ HỘI CHỦ NGHĨA VIỆT NAM</div>
        <h2>Độc lập - Tự do - Hạnh phúc</h2>
        <hr style="margin-bottom:10px;" />
        <div class="print-h1">PHIẾU TRAO ĐỔI THU MUA &amp; CAM KẾT NGUỒN GỐC THIẾT BỊ</div>
        <h2>Mã phiếu: ${escapeHTML(state.ticketCode)} • Ngày lập: ${escapeHTML(vnToday)}</h2>
        <div class="print-box">
          <strong>BÊN BÁN (KHÁCH HÀNG):</strong><br/>
          Họ và tên: ${escapeHTML(state.customerName || "......................................................")} • SĐT: ${escapeHTML(state.customerPhone || "................................")}<br/>
          Số Giấy tờ (chỉ đối chiếu riêng khi cần): ...................................................... Ngày cấp: .................... Nơi cấp: ....................<br/>
          Địa chỉ thường trú: ........................................................................................................................
        </div>
        <div class="print-box">
          <strong>BÊN MUA (CỬA HÀNG):</strong> ${buyerInfoHtml}
        </div>
        <div class="print-box">
          <strong>THÔNG TIN THIẾT BỊ THU MUA:</strong><br/>
          • Dòng máy: ${escapeHTML(state.model)} - ${escapeHTML(state.storage)} (${escapeHTML(calc.reg.label)})<br/>
          • Số IMEI / Serial: ${escapeHTML(state.customerImei || "......................................................")}<br/>
          • Tình trạng Pin &amp; Ngoại hình: ${escapeHTML(calc.bat.label)} | ${escapeHTML(calc.app.label)}<br/>
          • Tình trạng Linh kiện: ${escapeHTML(calc.part.label)}<br/>
          • Tự kiểm tra 10 chức năng: ${escapeHTML(
            state.failedChecks.length === 0
              ? "Đạt 10/10 chức năng"
              : `Đạt ${10 - state.failedChecks.length}/10 (Lỗi: ${state.failedChecks.map((cid) => SELF_CHECK_RULES.find((r) => r.id === cid)?.label || cid).join(", ")})`
          )}<br/>
          ${
            state.tradeId === "trade_up" && calc.upgradeItem
              ? `• Đăng ký đổi lên đời: ${escapeHTML(calc.upgradeItem.name)} (${(!isPriceExpired() && calc.upgradeItem.available !== false && typeof calc.upgradeItem.price === "number" && calc.upgradeItem.price > 0) ? formatVND(calc.upgradeItem.price) : "Liên hệ báo giá"}) — Dự kiến khách bù / Shop hoàn: ${
                  (calc.isRejected || calc.isUnpriced || calc.belowFloor || isPriceExpired() || calc.upgradeItem.available === false || typeof calc.upgradeItem.price !== "number")
                    ? (calc.belowFloor ? BELOW_FLOOR_TEXT : "Thỏa thuận trực tiếp")
                    : calc.diffMin >= 0
                      ? `Khách bù ${formatVND(calc.diffMin)} – ${formatVND(calc.diffMax)}`
                      : calc.diffMax <= 0
                        ? `Shop hoàn ${formatVND(Math.abs(calc.diffMax))} – ${formatVND(Math.abs(calc.diffMin))}`
                        : `Đổi ngang (±${formatVND(CONFIG.SPREAD)})`
                }<br/>`
              : ""
          }• Hình thức giao nhận: ${escapeHTML(calc.delivery.label)}<br/>
          • Giá thu dự kiến trên phiếu: ${calc.isRejected ? "Từ chối thu" : isPriceExpired() ? "Giá đã quá hạn – liên hệ Zalo để báo giá hôm nay" : calc.isUnpriced ? "Thỏa thuận trực tiếp" : calc.belowFloor ? BELOW_FLOOR_TEXT : `${formatVND(calc.finalMin)} – ${formatVND(calc.finalMax)}`}<br/>
          • <strong>GIÁ CHỐT THỰC TẾ SAU KIỂM TRA:</strong> ...................................................... VNĐ
        </div>
        <p style="font-size:13px;text-align:justify;">
          <strong>CAM KẾT CỦA BÊN BÁN:</strong> Tôi cam đoan chiếc điện thoại nêu trên thuộc quyền sở hữu hợp pháp của tôi, không phải tài sản do trộm cắp, lừa đảo hoặc đang tranh chấp; máy đã được tôi chủ động xóa toàn bộ dữ liệu cá nhân và đăng xuất tài khoản iCloud. Nếu sai sự thật, tôi hoàn toàn chịu trách nhiệm trước pháp luật.
        </p>
        <div class="print-sig">
          <div><strong>NGƯỜI BÁN</strong><br/>(Ký, ghi rõ họ tên)<br/><br/><br/><br/>........................................</div>
          <div><strong>ĐẠI DIỆN CHUNG TÍN APPLE</strong><br/>(Ký, ghi rõ họ tên)<br/><br/><br/><br/>........................................</div>
        </div>
      `;
    }

    document.getElementById("btn-print-contract").addEventListener("click", () => {
      if (!requireResolvedTradeCapacity()) return;
      renderPrintContractSheet();
      window.print();
    });

    let p4SearchDebounceTimer = null;
    const p4SearchInput = document.getElementById("p4-live-search");
    const p4SearchDropdown = document.getElementById("p4-search-dropdown");

    p4SearchInput.addEventListener("input", (e) => {
      const val = e.target.value;
      clearTimeout(p4SearchDebounceTimer);
      p4SearchDebounceTimer = setTimeout(() => {
        p4State.searchQuery = val;
        renderStorefrontView();

        const q = val.trim().toLowerCase();
        if (!q) {
          p4SearchDropdown.style.display = "none";
          return;
        }
        const matches = SHOP_UPGRADE_CATALOG.filter((item) =>
          CTCatalog.matches(item,q)
        );
        if (matches.length === 0) {
          p4SearchDropdown.innerHTML = `<div style="padding:10px;font-size:12px;color:var(--text-muted);">Không tìm thấy “${escapeHTML(val)}”. Thử tên máy khác hoặc nhắn shop để được tư vấn.</div>`;
        } else {
          p4SearchDropdown.innerHTML = matches.map((m) => `
            <button type="button" class="live-search-item" data-sku="${escapeHTML(m.id)}">
              <div>
                <strong style="color:#FFF;font-size:13px;">${escapeHTML(m.name)}</strong><br/>
                <small style="color:var(--text-muted);">${escapeHTML(m.cond || "")}</small>
              </div>
              <div style="text-align:right;">
                <strong style="color:var(--gold-light);font-size:13px;">${(!isPriceExpired() && m.available !== false && typeof m.price === "number") ? formatVND(m.price) : "Liên hệ báo giá"}</strong><br/>
                <small style="color:var(--success);">Xem chi tiết →</small>
              </div>
            </button>
          `).join("");
          p4SearchDropdown.querySelectorAll(".live-search-item").forEach((el) => {
            el.addEventListener("click", () => {
              p4State.activeDetailSku = el.dataset.sku;
              p4SearchDropdown.style.display = "none";
              renderStorefrontView();
              openDetailPanel();
            });
          });
        }
        p4SearchDropdown.style.display = "block";
      }, 300);
    });

    document.addEventListener("click", (e) => {
      if (!e.target.closest(".live-search-wrap")) {
        p4SearchDropdown.style.display = "none";
      }
      if (!e.target.closest("#nav-dropdown-wrap")) {
        closeMegaMenu();
      }
      if (!e.target.closest("#header-location-trigger")) {
        locTrigger?.classList.remove("open");
      }
    });

    document.getElementById("p4-filter-storage").addEventListener("change", (e) => {
      p4State.storage = e.target.value;
      renderStorefrontView();
    });
    document.getElementById("p4-filter-price").addEventListener("change", (e) => {
      p4State.priceRange = e.target.value;
      renderStorefrontView();
    });
    document.getElementById("p4-filter-sort").addEventListener("change", (e) => {
      p4State.sort = e.target.value;
      renderStorefrontView();
    });

    document.getElementById("btn-view-all-used")?.addEventListener("click", () => {
      p4State.series = "ALL";
      p4State.storage = "ALL";
      p4State.priceRange = "ALL";
      document.getElementById("p4-filter-storage").value = "ALL";
      document.getElementById("p4-filter-price").value = "ALL";
      renderStorefrontView();
      document.getElementById("p4-store-grid")?.scrollIntoView({ behavior: "smooth" });
    });

    document.getElementById("btn-p4-copy-url").addEventListener("click", () => {
      const qs = document.getElementById("p4-url-preview").textContent;
      const fullUrl = getBaseSiteUrl() + qs;
      copyText(fullUrl).then(() => showToast("Đã sao chép liên kết lựa chọn.")).catch(()=>showToast('Chưa sao chép được. Bạn có thể chia sẻ địa chỉ trang đang mở.'));
    });

    document.getElementById("btn-p4-clear-compare").addEventListener("click", () => {
      p4State.compareSkus = [];
      renderStorefrontView();
      showToast("⚖️ Đã xóa danh sách so sánh máy.");
    });

    document.getElementById("p4-inst-type").addEventListener("change", (e) => {
      p4State.instType = e.target.value;
      p4State.instSelected = true;
      renderStorefrontView();
    });
    document.getElementById("p4-inst-months").addEventListener("change", (e) => {
      p4State.instMonths = Number(e.target.value);
      p4State.instSelected = true;
      renderStorefrontView();
    });

    document.getElementById("btn-p4-apply-to-wizard").addEventListener("click", () => {
      state.touched = true;
      state.upgradeId = p4State.activeDetailSku;
      state.tradeId = "trade_up";
      if (!saveDraft()) return false;
      renderAll();
      goToStep(7);
      showToast("🔄 Đã chọn máy này làm mục tiêu lên đời trên Phiếu Định Giá!");
    });

    document.getElementById("btn-p4-order-zalo").addEventListener("click", () => {
      const activeItem = SHOP_UPGRADE_CATALOG.find((x) => x.id === p4State.activeDetailSku) || SHOP_UPGRADE_CATALOG[0];
      const calc = getCalculation();
      const tiDetail = getStoreTradeInDisplay(activeItem, calc);
      const hasPrice = !isPriceExpired() && activeItem.available !== false && typeof activeItem.price === "number";
      const orderLines = [
        `💬 TƯ VẤN MUA MÁY / LÊN ĐỜI - CHUNG TÍN APPLE - CT`,
        `• Máy quan tâm: ${activeItem.name}${p4State.selectedColorsBySku[activeItem.id] ? " - Màu chọn: " + p4State.selectedColorsBySku[activeItem.id] : ""} (${hasPrice ? formatVND(activeItem.price) : "Liên hệ báo giá"})`
      ];
      if (state.valuationCompleted) {
        orderLines.push(`• Kèm Phiếu Thu Cũ ${state.ticketCode} (${state.model} ${state.storage}): ${tiDetail.detailText}`);
      }
      if (p4State.instSelected && p4State.instMonths) {
        orderLines.push(`• Trả góp thẻ Techcombank: ${p4State.instMonths} tháng (tham khảo)`);
      }
      copyText(orderLines.join("\n")).then(() => {
        document.getElementById("zalo-modal").classList.add("open");
        clearTimeout(redirectTimer);
        redirectTimer = setTimeout(() => { window.location.href = CONFIG.ZALO_LINK; }, 1200);
      });
    });

    document.querySelectorAll("[data-scroll]").forEach((el) => {
      el.addEventListener("click", () => {
        const targetSel = el.getAttribute("data-scroll");
        const targetEl = targetSel ? document.querySelector(targetSel) : null;
        if (targetEl && targetSel === "#p4-product-detail-card") { p4State.showDetail = true; targetEl.style.display = ""; }
        if (targetEl && targetSel === "#p4-compare-section") { targetEl.style.display = ""; }
        closeMegaMenu();
        closeMobileDrawer();
        if (targetEl) targetEl.scrollIntoView({ behavior: "smooth" });
      });
    });

    document.getElementById("btn-header-jump-wizard").addEventListener("click", () => {
      setWizardExpanded(true);
      if (!state.touched) {
        state.currentStep = 1;
        renderWizardNavigation();
        document.getElementById("sec-wizard-dinh-gia")?.scrollIntoView({ behavior: "smooth", block: "start" });
        showToast("Anh/chị hãy chọn dòng máy trước nhé");
        return;
      }
      goToStep(7);
      document.getElementById("ticket-card")?.scrollIntoView({ behavior: "smooth" });
    });

    document.getElementById("btn-menu-open-legal").addEventListener("click", () => {
      closeMegaMenu();
      document.getElementById("legal-modal").classList.add("open");
    });

    document.getElementById("btn-drawer-open-legal")?.addEventListener("click", () => {
      closeMobileDrawer();
      document.getElementById("legal-modal").classList.add("open");
    });

    document.getElementById("btn-footer-open-legal")?.addEventListener("click", () => {
      document.getElementById("legal-modal").classList.add("open");
    });

    document.getElementById("btn-toggle-more-tradein").addEventListener("click", () => {
      showAllTradeInCards = !showAllTradeInCards;
      renderTradeInQuickGrid();
    });

    document.getElementById("btn-mid-promo-17pm")?.addEventListener("click", () => {
      setWizardExpanded(true);
      state.touched = true;
      state.tradeId = "trade_up";
      state.upgradeId = "up_17pm_256";
      if (!saveDraft()) return false;
      renderAll();
      document.getElementById("sec-wizard-dinh-gia")?.scrollIntoView({ behavior: "smooth", block: "start" });
      showToast("📱 Đã chọn lên đời iPhone 17 Pro Max 256GB – hãy định giá máy cũ của bạn!");
    });

    document.getElementById("btn-start-wizard")?.addEventListener("click", () => {
      openWizard("sec-wizard-dinh-gia");
    });
    document.getElementById("btn-collapse-wizard")?.addEventListener("click", () => {
      collapseWizard();
    });
    document.getElementById("btn-footer-tracking-privacy")?.addEventListener("click", () => {
      document.getElementById("legal-modal")?.classList.add("open");
    });

    window.addEventListener("pagehide", releaseTradeWriter);
    window.addEventListener("pageshow", () => { if (!tradeStorage.info().writer) claimTradeWriter(); });
    window.addEventListener("storage", event => {
      if ([tradeStorage.keys.draft,tradeStorage.keys.ticket,tradeStorage.keys.marker].includes(event.key) || event.key===null) {
        if(!tradeStorage.check()) blockTradeStorage("STORAGE_CHANGED_IN_ANOTHER_TAB");
      }
    });
    async function init() {
  initHeroSvgIllustrations();loadQuyTacData();loadProductsData();loadGiaHomNayData();
  detectInAppBrowser();restoreFromUrlOrDraft();restoreStoreFiltersFromUrl();initCaptcha();syncSeoAndSchema();renderAll();ctEnhance();
  renderTradeStorageStatus(); await claimTradeWriter();
  if(openedFromSharedTicketUrl===true)setWizardExpanded(true);
  let lastAge=evaluatePriceFreshness().status;
  const checkAge=()=>{const age=evaluatePriceFreshness().status;if(age!==lastAge){lastAge=age;renderAll();}updateCountdown();};
  setInterval(checkAge,1000);document.addEventListener('visibilitychange',checkAge);window.addEventListener('focus',checkAge);window.addEventListener('pageshow',checkAge);
  try{const [r,p,g]=await Promise.all(['quy-tac.json','products.json','gia.json'].map(u=>CTNet.json(u,{cache:'no-cache'},3500)));
    if(g.priceVersion!==CT_PUBLIC.priceVersion||g.ruleVersion!==CT_PUBLIC.ruleVersion)throw new Error('PRICE_VERSION_MISMATCH');
    loadQuyTacData(r);loadProductsData(p);loadGiaHomNayData(g);renderAll();
  }catch(e){const el=document.getElementById('ct-release-note');if(el)el.textContent='Liên hệ shop để kiểm tra giá mới nhất. Shop sẽ kiểm tra và xác nhận trước giao dịch.';}
  ctEnhance();
}

    init();
    Object.assign(window, {
      CONFIG,
      TRADE_IN_DATA,
      SHOP_UPGRADE_CATALOG,
      BELOW_FLOOR_TEXT,
      get state() { return state; },
      set state(v) { state = v; },
      get p4State() { return p4State; },
      set p4State(v) { p4State = v; },
      get heroIndex() { return heroIndex; },
      get heroPaused() { return heroPaused; },
      set heroPaused(v) { heroPaused = v; },
      goToStep,
      goToHeroSlide,
      getCalculation,
      calculateTradeIn,
      isPriceExpired,
      evaluatePriceFreshness,
      loadQuyTacData,
      loadProductsData,
      loadGiaHomNayData,
      syncSeoAndSchema,
      sendLeadIfConfigured,
      openWizard,
      collapseWizard,
      setWizardExpanded,
      renderReviewsSection,
      renderTrackingPrivacyNotice,
      renderAll,
      renderStorefrontView,
      renderTradeInQuickGrid,
      getProductImage,
      getModelImage,
      getModelColors,
      getModelColorImage
    });
  
    /* ════════ TRIỂN KHAI: domain, theo dõi, thông tin doanh nghiệp ════════ */
    (function ctDeployInit() {
      try {
        syncSeoAndSchema();
        renderTrackingPrivacyNotice();
        window.ctTrack = function (name, params) {
          try { if (window.gtag) window.gtag("event", name, params || {}); if (window.fbq) window.fbq("trackCustom", name, params || {}); } catch (e) {}
        };
        if (CONFIG.GA_ID) {
          const g = document.createElement("script"); g.async = true; g.src = "https://www.googletagmanager.com/gtag/js?id=" + encodeURIComponent(CONFIG.GA_ID);
          document.head.appendChild(g);
          window.dataLayer = window.dataLayer || []; window.gtag = function () { window.dataLayer.push(arguments); };
          window.gtag("js", new Date()); window.gtag("config", CONFIG.GA_ID);
        }
        if (CONFIG.META_PIXEL_ID) {
          !function (f, b, e, v, n, t, s2) { if (f.fbq) return; n = f.fbq = function () { n.callMethod ? n.callMethod.apply(n, arguments) : n.queue.push(arguments); }; if (!f._fbq) f._fbq = n; n.push = n; n.loaded = !0; n.version = "2.0"; n.queue = []; t = b.createElement(e); t.async = !0; t.src = v; s2 = b.getElementsByTagName(e)[0]; s2.parentNode.insertBefore(t, s2); }(window, document, "script", "https://connect.facebook.net/en_US/fbevents.js");
          window.fbq("init", CONFIG.META_PIXEL_ID); window.fbq("track", "PageView");
        }
        document.addEventListener("click", (ev) => {
          const a = ev.target.closest && ev.target.closest("a");
          if (!a) return;
          const h = a.getAttribute("href") || "";
          if (h.indexOf("zalo.me") > -1) window.ctTrack("contact_zalo");
          else if (h.indexOf("tel:") === 0) window.ctTrack("contact_phone");
        });
        const B = CONFIG.BUSINESS || {};
        const list = document.querySelector("#ct-footer .footer-col-list");
        if (list) {
          const isFakeVal = (v) => !v || /^(chưa đăng ký|chưa có|đang cập nhật|—|-)$/i.test(String(v).trim()); const add = (label, val, href) => { if (isFakeVal(val)) return; const li = document.createElement("li"); li.className = "ct-biz-line";
            const strong = document.createElement("strong"); strong.textContent = label + ": "; li.appendChild(strong);
            if (href) { const a = document.createElement("a"); a.href = href; a.target = "_blank"; a.rel = "noopener noreferrer"; a.textContent = val; li.appendChild(a); } else li.appendChild(document.createTextNode(val));
            list.appendChild(li); };
          add("Pháp nhân", B.legalName); add("Địa chỉ cửa hàng", B.address, B.mapUrl || ""); add("Mã số thuế", B.taxCode);
          add("Email", B.email, B.email ? "mailto:" + B.email : ""); add("Đăng ký kinh doanh", B.licenseNote);
        }
      } catch (e) { console.warn("ctDeployInit", e); }
    })();
  
function ctEnhance(){
 if(window.ctEnhanced)return;window.ctEnhanced=true;ctInitFilters();ctCustomerGate();ctLoadVerifiedInventory();
 document.addEventListener('error',e=>{if(e.target.tagName==='IMG')window.handleCtImageError(e.target);},true);
 document.getElementById('ct-send-backend')?.addEventListener('click',sendLeadIfConfigured);
 const search=document.getElementById('p4-live-search'),drop=document.getElementById('p4-search-dropdown');
 const key=e=>{const items=[...drop.querySelectorAll('[data-sku]')];if(e.key==='Escape'){drop.style.display='none';search.focus();return;}if(['ArrowDown','ArrowUp'].includes(e.key)&&items.length){e.preventDefault();const idx=items.indexOf(document.activeElement);items[idx<0?(e.key==='ArrowDown'?0:items.length-1):(idx+(e.key==='ArrowDown'?1:-1)+items.length)%items.length].focus();}if(e.key==='Enter'&&e.target.matches('[data-sku]')){e.preventDefault();e.target.click();}};
 search.addEventListener('keydown',key);drop.addEventListener('keydown',key);
 const announce=()=>search.setAttribute('aria-expanded',drop.style.display==='block'?'true':'false');new MutationObserver(announce).observe(drop,{attributes:true,attributeFilter:['style']});
 search.addEventListener('keydown',e=>{if(e.key==='Enter'&&e.target===search){e.preventDefault();clearTimeout(p4SearchDebounceTimer);p4State.searchQuery=search.value;renderStorefrontView();drop.style.display='none';document.getElementById('ct-catalog').focus({preventScroll:true});document.getElementById('ct-catalog').scrollIntoView({behavior:'smooth'});}});
 const imgFix=()=>document.querySelectorAll('img[src]').forEach(im=>{if(failedImageUrls.has(im.src)){im.removeAttribute('src');window.handleCtImageError(im);}});
 const obs=new MutationObserver(imgFix);obs.observe(document.getElementById('app-shell'),{childList:true,subtree:true});
 const ht=document.getElementById('header-hours-text');if(ht)ht.textContent='Tư vấn: '+CT_PUBLIC.hotlineDisplay;
 const lt=document.getElementById('header-location-tooltip');if(lt)lt.textContent='Liên hệ trước để xác nhận địa điểm và lịch hẹn.';
 for(const id of ['footer-address-line','footer-branches-list']){const el=document.getElementById(id);if(el)el.textContent='Liên hệ để xác nhận địa điểm và hình thức giao nhận';}
 const brand=document.querySelector('.brand-logo');if(brand)brand.setAttribute('aria-label','CHUNG TÍN APPLE');
}
// RC.2 customer layer: no cash, stock, or quote formulas are modified here.
function ctVerifiedUnits(productId){const snap=window.ctVerifiedInventory;return snap&&performance.now()<snap.deadline?snap.units.filter(u=>u.productId===productId):[];}
async function ctLoadVerifiedInventory(){
 const f=CT_PUBLIC.features||{};if(!CT_PUBLIC.leadEndpoint||!f.liveAcceptance||!f.policiesApproved||!f.orders)return;
 const requestedAt=performance.now();window.ctVerifiedInventory=null;
 try{const requestId=crypto.randomUUID(),r=await CTNet.json(CT_PUBLIC.leadEndpoint,{method:'POST',headers:{'Content-Type':'text/plain;charset=UTF-8'},body:JSON.stringify({schemaVersion:2,action:'catalog',requestId,data:{}})},10000);
 if(!r||r.schemaVersion!==2||r.requestId!==requestId||r.status!=='OK'||!r.data||r.data.priceVersion!==CT_PUBLIC.priceVersion||r.data.ordersEnabled!==true||!Array.isArray(r.data.units))return;
 const ttl=Math.min(60000,Date.parse(r.data.validUntil)-Date.parse(r.serverTime));if(!Number.isFinite(ttl)||ttl<=0)return;
 // Conservatively deduct the entire transport interval, never renew a server lease on receipt.
 const deadline=requestedAt+ttl,remaining=deadline-performance.now();if(remaining<=0)return;
 const snapshot={units:r.data.units,deadline};window.ctVerifiedInventory=snapshot;
 setTimeout(()=>{if(window.ctVerifiedInventory===snapshot){window.ctVerifiedInventory=null;renderStorefrontView();}},remaining);
 }catch(e){window.ctVerifiedInventory=null;}
 finally{renderStorefrontView();} // No confirmed response means no verified-stock claim.
}

function ctFilterStatus(count){
 const n=document.getElementById('ct-result-count');if(n)n.textContent=count+' mẫu iPhone phù hợp';
 const box=document.getElementById('ct-active-filters');if(!box)return;box.replaceChildren();
 const labels={series:'Dòng',model:'Phiên bản',storage:'Dung lượng',priceRange:'Giá',searchQuery:'Tìm kiếm',group:'Loại máy',color:'Màu',condition:'Tình trạng',battery:'Pin',stock:'Tồn đã xác minh'};
 const friendly={PRO_MAX:'Pro Max',PRO:'Pro',PLUS:'Plus',STANDARD:'Tiêu chuẩn',MINI:'mini',AIR:'Air',SE:'SE',UNDER_15:'Dưới 15 triệu',FROM_15_22:'15–22 triệu',OVER_22:'Trên 22 triệu',VERIFIED:'Có chiếc đã xác minh',new:'Mới',used:'Đã sử dụng'};
 Object.entries(labels).forEach(([key,label])=>{const v=p4State[key];if(!v||v==='ALL')return;const button=document.createElement('button');button.type='button';button.textContent=label+': '+(friendly[v]||v)+(key==='battery'?'% trở lên':'')+' ×';button.setAttribute('aria-label','Xóa bộ lọc '+label);button.onclick=()=>{p4State[key]=key==='searchQuery'?'':'ALL';ctSyncFilterFields();renderStorefrontView();document.getElementById('ct-filter-panel').querySelector('summary').focus();};box.append(button);});
 if(!count){const empty=document.createElement('div');empty.className='rc3a-empty';const h=document.createElement('h3');h.textContent='Chưa tìm thấy iPhone phù hợp';const p=document.createElement('p');p.textContent=isPriceExpired()&&p4State.priceRange!=='ALL'?'Giá cần được cập nhật. Bỏ lọc giá để xem mẫu máy, hoặc nhắn shop nhận giá mới nhất.':'Thử bỏ bớt điều kiện để xem thêm mẫu máy. Shop sẽ kiểm tra chiếc phù hợp khi bạn liên hệ.';const reset=document.createElement('button');reset.type='button';reset.textContent='Xóa bộ lọc';reset.onclick=()=>document.getElementById('ct-clear-filters').click();const a=document.createElement('a');a.href=CT_PUBLIC.zaloUrl;a.target='_blank';a.rel='noopener noreferrer';a.textContent='Nhắn Zalo cho shop ↗';empty.append(h,p,reset,a);box.append(empty);}
 ctSyncFilterFields();
}
function ctSyncPhysicalFilterOptions(){
 const snap=window.ctVerifiedInventory,units=snap&&performance.now()<snap.deadline?snap.units:[];
 ['color','condition'].forEach(k=>{const el=document.getElementById('ct-filter-'+k);if(!el)return;
  const values=new Set(SHOP_UPGRADE_CATALOG.map(p=>p[k==='condition'?'cond':k]).filter(Boolean));
  units.filter(u=>u.status==='READY').forEach(u=>{if(u[k])values.add(u[k]);});
  if(p4State[k]&&p4State[k]!=='ALL')values.add(p4State[k]);
  const sorted=[...values].sort(),signature=JSON.stringify(sorted);
  if(el.dataset.options!==signature){const selected=p4State[k]||'ALL';el.replaceChildren(new Option(k==='color'?'Màu: Tất cả':'Tình trạng: Tất cả','ALL'));sorted.forEach(v=>el.append(new Option(v,v)));el.value=selected;el.dataset.options=signature;}
 });
}
function ctSyncFilterFields(){ctSyncPhysicalFilterOptions();const map={storage:'p4-filter-storage',priceRange:'p4-filter-price',sort:'p4-filter-sort',searchQuery:'p4-live-search'};['model','group','color','condition','battery','stock'].forEach(k=>map[k]='ct-filter-'+k);Object.entries(map).forEach(([k,id])=>{const el=document.getElementById(id);if(el&&document.activeElement!==el)el.value=p4State[k]||(k==='searchQuery'?'':'ALL');});}
function ctInitFilters(){
 ['color','condition'].forEach(k=>{const el=document.getElementById('ct-filter-'+k),field=k==='condition'?'cond':k;[...new Set(SHOP_UPGRADE_CATALOG.map(p=>p[field]).filter(Boolean))].sort().forEach(v=>{const o=document.createElement('option');o.value=v;o.textContent=v;el.append(o);});});
 ['model','group','color','condition','battery','stock'].forEach(k=>{p4State[k]=p4State[k]||'ALL';document.getElementById('ct-filter-'+k).addEventListener('change',e=>{p4State[k]=e.target.value;renderStorefrontView();});});
 document.getElementById('ct-clear-filters').onclick=()=>{Object.assign(p4State,CTCatalog.defaults);ctSyncFilterFields();document.getElementById('p4-live-search').value='';document.getElementById('p4-search-dropdown').style.display='none';renderStorefrontView();};
 const panel=document.getElementById('ct-filter-panel');panel.open=false;document.getElementById('ct-close-filters').onclick=()=>{panel.open=false;panel.querySelector('summary').focus();};ctSyncFilterFields();ctFilterStatus(getFilteredStoreCatalog().length);
 document.getElementById('ct-catalog').setAttribute('tabindex','-1');
}
function ctCustomerGate(){
 const enabled=CT_PUBLIC.leadEndpoint&&CT_PUBLIC.features.leads&&CT_PUBLIC.features.liveAcceptance&&CT_PUBLIC.features.policiesApproved;
 const entry=document.querySelector('.ct-backend-entry');if(entry&&!enabled){entry.hidden=true;const wrap=document.createElement('div');wrap.className='notice';const p=document.createElement('p');p.textContent='Cần shop xem giúp tình trạng máy? Sao chép phiếu, rồi gửi Zalo để được tư vấn trực tiếp.';const a=document.createElement('a');a.href=CT_PUBLIC.zaloUrl;a.target='_blank';a.rel='noopener noreferrer';a.className='button';a.textContent='Chat Zalo ngay';wrap.append(p,a);entry.after(wrap);}
 document.querySelectorAll('[data-customer-feature]').forEach(el=>{el.hidden=!(CT_PUBLIC.leadEndpoint&&CT_PUBLIC.features.liveAcceptance&&CT_PUBLIC.features.policiesApproved&&CT_PUBLIC.features[el.dataset.customerFeature]);});
 // Focus stays inside visible dialogs; Escape closes them using existing close buttons.
 document.addEventListener('keydown',e=>{const dialog=document.querySelector('.modal-backdrop.open .modal-content, .ct-mobile-drawer.open');if(!dialog)return;const list=[...dialog.querySelectorAll('a[href],button,input,select,textarea,[tabindex="0"]')].filter(x=>!x.disabled&&x.getClientRects().length);if(e.key==='Tab'&&list.length){const first=list[0],last=list[list.length-1];if(e.shiftKey&&document.activeElement===first){e.preventDefault();last.focus();}else if(!e.shiftKey&&document.activeElement===last){e.preventDefault();first.focus();}}});
}

