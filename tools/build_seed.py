"""Build seed/seed.json for the CROWN EmDash site (EN default, ZH, KM)."""
import json, copy, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from content_products import PRODUCTS, L

ROOT = os.path.dirname(os.path.dirname(__file__))
TEMPLATE = json.load(open(os.path.join(ROOT, "tools", "template-seed.json")))
LOCALES = ["en", "zh", "km"]
PFX = {"en": "", "zh": "/zh", "km": "/km"}
IMG = "https://cacrown.com/images/"
PHONE = "+855 98 297 686"
TG = "https://t.me/cacrown"
EMAIL = "winboy8808@gmail.com"

def u(loc, path):
    return PFX[loc] + path if path != "/" else (PFX[loc] + "/" if PFX[loc] else "/")

def media(url, alt, filename):
    return {"$media": {"url": url, "alt": alt, "filename": filename}}

_k = [0]
def key():
    _k[0] += 1
    return f"k{_k[0]}"

def pt(paragraphs):
    return [{"_type": "block", "_key": key(), "style": "normal", "markDefs": [],
             "children": [{"_type": "span", "_key": key(), "text": p, "marks": []}]} for p in paragraphs]

# ---------------------------------------------------------------- strings
T = {
 "hero.tag": L("CROWN SMARTDOOR & CLEANROOM", "皇冠智能门 · 洁净室工程", "CROWN ទ្វារឆ្លាតវៃ & សម្ភារៈបន្ទប់ស្អាត"),
 "hero.title": L("SmartDoor & CleanRoom Solutions", "智能感应门与洁净室解决方案", "ទ្វារឆ្លាតវៃ & ដំណោះស្រាយបន្ទប់ស្អាត"),
 "hero.subtitle": L("Automatic doors, glass, cleanroom doors, operating rooms and cleanroom HVAC — supplied and installed by one team in Phnom Penh.",
                    "自动门、玻璃工程、洁净门、手术室与洁净空调——金边本地团队一站式供货与安装。",
                    "ទ្វារស្វ័យប្រវត្តិ កញ្ចក់ ទ្វារបន្ទប់ស្អាត បន្ទប់វះកាត់ និងម៉ាស៊ីនត្រជាក់បន្ទប់ស្អាត — ផ្គត់ផ្គង់ និងដំឡើងដោយក្រុមតែមួយនៅភ្នំពេញ។"),
 "hero.explore": L("Explore Products", "浏览产品", "មើលផលិតផល"),
 "hero.quote": L("Request a Quote", "索取报价", "ស្នើសម្រង់តម្លៃ"),
 "stats.title": L("A decade of clean, controlled spaces", "十余年洁净工程经验", "បទពិសោធន៍ជាងមួយទសវត្សរ៍"),
 "stats": [("10+", L("Years Experience","年行业经验","ឆ្នាំបទពិសោធន៍")), ("500+", L("Projects Completed","完成项目","គម្រោងរួចរាល់")),
           ("50+", L("Product Types","产品类型","ប្រភេទផលិតផល")), ("100+", L("Satisfied Clients","满意客户","អតិថិជនពេញចិត្ត"))],
 "products.label": L("OUR PRODUCTS", "产品中心", "ផលិតផលរបស់យើង"),
 "products.title": L("Complete Cleanroom & Door Systems", "完整洁净室与门系统", "ប្រព័ន្ធបន្ទប់ស្អាត និងទ្វារពេញលេញ"),
 "products.subtitle": L("From entrance to interior — everything your controlled environment needs.", "从入口到室内——满足受控环境的全部需求。", "ចាប់ពីទ្វារចូល ដល់ផ្នែកខាងក្នុង — គ្រប់យ៉ាងដែលបរិស្ថានត្រួតពិនិត្យត្រូវការ។"),
 "solutions.label": L("INDUSTRIES", "行业方案", "ឧស្សាហកម្ម"),
 "solutions.title": L("Solutions for Every Sector", "面向各行业的解决方案", "ដំណោះស្រាយសម្រាប់គ្រប់វិស័យ"),
 "solutions.subtitle": L("Tailored cleanroom and door systems across diverse industries.", "为不同行业量身定制的洁净室与门系统。", "ប្រព័ន្ធបន្ទប់ស្អាត និងទ្វារតាមវិស័យផ្សេងៗគ្នា។"),
 "solutions": [
   ("shield", L("Pharmaceutical","制药行业","ឱសថ"), L("GMP-compliant cleanrooms for drug manufacturing, packaging, and quality control laboratories.","符合 GMP 标准的洁净室，用于药品生产、包装及质量控制实验室。","បន្ទប់ស្អាតតាមស្តង់ដារ GMP សម្រាប់ការផលិតឱសថ ការវេចខ្ចប់ និងមន្ទីរពិនិត្យគុណភាព។")),
   ("heart", L("Medical & Hospital","医疗与医院","វេជ្ជសាស្ត្រ និងមន្ទីរពេទ្យ"), L("Operating theaters, ICUs, isolation wards, and sterile corridors with hermetic door systems.","手术室、ICU、隔离病房及无菌走廊，配备气密门系统。","បន្ទប់វះកាត់ ICU ពេទ្យឈ្មោះដែលមានការរោគបង្ក និងវិថីស្អាត ជាមួយប្រព័ន្ធទ្វារបិទជិត។")),
   ("zap", L("Electronics","电子行业","អេឡិចត្រូនិក"), L("Semiconductor and PCB manufacturing facilities requiring ultra-low particle environments.","半导体与 PCB 制造车间，要求超低粒子环境。","សហគ្រាសសិកាសែមីកុនដាក់ទ័រ និង PCB ដែលត្រូវការបរិស្ថានភាគល្អិតទាបបំផុត។")),
   ("leaf", L("Food Industry","食品行业","ឧស្សាហកម្មអាហារ"), L("Hygienic processing zones, packaging areas, and cold storage with food-grade panel systems.","卫生加工区、包装区与冷库，采用食品级板材系统。","តំបន់ការ៉្ញកម្មសុវត្ថិភាព តំបន់វេចខ្ចប់ និងឃ្លាំងត្រជាក់ ជាមួយប្រព័ន្ធបន្ទះថ្នាក់អាហារ។")),
   ("gauge", L("Laboratories","实验室","មន្ទីរពិសោធន៍"), L("Research, biosafety, and testing labs with controlled environments and containment systems.","科研、生物安全及检测实验室，配受控环境与隔离系统。","មន្ទីរស្រាវ៉ា សុវត្ថិភាពជីវៈវិទ្យា និងការធ្វើតេស្ត ជាមួយបរិស្ថានត្រួតពិនិត្យ និងប្រព័ន្ធបិទជិត។")),
   ("building", L("Commercial Buildings","商业建筑","អគារពាណិជ្ជកម្ម"), L("Automatic doors and glass for malls, hotels, banks and office lobbies.","商场、酒店、银行与写字楼大堂的自动门与玻璃工程。","ទ្វារស្វ័យប្រវត្តិ និងកញ្ចក់សម្រាប់ផ្សារទំនើប សណ្ឋាគារ ធនាគារ និងការិយាល័យ។")),
 ],
 "about.label": L("ABOUT CROWN", "关于 CROWN", "អំពី CROWN"),
 "about.title": L("Engineering Clean Environments Since Day One", "从创立起便专注洁净环境工程", "វិស្វកម្មបរិស្ថានស្អាតចាប់ពីថ្ងៃដំបូង"),
 "about.desc1": L("CROWN is a specialized manufacturer and supplier of automatic sensor doors and cleanroom materials. Based in Phnom Penh, Cambodia, we serve pharmaceutical, medical, electronics, and food industries with products that meet international cleanroom standards.",
                  "CROWN 是自动感应门与洁净室材料的专业制造商与供应商。总部位于柬埔寨金边，服务制药、医疗、电子、食品等行业，产品符合国际洁净室标准。",
                  "CROWN គឺជាអ្នកផលិត និងអ្នកផ្គត់ផ្គង់ទ្វារឆ្លាតវៃស្វ័យប្រវត្តិ និងសម្ភារៈបន្ទប់ស្អាត។ មានទីតាំងនៅភ្នំពេញ ប្រទេសកម្ពុជ យើងបម្រើឧស្សាហកម្មឱសថ វេជ្ជសាស្ត្រ អេឡិចត្រូនិក និងអាហារូបកម្ម ជាមួយផលិតផលដែលត្រូវនឹងស្តង់ដារបន្ទប់ស្អាតអន្តរជាតិ។"),
 "about.desc2": L("From hermetic doors to sandwich panels, air showers to HEPA filtration systems — we deliver integrated solutions that control contamination, maintain pressure differentials, and ensure operational safety.",
                  "从气密门到夹芯板、从风淋室到高效过滤系统——我们提供集成解决方案，控制污染、维持压差、确保运行安全。",
                  "ចាប់ពីទ្វារបិទជិត រហូតដល់បន្ទះសងវ៉្ញ ផ្ទះខ្យល់ រហូតដល់ប្រព័ន្ធបំបូន HEPA — យើងផ្តល់ដំណោះស្រាយបង្កប់ដែលត្រួតពិនិត្យការពាលី ថែរក្សាពុះទាន់សម្ពាធ និងធានាសុវត្ថិភាពប្រតិបត្តិការ។"),
 "about.points": L(["ISO Certified","Custom Fabrication","Professional Installation","After-Sales Service"], ["ISO 认证","定制加工","专业安装","售后服务"], ["វិញ្ញាបនប័ត្រ ISO","ការផលិតតាមការកំណត់","ការដំឡើងដែលមានវិជ្ជាជីវៈ","សេវាក្រោយការលក់"]),
 "features.label": L("WHY CROWN", "为何选择 CROWN", "ហេតុអ្វីជ្រើស CROWN"),
 "features.title": L("Built on Trust, Engineered to Last", "以信任为基，以品质铸久", "សាងសង់លើទំនុកចិត្ត រចនាសម្រាប់អាយុកាលយូរ"),
 "features.subtitle": L("Every project benefits from our commitment to quality, precision, and long-term partnership.", "每个项目都受益于我们对品质、精准与长期合作的承诺。", "គម្រោងនីមួយមានផលចំណេញពីការប្តេជ្ញាចិត្តរបស់យើងចំពោះគុណភាព ភាពជាក់ស្តែង និងភាពជួងមិត្តយូរអង្វែង។"),
 "features": [
   ("building", L("Factory Direct","厂家直供","ផ្គត់ផ្គង់ពីរោងចក្រផ្ទាល់"), L("Factory-direct supply chain — same quality, better pricing, shorter lead time.","工厂直营，砍掉冗余供应链，同等质量价格更优、交期更短。","ផ្គត់ផ្គង់ពីរោងចក្រផ្ទាល់ — គុណភាពដូចគ្នា តម្លៃល្អជាង និងរយៈពេលរង់ចាំខ្លីជាង។")),
   ("check", L("Custom Fabrication","按需定制","ការកំណត់តាមតម្រូវការ"), L("Nearly 100 product specs — custom sizes, thickness, colors, and opening modes on request.","近百种产品规格，支持定尺、定厚、定制颜色与开启方式。","គ្រប់ជិត 100 ប្រភេទផលិតផល — កំណត់ទំហំ កម្រាស់ ពណ៌ និងរបៀបបើកតាមតម្រូវការ។")),
   ("star", L("Rich Experience","丰富经验","បទពិសោធន៍ជ្រៅជ្រី"), L("Hundreds of projects across pharma, medical, electronics, and food industries.","服务制药、医疗、电子、食品等行业，数百个项目交付经验。","រាប់រយគម្រោងក្នុងវិស័យឱសថ វេជ្ជសាស្ត្រ អេឡិចត្រូនិក និងអាហារូបត្ថម្ភ។")),
   ("users", L("Worry-Free After-Sales","无忧售后","ការគាំទ្រក្រោយការលក់ដោយស្ងប់ស្ងាត់ចិត្ត"), L("Professional engineers for installation, commissioning, maintenance, and spare parts.","专业工程师团队提供安装、调试、维护与备件支持。","វិស្វករជំនាញសម្រាប់ការដំឡើង ការកំណត់ ការថែរក្សា និងផ្នែកបន្ថែម។")),
 ],
 "news.label": L("NEWS CENTER", "新闻中心", "មជ្ឈមណ្ឌលព័ត៌មាន"),
 "news.title": L("Industry Insights & Updates", "行业资讯与动态", "ព័ត៌មានឧស្សាហកម្ម និងភាពជឿនលឿន"),
 "news.subtitle": L("Practical knowledge on cleanroom design, doors, and maintenance.", "洁净室设计、自动门与维护保养的实用知识。", "ចំណេះដឹងអនុវត្តន៍អំពីការរចនាបន្ទប់ស្អាត ទ្វារស្វ័យប្រវត្តិ និងការថែរក្សា។"),
 "cta.title": L("Have a Project in Mind?", "有项目需要咨询？", "មានគម្រោងក្នុងចិត្តមែនទេ?"),
 "cta.desc": L("Tell us about your cleanroom or automatic door requirements — our team will respond within 24 hours.", "告诉我们您的洁净室或自动门需求——我们的团队将在 24 小时内回复。", "ប្រាប់យើងពីតម្រូវការបន្ទប់ស្អាត ឬទ្វារស្វ័យប្រវត្តិរបស់អ្នក — ក្រុមការងាររបស់យើងនឹងឆ្លើយតបក្នុងរយៈពេល 24 ម៉ោង។"),
 "cta.button": L("Get a Free Quote", "获取免费报价", "ស្នើសុំសម្រង់តម្លៃដោយឥតគិតថ្លៃ"),
 "contact.label": L("GET IN TOUCH", "联系我们", "ទាក់ទងយើង"),
 "contact.title": L("Let's Build Your Clean Environment", "共同构建您的洁净环境", "សាងសង់បរិស្ថានស្អាតរបស់អ្នករួមគ្នា"),
 "contact.subtitle": L("Tell us about your project — we'll respond within 24 hours.", "告诉我们您的项目——我们将在 24 小时内回复。", "ប្រាប់យើងអំពីគម្រោងរបស់អ្នក — យើងនឹងឆ្លើយតបក្នុងរយៈពេល 24 ម៉ោង។"),
 "contact.phone": L("Phone", "电话", "ទូរស័ព្ទ"),
 "contact.telegram": L("Telegram", "Telegram", "Telegram"),
 "contact.tgDesc": L("Fastest way to reach our sales team.", "联系销售团队最快的方式。", "វិធីលឿនបំផុតដើម្បីទាក់ទងក្រុមលក់។"),
 "contact.phoneDesc": L("Mon - Sat: 8:00 - 17:00", "周一至周六：8:00 - 17:00", "ច័ន្ទ - សៅរ៍: 8:00 - 17:00"),
 "contact.email": L("Email", "邮箱", "អ៊ីមែល"),
 "contact.emailDesc": L("Drawings, specifications and quotations.", "图纸、规格与报价资料。", "ប្លង់ លក្ខណៈបច្ចេកទេស និងសម្រង់តម្លៃ។"),
 "contact.address": L("Address", "地址", "អាសយដ្ឋាន"),
 "contact.addressVal": L("C51, Dingfeng Market, Phnom Penh", "金边鼎丰市场 C51", "C51, Dingfeng Market, Phnom Penh"),
 "contact.map": L("Open in Google Maps", "在谷歌地图中打开", "បើកក្នុង Google Maps"),
 "inquiry.title": L("Send an Inquiry", "发送询盘", "ផ្ញើសំណួរ"),
 "inquiry.subtitle": L("Share your project details and we'll reply with a proposal.", "留下项目信息，我们会回复方案与报价。", "ចែករំលែកព័ត៌មានគម្រោង យើងនឹងឆ្លើយតបជាមួយសំណើ។"),
}

NEWS = [
  ("cleanroom-panels-guide", "2025-08-18", L("How to Choose the Right Cleanroom Panels","如何为洁净室选择合适的洁净板材","របៀបជ្រើសរើសបន្ទះបន្ទប់ស្អាតត្រឹមត្រូវ"),
   L("Core material, surface coating, and fire rating — the three key factors when selecting sandwich panels for pharma and food cleanrooms.","芯材、面涂层与防火等级——制药和食品洁净室选择夹芯板的三大关键因素。","សម្ភារៈស្នូល ការលាបផ្ទៃ និងកម្រិតប្រឆាំងភ្លើង — កត្តាសំខាន់ទាំងបីក្នុងការជ្រើសរើសបន្ទះសម្រាប់បន្ទប់ស្អាតឱសថ និងអាហារ។"),
   L(["Cleanroom wall panels are the backbone of your controlled environment. The core material determines insulation, fire resistance, and structural rigidity — EPS is economical, PIR/PU offers better insulation, and rock wool provides superior fire ratings for stricter building codes.","Surface coating matters just as much: cleanrooms handling chemicals or frequent washdowns should use galvanized steel with anti-corrosion finishes, while pharmaceutical facilities often prefer powder-coated or stainless-steel surfaces for easy validation. Always verify the panel's fire rating matches your local regulations before purchase."],
     ["洁净室墙板是受控环境的骨架。芯材决定保温、防火与结构强度——EPS 经济实惠，PIR/PU 保温更佳，岩棉则提供更高的防火等级，满足更严格的建筑规范。","表面涂层同样关键：处理化学品或频繁冲洗的洁净室应选用带防腐蚀涂层的镀锌钢板，而制药设施常偏好粉末涂层或不锈钢表面，便于验证。购买前务必确认板材防火等级符合当地法规。"],
     ["បន្ទះជញ្ជាំងបន្ទប់ស្អាតជាឆ្អឹងខ្នងនៃបរិស្ថានគ្រប់គ្រងរបស់អ្នក។ សម្ភារៈស្នូលកំណត់អ៊ីសូឡង់ ការប្រឆាំងភ្លើង និងភាពរឹងមាំ — EPS ថោកសមរម្យ PIR/PU អ៊ីសូឡង់ល្អជាង រីឯរ៉ុកវូល (rock wool) ផ្តល់កម្រិតប្រឆាំងភ្លើងខ្ពស់ជាងសម្រាប់តម្រូវការសំណង់តឹងរឹង។","ការលាបផ្ទៃក៏សំខាន់ដូចគ្នា៖ បន្ទប់ស្អាតដែលប្រើសារធាតុគីមី ឬលាងញឹកញាប់គួរប្រើដែកស័ង្កសីដែលមានថ្នាំការពារច្រេះ រីឯរោងចក្រឱសថច្រើនចូលចិត្តផ្ទៃលាបម្សៅ ឬដែកអ៊ីណុកសម្រាប់ងាយស្រួលក្នុងការធ្វើវាលីដាស្យុង។ ត្រូវប្រាកដថាកម្រិតប្រឆាំងភ្លើងរបស់បន្ទះត្រូវនឹងច្បាប់ក្នុងតំបន់របស់អ្នកមុនពេលទិញ។"])),
  ("iso-14644-classes", "2025-08-12", L("ISO 14644 Cleanroom Classes Explained","ISO 14644 洁净室等级详解","ការពន្យល់ពីកម្រិតបន្ទប់ស្អាត ISO 14644"),
   L("From ISO 5 to ISO 8 — what the class numbers mean, how they are measured, and how to choose the right level for your process.","从 ISO 5 到 ISO 8——等级数字的含义、测量方法，以及如何为您的工艺选择正确的级别。","ពី ISO 5 ដល់ ISO 8 — អត្ថន័យនៃលេខកម្រិត វិធីវាស់ និងរបៀបជ្រើសរើសកម្រិតត្រឹមត្រូវសម្រាប់ដំណើរការរបស់អ្នក។"),
   L(["Cleanroom classifications are defined by the ISO 14644 standard, which sets the maximum allowable concentration of airborne particles per cubic meter. An ISO 5 room permits only 3,520 particles of 0.5 μm or larger per cubic meter, while an ISO 8 room permits 3,520,000 — a thousand-fold difference.","Before designing a cleanroom, determine the class your process actually requires. Pharmaceutical filling typically needs ISO 5-7, while general electronics assembly often works well at ISO 7-8. Choosing a stricter class than necessary significantly increases construction and operating costs."],
     ["洁净室等级由 ISO 14644 标准定义，按每立方米空气中允许的最大颗粒物浓度衡量。ISO 5 级房间每立方米仅允许 3,520 个 ≥0.5μm 颗粒，而 ISO 8 级允许 3,520,000 个——相差一千倍。","设计洁净室前，先确定您的工艺实际需要的等级。制药灌装通常需要 ISO 5-7，一般电子组装在 ISO 7-8 即可。选择比实际更严格的等级会显著增加建设与运行成本。"],
     ["កម្រិតបន្ទប់ស្អាតត្រូវបានកំណត់ដោយស្តង់ដារ ISO 14644 ដែលកំណត់បរិមាណអតិបរិមានៃភាគល្អិតក្នុងអាកាសក្នុងមួយម៉ែត្រគូប។ បន្ទប់ ISO 5 អនុញ្ញាតត្រឹមតែ 3,520 ភាគល្អិត ≥0.5μm ក្នុងមួយ m³ រីឯ ISO 8 អនុញ្ញាត 3,520,000 — ខុសគ្នាមួយពាន់ដង។","មុនពេលរចនាបន្ទប់ស្អាត ត្រូវកំណត់កម្រិតដែលដំណើរការរបស់អ្នកពិតជាត្រូវការ។ ការជ្រើសរើសកម្រិតតឹងរឹងជាងតម្រូវការនឹងបង្កើនថ្លៃសាងសង់ និងប្រតិបត្តិការយ៉ាងច្រើន។"])),
  ("automatic-door-maintenance", "2025-08-05", L("Automatic Door Maintenance: 5 Essential Tips","自动感应门维护保养五大要点","ការថែរក្សាទ្វារស្វ័យប្រវត្តិ៖ គន្លឹះសំខាន់ 5"),
   L("Sensor calibration, rail lubrication, and seal inspection — simple routines that keep your automatic doors running smoothly for years.","传感器校准、导轨润滑与密封条检查——让自动门多年顺滑运行的简单日常。","ការកំណត់ឧបករណ៍ចាប់សញ្ញា ការរំលឹករនាំ និងការពិនិត្យស៊ីល — ទម្លាប់សាមញ្ញដែលធ្វើឱ្យទ្វារស្វ័យប្រវត្តិដំណើរការរលូនច្រើនឆ្នាំ។"),
   L(["Automatic doors work hard every day, but a few simple routines keep them reliable for years. First, clean and calibrate motion sensors monthly — dust buildup is the most common cause of doors failing to open. Second, lubricate the overhead rail every 2-3 months with a silicone-based lubricant; never use oil-based products that attract dust.","Third, inspect rubber seals and brushes for wear, replacing them before gaps form. Fourth, check safety sensors and emergency batteries quarterly. Finally, listen for unusual motor noises — they usually signal worn belts that are far cheaper to replace early."],
     ["自动门每天都在高强度工作，但几个简单的习惯能让它多年可靠运行。首先，每月清洁并校准感应器——灰尘堆积是门无法开启最常见的原因。其次，每 2-3 个月用硅基润滑剂润滑顶部导轨，切勿使用会吸附灰尘的油性产品。","第三，检查橡胶密封条与毛刷的磨损情况，在出现缝隙前更换。第四，每季度检查安全传感器与应急电池。最后，留意电机异响——通常意味着皮带磨损，早期更换成本低得多。"],
     ["ទ្វារស្វ័យប្រវត្តិធ្វើការងារធ្ងន់រាល់ថ្ងៃ ប៉ុន្តែទម្លាប់សាមញ្ញមួយចំនួនធ្វើឱ្យវាអាចទុកចិត្តបានច្រើនឆ្នាំ។ ទីមួយ សម្អាត និងកំណត់ឧបករណ៍ចាប់ចលនារៀងរាល់ខែ — ធូលីកកកុញជាមូលហេតុទូទៅបំផុតដែលធ្វើឱ្យទ្វារមិនបើក។ ទីពីរ រំលឹករនាំលើរៀងរាល់ 2-3 ខែម្តង ដោយប្រើទឹករំអិលស៊ីលីកុន មិនត្រូវប្រើផលិតផលប្រេងដែលទាក់ទាញធូលីឡើយ។","ទីបី ពិនិត្យស៊ីលកៅស៊ូ និងជក់ ជំនួសមុនពេលមានគម្លាត។ ទីបួន ពិនិត្យឧបករណ៍ចាប់សញ្ញាសុវត្ថិភាព និងថ្មសង្គ្រោះបន្ទាន់រៀងរាល់ត្រីមាស។ ចុងក្រោយ ស្តាប់សំឡេងម៉ូទ័រខុសប្រក្រតី — ជាធម្មតាវាបង្ហាញពីខ្សែក្រវ៉ាត់អស់ ដែលតម្លៃជំនួសថោកជាងបើផ្លាស់ប្តូរឆាប់។"])),
  ("hospital-lab-door-guide", "2025-07-30", L("Automatic Doors for Hospitals and Laboratories: A Buying Guide","医院与实验室自动门选型指南","មគ្គុទ្ទេសក៍ជ្រើសរើសទ្វារស្វ័យប្រវត្តិសម្រាប់មន្ទីរពេទ្យ និងមន្ទីរពិសោធន៍"),
   L("Hermetic sealing, hands-free operation, and safety sensors — the key features to compare when choosing automatic doors for medical and laboratory environments.","气密密封、无接触操作与安全传感器——为医疗和实验室环境选择自动门时需要对比的关键特性。","ការបិទជិតដោយខ្យល់ ការប្រតិបត្តិដោយគ្មានការប៉ះ និងឧបករណ៍ចាប់សញ្ញាសុវត្ថិភាព — លក្ខណៈសំខាន់ដែលត្រូវប្រៀបធៀបពេលជ្រើសរើសទ្វារស្វ័យប្រវត្តិសម្រាប់មន្ទីរពេទ្យ និងមន្ទីរពិសោធន៍។"),
   L(["Hospitals and laboratories demand doors that prevent cross-contamination and keep air pressure differentials stable. Hermetic automatic doors with EPDM gaskets seal completely when closed, maintaining the positive or negative pressure required by isolation wards and labs.","Look for touchless activation (motion sensors or knee switches), low-noise operators for patient comfort, and safety features such as anti-finger-trap sensors and emergency release functions. Fire-rated options are essential for corridors and escape routes."],
     ["医院和实验室要求门能防止交叉污染并保持气压差稳定。带 EPDM 密封条的气密自动门关闭时完全密封，维持隔离病房和实验室所需的正压或负压。","应选择无接触开启（运动传感器或膝部开关）、低噪音电机（提升患者舒适度），以及防夹手传感器、紧急逃生功能等安全配置。走廊和疏散通道场合还应选用防火等级产品。"],
     ["មន្ទីរពេទ្យ និងមន្ទីរពិសោធន៍ត្រូវការទ្វារដែលការពារការចម្លងឆ្លង និងរក្សាសម្ពាធខ្យល់ឱ្យមានស្ថិរភាព។ ទ្វារស្វ័យប្រវត្តិបិទជិតជាមួយប្រដាប់ EPDM បិទយ៉ាងពេញលេញពេលបិទ រក្សាសម្ពាធវិជ្ជមាន ឬអវិជ្ជមានដែលត្រូវការដោយបន្ទប់ដាច់ដោយឡែក និងមន្ទីរពិសោធន៍។","គួរជ្រើសរើសការបើកដោយគ្មានការប៉ះ (ឧបករណ៍ចាប់ចលនា ឬកុងតាក់ជង្គង់) ម៉ូទ័រស្ងាត់សម្រាប់ការលួងលោមអ្នកជំងឺ និងលក្ខណៈសុវត្ថិភាពដូចជា ឧបករណ៍ការពារការគៀបម្រាម និងមុខងារបើកសង្គ្រោះបន្ទាន់។"])),
  ("hepa-filter-replacement", "2025-07-22", L("HEPA Filter Replacement: When and Why","HEPA 过滤器更换周期指南","ការផ្លាស់ប្តូរតម្រង HEPA៖ ពេលណា និងហេតុអ្វី"),
   L("Pressure differential readings and particle counts tell you when to replace HEPA filters — here is a practical guide for facility teams.","压差读数与粒子计数告诉你何时该更换 HEPA 过滤器——面向设施团队的实用指南。","ការអានលើកដងសម្ពាធ និងការរាប់ភាគល្អិតប្រាប់អ្នកពេលត្រូវផ្លាស់ប្តូរតម្រង HEPA — មគ្គុទ្ទេសក៍អនុវត្តន៍សម្រាប់ក្រុមស្ថានីយ។"),
   L(["HEPA filters do not fail on a fixed schedule — they fail when they can no longer hold the required efficiency. Monitor the pressure differential across the filter: a steady rise of 250-500 Pa above the rated value signals the filter is loading and approaching replacement.","Particle counting provides the definitive check. If downstream particle counts exceed the cleanroom class limit despite normal airflow, replace the filter immediately. Always record filter life data — patterns help you predict replacement windows and budget maintenance accurately."],
     ["HEPA 过滤器没有固定的更换周期——当它无法维持所需效率时才需要更换。监测过滤器两侧压差：稳定上升至额定值 250-500 Pa 以上，说明滤芯正在堵塞、接近更换期。","粒子计数是决定性检验。若下游粒子计数在风量正常时仍超出洁净室等级限值，应立即更换过滤器。务必记录滤芯寿命数据——规律能帮助您预测更换窗口、合理安排维护预算。"],
     ["តម្រង HEPA មិនខូចតាមកាលវិភាគថេរទេ — វាខូចពេលមិនអាចរក្សាប្រសិទ្ធភាពដែលត្រូវការ។ តាមដានសម្ពាធឌីផេរ៉ង់ស្យែលលើតម្រង៖ ការកើនឡើង 250-500 Pa ពីតម្លៃកំណត់ បង្ហាញថាតម្រងកំពុងស្ទះ និងជិតដល់ពេលផ្លាស់ប្តូរ។","ការរាប់ភាគល្អិតជាការត្រួតពិនិត្យច្បាស់លាស់បំផុត។ ប្រសិនបើចំនួនភាគល្អិតលើសកម្រិតបន្ទប់ស្អាត ទោះបីខ្យល់ធម្មតាក៏ដោយ សូមផ្លាស់ប្តូរតម្រងភ្លាមៗ។ តែងតែកត់ត្រាទិន្នន័យអាយុកាលតម្រង — គំរូជួយអ្នកទស្សន៍ទាយពេលផ្លាស់ប្តូរ និងរៀបចំថវិកាថែរក្សាបានត្រឹមត្រូវ។"])),
  ("food-cleanroom-hygienic-design", "2025-06-18", L("Hygienic Design Essentials for Food Industry Cleanrooms","食品行业洁净室的卫生设计要点","គោលការណ៍រចនាអនាម័យសម្រាប់បន្ទប់ស្អាតឧស្សាហកម្មអាហារ"),
   L("Smooth surfaces, sealed joints, and washdown-ready materials — the fundamentals of hygienic cleanroom design for food production.","光滑表面、无缝接缝与可冲洗材料——食品生产洁净室卫生设计的基础。","ផ្ទៃរលោង សន្លាក់បិទជិត និងសម្ភារៈដែលអាចលាងសម្អាតបាន — មូលដ្ឋានគ្រឹះនៃការរចនាអនាម័យសម្រាប់ផលិតកម្មអាហារ។"),
   L(["Food cleanrooms must resist moisture, cleaning chemicals, and microbial growth. Wall panels with seamless joints and stainless-steel or powder-coated finishes prevent bacteria from lodging in crevices, while cove-base corners eliminate hard-to-clean right angles.","Drainage, air handling, and equipment placement should all support washdown procedures. A hygienically designed cleanroom is easier to validate, cheaper to maintain, and safer for consumers."],
     ["食品洁净室必须耐受潮湿、清洁化学品和微生物滋生。采用无缝接缝的墙板与不锈钢或粉末涂层饰面，可防止细菌藏匿于缝隙；圆弧角踢脚则消除难以清洁的直角。","排水、空调与设备布局都应支持冲洗程序。卫生设计的洁净室更易验证、维护成本更低，也更安全。"],
     ["បន្ទប់ស្អាតអាហារត្រូវតែធន់នឹងសំណើម សារធាតុសម្អាត និងការលូតលាស់របស់មីក្រូប។ បន្ទះជញ្ជាំងដែលមានសន្លាក់គ្មានថ្នេរ និងផ្ទៃដែកអ៊ីណុក ឬលាបម្សៅ ការពារបាក់តេរីមិនឱ្យនៅតាមស្នាមប្រេះ រីឯជ្រុងរាងមូលក៏លុបបំបាត់មុំខាងស្តាំដែលពិបាកសម្អាត។","ប្រព័ន្ធបង្ហូរទឹក ខ្យល់អាកាស និងការដាក់ឧបករណ៍គួរគាំទ្រដល់ការលាងសម្អាត។ បន្ទប់ស្អាតដែលរចនាដោយអនាម័យ ងាយស្រួលក្នុងការធ្វើវាលីដាស្យុង ថោកជាងក្នុងការថែរក្សា និងមានសុវត្ថិភាពជាងសម្រាប់អ្នកប្រើប្រាស់។"])),
]

MENU = {
  "home": L("Home","首页","ទំព័រដើម"), "products": L("Products","产品中心","ផលិតផល"),
  "solutions": L("Solutions","行业方案","ដំណោះស្រាយ"), "projects": L("Projects","工程案例","គម្រោង"),
  "news": L("News","新闻动态","ព័ត៌មាន"), "contact": L("Contact","联系我们","ទំនាក់ទំនង"),
  "quote": L("Get Quote","获取报价","ស្នើសម្រង់តម្លៃ"), "about": L("About Us","关于我们","អំពីយើង"),
  "productsTitle": L("Products","产品","ផលិតផល"), "companyTitle": L("Company","公司","ក្រុមហ៊ុន"), "contactTitle": L("Contact","联系","ទំនាក់ទំនង"),
}

# ---------------------------------------------------------------- schema
def block(slug, label, description, icon, fields):
    return {"slug": slug, "label": label, "description": description, "icon": icon, "category": "CROWN",
            "currentVersion": 1, "versions": [{"version": 1, "fields": fields}]}

ANCHOR = {"slug": "anchor_id", "label": "Section ID (lowercase, for links like /#products)", "type": "string",
          "validation": {"pattern": "^(?:$|[a-z][a-z0-9_-]*)$"}}
INTRO_FIELDS = [
  {"slug": "eyebrow", "label": "Eyebrow", "type": "string"},
  {"slug": "headline", "label": "Headline", "type": "string"},
  {"slug": "subheadline", "label": "Subheadline", "type": "text"},
]
CROWN_BLOCKS = [
  block("crown_products", "Product grid", "Cards for every published product, in sort order", "squares-four",
        INTRO_FIELDS + [{"slug": "limit", "label": "How many products (0 = all)", "type": "integer"}, ANCHOR]),
  block("crown_news", "Latest news", "The newest articles from the News collection", "newspaper",
        INTRO_FIELDS + [{"slug": "limit", "label": "How many articles", "type": "integer"}, ANCHOR]),
  block("crown_projects", "Project cases", "Cards from the Projects collection (hidden when there are none)", "buildings",
        INTRO_FIELDS + [{"slug": "limit", "label": "How many projects (0 = all)", "type": "integer"}, ANCHOR]),
  block("crown_inquiry", "Inquiry form", "Quote request form, saved to the inquiries database", "envelope",
        [{"slug": "headline", "label": "Headline", "type": "string"},
         {"slug": "subheadline", "label": "Subheadline", "type": "text"}, ANCHOR]),
]

def rep(slug, label, sub):
    return {"slug": slug, "label": label, "type": "repeater", "validation": {"subFields": sub}}

COLLECTIONS = [
  TEMPLATE["collections"][0],
  {"slug": "products", "label": "Products", "labelSingular": "Product", "urlPattern": "/products/{slug}",
   "supports": ["drafts", "revisions", "preview", "seo", "search"], "sortOrder": 1,
   "fields": [
     {"slug": "title", "label": "Product name", "type": "string", "required": True, "searchable": True},
     {"slug": "tag", "label": "Category tag", "type": "string"},
     {"slug": "summary", "label": "Short summary (card text)", "type": "text", "searchable": True},
     {"slug": "image", "label": "Main photo", "type": "image", "translatable": False},
     {"slug": "intro", "label": "Overview (blank line between paragraphs)", "type": "text", "searchable": True},
     rep("specs", "Technical specifications", [
        {"slug": "label", "label": "Parameter", "type": "string", "required": True},
        {"slug": "value", "label": "Value", "type": "string", "required": True}]),
     {"slug": "features", "label": "Key features (one per line)", "type": "text"},
     {"slug": "applications", "label": "Applications (one per line)", "type": "text"},
     {"slug": "sort_order", "label": "Sort order (small numbers first)", "type": "integer", "translatable": False},
   ]},
  {"slug": "projects", "label": "Projects", "labelSingular": "Project", "urlPattern": "/projects/{slug}",
   "supports": ["drafts", "revisions", "preview", "seo", "search"], "sortOrder": 2,
   "fields": [
     {"slug": "title", "label": "Project name", "type": "string", "required": True, "searchable": True},
     {"slug": "client", "label": "Client", "type": "string"},
     {"slug": "location", "label": "Location", "type": "string"},
     {"slug": "industry", "label": "Industry", "type": "string"},
     {"slug": "year", "label": "Year completed", "type": "string", "translatable": False},
     {"slug": "summary", "label": "Short summary (card text)", "type": "text"},
     {"slug": "image", "label": "Cover photo", "type": "image", "translatable": False},
     {"slug": "scope", "label": "Products and scope (one per line)", "type": "text"},
     {"slug": "body", "label": "Project story", "type": "portableText", "searchable": True},
   ]},
  {"slug": "news", "label": "News", "labelSingular": "Article", "urlPattern": "/news/{slug}",
   "supports": ["drafts", "revisions", "preview", "seo", "search", "scheduling"], "sortOrder": 3,
   "dateField": "date",
   "fields": [
     {"slug": "title", "label": "Title", "type": "string", "required": True, "searchable": True},
     {"slug": "date", "label": "Date", "type": "datetime", "translatable": False},
     {"slug": "excerpt", "label": "Excerpt", "type": "text"},
     {"slug": "image", "label": "Cover photo", "type": "image", "translatable": False},
     {"slug": "body", "label": "Article", "type": "portableText", "searchable": True},
   ]},
]
# Let pages use the new blocks too
pages = copy.deepcopy(COLLECTIONS[0])
for f in pages["fields"]:
    if f["slug"] == "content":
        f["validation"]["allowedTypes"] += [b["slug"] for b in CROWN_BLOCKS]
        f["validation"]["maxItems"] = 30
COLLECTIONS[0] = pages

# ---------------------------------------------------------------- content
def entry(coll, base, loc, slug, data, status="published"):
    e = {"id": f"{coll}:{base}:{loc}", "slug": slug, "status": status, "locale": loc, "data": data}
    if loc != "en":
        e["translationOf"] = f"{coll}:{base}:en"
    return e

def home(loc):
    t = lambda k: T[k][loc]
    hero_img = media(IMG + "hero-storefront.jpg", "CROWN automatic doors storefront in Phnom Penh", "hero-storefront.jpg")
    blocks = [
      {"_type": "marketing_hero", "_version": 1, "_key": "hero", "eyebrow": t("hero.tag"), "headline": t("hero.title"),
       "subheadline": t("hero.subtitle"), "primary_cta_label": t("hero.explore"), "primary_cta_url": u(loc, "/products"),
       "secondary_cta_label": t("hero.quote"), "secondary_cta_url": u(loc, "/contact"), "centered": False,
       **({"image": hero_img} if hero_img else {})},
      {"_type": "marketing_stats", "_version": 1, "_key": "stats", "headline": t("stats.title"),
       "stats": [{"value": v, "label": lab[loc]} for v, lab in T["stats"]]},
      {"_type": "crown_products", "_version": 1, "_key": "products", "anchor_id": "products", "eyebrow": t("products.label"),
       "headline": t("products.title"), "subheadline": t("products.subtitle"), "limit": 0},
      {"_type": "marketing_features", "_version": 1, "_key": "solutions", "anchor_id": "solutions", "eyebrow": t("solutions.label"),
       "headline": t("solutions.title"), "subheadline": t("solutions.subtitle"),
       "features": [{"icon": ic, "title": a[loc], "description": b[loc]} for ic, a, b in T["solutions"]]},
      {"_type": "marketing_split", "_version": 1, "_key": "about", "anchor_id": "about", "eyebrow": t("about.label"),
       "headline": t("about.title"), "body": t("about.desc1") + "\n\n" + t("about.desc2"),
       "points": "\n".join(T["about.points"][loc]), "cta_label": MENU["contact"][loc], "cta_url": u(loc, "/contact"),
       "image_first": True,
       **({"image": media(IMG + "projects/about-cityscape.jpg", "Phnom Penh skyline", "about-cityscape.jpg")} )},
      {"_type": "crown_projects", "_version": 1, "_key": "projects", "anchor_id": "projects", "eyebrow": MENU["projects"][loc].upper() if loc == "en" else MENU["projects"][loc],
       "headline": MENU["projects"][loc], "limit": 3},
      {"_type": "marketing_features", "_version": 1, "_key": "why", "anchor_id": "why", "eyebrow": t("features.label"),
       "headline": t("features.title"), "subheadline": t("features.subtitle"),
       "features": [{"icon": ic, "title": a[loc], "description": b[loc]} for ic, a, b in T["features"]]},
      {"_type": "crown_news", "_version": 1, "_key": "news", "anchor_id": "news", "eyebrow": t("news.label"),
       "headline": t("news.title"), "subheadline": t("news.subtitle"), "limit": 3},
      {"_type": "marketing_cta", "_version": 1, "_key": "cta", "headline": t("cta.title"), "body": t("cta.desc"),
       "primary_cta_label": t("cta.button"), "primary_cta_url": u(loc, "/contact#inquiry")},
    ]
    return entry("pages", "home", loc, "home", {"title": {"en": "Home", "zh": "首页", "km": "ទំព័រដើម"}[loc], "content": blocks})

def contact(loc):
    t = lambda k: T[k][loc]
    blocks = [
      {"_type": "marketing_hero", "_version": 1, "_key": "hero", "eyebrow": t("contact.label"), "headline": t("contact.title"),
       "subheadline": t("contact.subtitle"), "centered": True},
      {"_type": "marketing_contact", "_version": 1, "_key": "options", "options": [
        {"icon": "chat", "title": t("contact.telegram"), "description": t("contact.tgDesc"), "link_label": "t.me/cacrown", "link_url": TG},
        {"icon": "phone", "title": t("contact.phone"), "description": t("contact.phoneDesc"), "link_label": PHONE, "link_url": "tel:+85598297686"},
        {"icon": "email", "title": t("contact.email"), "description": t("contact.emailDesc"), "link_label": EMAIL, "link_url": "mailto:" + EMAIL},
        {"icon": "location", "title": t("contact.address"), "description": t("contact.addressVal"), "link_label": t("contact.map"),
         "link_url": "https://www.google.com/maps/search/?api=1&query=Dingfeng+Market+Phnom+Penh"},
      ]},
      {"_type": "crown_inquiry", "_version": 1, "_key": "inquiry", "anchor_id": "inquiry", "headline": t("inquiry.title"), "subheadline": t("inquiry.subtitle")},
    ]
    return entry("pages", "contact", loc, "contact", {"title": MENU["contact"][loc], "content": blocks})

def product(p, loc):
    data = {
      "title": p["title"][loc], "tag": p["tag"][loc], "summary": p["summary"][loc],
      "intro": "\n\n".join(p["intro"][loc]),
      "specs": [{"label": s["label"][loc], "value": s["value"][loc]} for s in p["specs"]],
      "features": "\n".join(p["features"][loc]), "applications": "\n".join(p["applications"][loc]),
      "sort_order": p["order"],
    }
    if p.get("image"):
        data["image"] = media(p["image"], p["title"]["en"], p["image"].rsplit("/", 1)[1])
    return entry("products", p["slug"], loc, p["slug"], data)

def news(n, loc):
    slug, date, title, excerpt, body = n
    return entry("news", slug, loc, slug, {"title": title[loc], "date": date + "T09:00:00.000Z",
                                          "excerpt": excerpt[loc], "body": pt(body[loc])})

def menus():
    out = []
    for loc in LOCALES:
        m = lambda k: MENU[k][loc]
        def menu(name, label, items):
            d = {"id": f"menu:{name}:{loc}", "name": name, "label": label, "locale": loc, "items": items}
            if loc != "en": d["translationOf"] = f"menu:{name}:en"
            return d
        ci = lambda label, url, **kw: {"type": "custom", "label": label, "url": url, **kw}
        out.append(menu("primary", "Primary Navigation", [
          ci(m("home"), u(loc, "/")), ci(m("products"), u(loc, "/products")), ci(m("solutions"), u(loc, "/#solutions")),
          ci(m("news"), u(loc, "/news")), ci(m("contact"), u(loc, "/contact")),
          ci(m("quote"), u(loc, "/contact#inquiry"), cssClasses="button")]))
        out.append(menu("footer_product", m("productsTitle"),
          [ci(p["title"][loc], u(loc, f"/products/{p['slug']}")) for p in PRODUCTS[:6]]))
        out.append(menu("footer_company", m("companyTitle"), [
          ci(m("about"), u(loc, "/#about")), ci(m("solutions"), u(loc, "/#solutions")),
          ci(m("news"), u(loc, "/news")), ci(m("quote"), u(loc, "/contact#inquiry"))]))
        out.append(menu("footer_support", m("contactTitle"), [
          ci("Telegram", TG, target="_blank"), ci(PHONE, "tel:+85598297686"), ci(EMAIL, "mailto:" + EMAIL),
          ci(T["contact.addressVal"][loc], u(loc, "/contact"))]))
    return out

content = {"pages": [], "products": [], "news": []}
for loc in LOCALES:
    content["pages"] += [home(loc), contact(loc)]
for p in PRODUCTS:
    for loc in LOCALES:
        content["products"].append(product(p, loc))
for n in NEWS:
    for loc in LOCALES:
        content["news"].append(news(n, loc))

seed = {
  "$schema": TEMPLATE["$schema"], "version": TEMPLATE["version"],
  "meta": {"name": "CROWN SmartDoor & CleanRoom", "description": "Trilingual company site for CROWN, Phnom Penh", "author": "CROWN"},
  "settings": {"title": "CROWN", "tagline": "SmartDoor & CleanRoom Solutions · Phnom Penh", "seo": {"titleSeparator": "|"}},
  "blockTypes": TEMPLATE["blockTypes"] + CROWN_BLOCKS,
  "collections": COLLECTIONS,
  "menus": menus(),
  "content": content,
}
json.dump(seed, open(os.path.join(ROOT, "seed", "seed.json"), "w"), ensure_ascii=False, indent=1)
print("entries:", {k: len(v) for k, v in content.items()}, "menus:", len(seed["menus"]))
