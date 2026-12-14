export const LOCALES = ["en", "zh", "km"] as const;
export type Locale = (typeof LOCALES)[number];
export const DEFAULT_LOCALE: Locale = "en";

export const LANG_LABELS: Record<Locale, { short: string; name: string; html: string; og: string }> = {
	en: { short: "EN", name: "English", html: "en", og: "en_US" },
	zh: { short: "中文", name: "中文", html: "zh-CN", og: "zh_CN" },
	km: { short: "ខ្មែរ", name: "ខ្មែរ", html: "km", og: "km_KH" },
};

export function isLocale(value: unknown): value is Locale {
	return typeof value === "string" && (LOCALES as readonly string[]).includes(value);
}

/** Locale from the first path segment (`/zh/...`, `/km/...`), else English. */
export function localeFromPath(pathname: string): Locale {
	const first = pathname.split("/")[1];
	return isLocale(first) && first !== DEFAULT_LOCALE ? first : DEFAULT_LOCALE;
}

/** Path without its locale prefix: `/zh/products/x` -> `/products/x`. */
export function stripLocale(pathname: string): string {
	const loc = localeFromPath(pathname);
	if (loc === DEFAULT_LOCALE) return pathname || "/";
	const rest = pathname.slice(loc.length + 1);
	return rest === "" ? "/" : rest;
}

/** Prefix an internal path for a locale: `localize("/products", "zh")` -> `/zh/products`. */
export function localize(path: string, locale: Locale): string {
	if (locale === DEFAULT_LOCALE) return path;
	if (path === "/" || path === "") return `/${locale}/`;
	if (path.startsWith("/#")) return `/${locale}/${path.slice(1)}`;
	return `/${locale}${path}`;
}

const STRINGS = {
	viewDetails: { en: "View details", zh: "查看详情", km: "មើលលម្អិត" },
	allProducts: { en: "All products", zh: "全部产品", km: "ផលិតផលទាំងអស់" },
	productsTitle: { en: "Products", zh: "产品中心", km: "ផលិតផល" },
	productsLead: {
		en: "Automatic doors, glass, cleanroom doors, operating rooms, cleanroom HVAC and materials — supplied and installed by CROWN.",
		zh: "自动门、玻璃工程、洁净门、手术室、洁净空调与洁净材料——CROWN 一站式供货与安装。",
		km: "ទ្វារស្វ័យប្រវត្តិ កញ្ចក់ ទ្វារបន្ទប់ស្អាត បន្ទប់វះកាត់ ម៉ាស៊ីនត្រជាក់ និងសម្ភារៈបន្ទប់ស្អាត — ផ្គត់ផ្គង់ និងដំឡើងដោយ CROWN។",
	},
	overview: { en: "Product overview", zh: "产品概述", km: "ទិដ្ឋភាពទូទៅ" },
	features: { en: "Key features", zh: "核心特点", km: "លក្ខណៈពិសេស" },
	specs: { en: "Technical specifications", zh: "技术参数", km: "លក្ខណៈបច្ចេកទេស" },
	specsOnRequest: {
		en: "Specifications are prepared for each project. Send us your drawings or room sizes and we will reply with a proposal.",
		zh: "技术参数按项目定制。请发送图纸或房间尺寸，我们会回复方案与报价。",
		km: "លក្ខណៈបច្ចេកទេសត្រូវបានរៀបចំតាមគម្រោងនីមួយៗ។ សូមផ្ញើប្លង់ ឬទំហំបន្ទប់ យើងនឹងឆ្លើយតបជាមួយសំណើ។",
	},
	applications: { en: "Applications", zh: "应用场景", km: "ការប្រើប្រាស់" },
	related: { en: "Related products", zh: "相关产品", km: "ផលិតផលពាក់ព័ន្ធ" },
	requestQuote: { en: "Request a quote", zh: "获取报价", km: "ស្នើសុំតម្លៃ" },
	needQuote: { en: "Need a quote or technical drawing?", zh: "需要报价或技术图纸？", km: "ត្រូវការតម្លៃ ឬប្លង់បច្ចេកទេស?" },
	needQuoteBody: {
		en: "Tell us the room, sizes and quantity — our engineers reply within 24 hours.",
		zh: "告诉我们使用场所、尺寸和数量——工程师 24 小时内回复。",
		km: "ប្រាប់យើងពីបន្ទប់ ទំហំ និងបរិមាណ — វិស្វកររបស់យើងឆ្លើយតបក្នុង 24 ម៉ោង។",
	},
	chatTelegram: { en: "Chat on Telegram", zh: "Telegram 咨询", km: "ជជែកតាម Telegram" },
	newsTitle: { en: "News Center", zh: "新闻中心", km: "មជ្ឈមណ្ឌលព័ត៌មាន" },
	newsLead: {
		en: "Industry insights, product updates, and practical guides from the CROWN team.",
		zh: "来自 CROWN 团队的行业洞察、产品动态与实用指南。",
		km: "ការយល់ដឹងអំពីឧស្សាហកម្ម ព័ត៌មានផលិតផល និងមគ្គុទ្ទេសក៍អនុវត្តន៍ពីក្រុមការងារ CROWN។",
	},
	readMore: { en: "Read more", zh: "阅读更多", km: "អានបន្ថែម" },
	allNews: { en: "All news", zh: "全部新闻", km: "ព័ត៌មានទាំងអស់" },
	backToNews: { en: "Back to news", zh: "返回新闻中心", km: "ត្រឡប់ទៅព័ត៌មាន" },
	projectsTitle: { en: "Project Cases", zh: "工程案例", km: "គម្រោង" },
	projectsLead: {
		en: "Hospitals, factories and commercial buildings we have equipped across Cambodia.",
		zh: "我们在柬埔寨完成的医院、工厂与商业建筑项目。",
		km: "មន្ទីរពេទ្យ រោងចក្រ និងអគារពាណិជ្ជកម្មដែលយើងបានបំពាក់នៅកម្ពុជា។",
	},
	projectsEmpty: {
		en: "Project case studies are being prepared. Ask us for references in your industry.",
		zh: "工程案例正在整理中，欢迎咨询您所在行业的参考项目。",
		km: "ករណីសិក្សាគម្រោងកំពុងរៀបចំ។ សូមសួរយើងអំពីគម្រោងយោងក្នុងវិស័យរបស់អ្នក។",
	},
	allProjects: { en: "All projects", zh: "全部案例", km: "គម្រោងទាំងអស់" },
	backToProjects: { en: "Back to projects", zh: "返回工程案例", km: "ត្រឡប់ទៅគម្រោង" },
	client: { en: "Client", zh: "客户", km: "អតិថិជន" },
	location: { en: "Location", zh: "地点", km: "ទីតាំង" },
	industry: { en: "Industry", zh: "行业", km: "វិស័យ" },
	year: { en: "Year", zh: "年份", km: "ឆ្នាំ" },
	scope: { en: "Scope of work", zh: "工程内容", km: "វិសាលភាពការងារ" },
	language: { en: "Language", zh: "语言", km: "ភាសា" },
	rights: { en: "All rights reserved.", zh: "版权所有。", km: "រក្សាសិទ្ធគ្រប់យ៉ាង។" },
	skip: { en: "Skip to content", zh: "跳到正文", km: "រំលងទៅមាតិកា" },
	notFound: { en: "Page not found", zh: "页面不存在", km: "រកមិនឃើញទំព័រ" },
	notFoundBody: {
		en: "The page you are looking for does not exist or has moved.",
		zh: "您访问的页面不存在或已移动。",
		km: "ទំព័រដែលអ្នកកំពុងស្វែងរកមិនមាន ឬត្រូវបានផ្លាស់ទី។",
	},
	backHome: { en: "Back to home", zh: "返回首页", km: "ត្រឡប់ទៅទំព័រដើម" },
	// inquiry form
	formName: { en: "Full name *", zh: "姓名 *", km: "ឈ្មោះពេញ *" },
	formNamePh: { en: "Your name", zh: "您的姓名", km: "ឈ្មោះរបស់អ្នក" },
	formPhone: { en: "Phone / WhatsApp / Telegram", zh: "电话 / WhatsApp / Telegram", km: "ទូរស័ព្ទ / WhatsApp / Telegram" },
	formEmail: { en: "Email *", zh: "邮箱 *", km: "អ៊ីមែល *" },
	formProduct: { en: "Product of interest", zh: "意向产品", km: "ផលិតផលដែលចាប់អារម្មណ៍" },
	formProductPh: { en: "Select a product", zh: "请选择产品", km: "ជ្រើសរើសផលិតផល" },
	formOther: { en: "Other / full project", zh: "其他 / 整体项目", km: "ផ្សេងទៀត / គម្រោងពេញលេញ" },
	formMessage: { en: "Project details *", zh: "项目详情 *", km: "ព័ត៌មានគម្រោង *" },
	formMessagePh: {
		en: "Tell us about your project requirements, location, and timeline...",
		zh: "请描述您的项目需求、地点及时间要求……",
		km: "ប្រាប់យើងអំពីតម្រូវការគម្រោង ទីតាំង និងពេលវេលារបស់អ្នក...",
	},
	formSubmit: { en: "Send inquiry", zh: "发送询盘", km: "ផ្ញើសំណួរ" },
	formSending: { en: "Sending your inquiry…", zh: "正在发送您的询盘…", km: "កំពុងផ្ញើសំណួររបស់អ្នក…" },
	formSent: {
		en: "Thank you! Your inquiry has been received. We'll respond within 24 hours.",
		zh: "感谢您的询盘，已收到！我们将在 24 小时内回复。",
		km: "សូមអរគុណ! សំណួររបស់អ្នកបានទទួលហើយ។ យើងនឹងឆ្លើយតបក្នុងរយៈពេល 24 ម៉ោង។",
	},
	formFail: {
		en: "Something went wrong. Please message us on Telegram or try again.",
		zh: "提交失败，请稍后重试，或直接通过 Telegram 联系我们。",
		km: "មានបញ្ហាក្នុងការផ្ញើ សូមព្យាយាមម្តងទៀត ឬផ្ញើសារតាម Telegram។",
	},
	formEmpty: { en: "Please fill in the required fields.", zh: "请填写必填项。", km: "សូមបំពេញវាល់ដែលត្រូវការ។" },
	formBadEmail: { en: "Please enter a valid email address.", zh: "请输入有效的邮箱地址。", km: "សូមបញ្ចូលអ៊ីមែលត្រឹមត្រូវ។" },
} satisfies Record<string, Record<Locale, string>>;

export type StringKey = keyof typeof STRINGS;

export function t(key: StringKey, locale: Locale): string {
	return STRINGS[key][locale] ?? STRINGS[key].en;
}

export function formatDate(value: unknown, locale: Locale): string {
	if (!value) return "";
	const d = value instanceof Date ? value : new Date(String(value));
	if (Number.isNaN(d.getTime())) return "";
	const tag = locale === "zh" ? "zh-CN" : locale === "km" ? "km-KH" : "en-GB";
	try {
		return d.toLocaleDateString(tag, { year: "numeric", month: "long", day: "numeric" });
	} catch {
		return d.toISOString().slice(0, 10);
	}
}

export function lines(value: unknown): string[] {
	return typeof value === "string"
		? value.split("\n").map((s) => s.trim()).filter(Boolean)
		: [];
}

export function paragraphs(value: unknown): string[] {
	return typeof value === "string"
		? value.split(/\n\s*\n/).map((s) => s.trim()).filter(Boolean)
		: [];
}

export const CONTACT = {
	phone: "+855 98 297 686",
	tel: "tel:+85598297686",
	telegram: "https://t.me/cacrown",
	email: "winboy8808@gmail.com",
	inquiryApi: "https://smartdoor.winboy8808.workers.dev/api/quote",
};
