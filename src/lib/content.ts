import { getEmDashCollection } from "emdash";
import type { Locale } from "../i18n";

/* Loose shapes for the CROWN collections (the generated types arrive with `emdash types`). */
export type Img = { src?: string; alt?: string; id?: string; [k: string]: unknown } | null | undefined;
export type Entry<T> = { id: string; data: T & { id: string; slug?: string }; edit: Record<string, any> };

export interface ProductData {
	title: string;
	tag?: string;
	summary?: string;
	image?: Img;
	intro?: string;
	specs?: { label: string; value: string }[];
	features?: string;
	applications?: string;
	sort_order?: number;
}
export interface NewsData {
	title: string;
	date?: string | Date;
	excerpt?: string;
	image?: Img;
	body?: unknown[];
	publishedAt?: Date | null;
	createdAt?: Date;
}
export interface ProjectData {
	title: string;
	client?: string;
	location?: string;
	industry?: string;
	year?: string;
	summary?: string;
	image?: Img;
	scope?: string;
	body?: unknown[];
}

const byOrder = (a: Entry<ProductData>, b: Entry<ProductData>) =>
	(a.data.sort_order ?? 999) - (b.data.sort_order ?? 999) || a.data.title.localeCompare(b.data.title);

const dateOf = (e: Entry<NewsData>) =>
	new Date((e.data.date as any) ?? e.data.publishedAt ?? e.data.createdAt ?? 0).getTime();

export async function listProducts(locale: Locale, limit = 0) {
	const res = await getEmDashCollection("products" as any, { locale, limit: 200 } as any);
	const entries = ((res.entries ?? []) as unknown as Entry<ProductData>[]).sort(byOrder);
	return { entries: limit > 0 ? entries.slice(0, limit) : entries, cacheHint: res.cacheHint };
}

export async function listNews(locale: Locale, limit = 0) {
	const res = await getEmDashCollection("news" as any, { locale, limit: 200 } as any);
	const entries = ((res.entries ?? []) as unknown as Entry<NewsData>[]).sort((a, b) => dateOf(b) - dateOf(a));
	return { entries: limit > 0 ? entries.slice(0, limit) : entries, cacheHint: res.cacheHint };
}

export async function listProjects(locale: Locale, limit = 0) {
	const res = await getEmDashCollection("projects" as any, { locale, limit: 200 } as any);
	const entries = (res.entries ?? []) as unknown as Entry<ProjectData>[];
	return { entries: limit > 0 ? entries.slice(0, limit) : entries, cacheHint: res.cacheHint };
}

export function hasImage(img: Img): img is NonNullable<Img> {
	return !!img && (typeof img.src === "string" ? img.src.length > 0 : !!img.id);
}
