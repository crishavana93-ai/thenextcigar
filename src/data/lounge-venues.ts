/**
 * Public snapshot of the Lounge map — every venue in `partner_lounges`
 * (exported 15 Sep 2026) merged with the curated list in cigar-places.ts.
 * Read-only: the public /lounge/map/ page and the counts on /lounge/ and
 * /lounge/download/ come from here, so a stranger sees the same map a
 * member does, minus the members. Re-export the JSON when venues change.
 */
import raw from "./lounge-venues.json";
import { places as curated } from "./cigar-places";

export interface Venue {
  slug: string;
  name: string;
  city: string;
  country: string;
  address: string | null;
  lat: number;
  lng: number;
  type: "lounge" | "retailer" | "house" | "casadelhabano" | "pub" | "club";
  website: string | null;
}

/** Duplicate rows (20 Dec 2026). `partner_lounges` holds some venues twice
 *  under different slugs, and the curated list adds a few more. Each entry
 *  below is a copy that shares its address with the kept venue AND whose
 *  name shows it is the same business. drop → keep. Filtering here rather
 *  than editing the JSON means a fresh export can't bring the copies back.
 *  Same-address pairs that look like DIFFERENT businesses are not here —
 *  they need checking first (see TNC_STATUS, 20 Dec). */
const DUPLICATE_OF: Record<string, string> = {
  "lcdh-club-habana": "casa-habano-club-habana",
  "lcdh-conde-villanueva": "casa-habano-conde-villanueva",
  "casa-habano-partagas": "lcdh-partagas",
  "lcdh-frankfurt": "casa-del-habano-frankfurt",
  "lcdh-athens-nea-erithrea": "lcdh-athens",
  "lcdh-milano-anfossi": "lcdh-milan",
  "fincato-lcdh-roma": "lcdh-rome",
  "lcdh-madrid-claudio-coello": "lcdh-madrid",
  "stockholm-cigarrummet": "cigarrummet-stockholm",
  "lasse-diding-varberg": "hotel-gastis-varberg",
  "max-zechbauer-munich": "zechbauer-munich",
  "davidoff-geneva-rive": "davidoff-geneva-flagship",
  "la-civette-paris": "a-la-civette-palais-royal",
  "robert-graham-1874-edinburgh": "robert-graham-edinburgh",
  "edinburgh-robert-graham-rose-street": "robert-graham-edinburgh",
  "glasgow-robert-graham": "robert-graham-1874-glasgow",
  "turmeaus-chester-lcdh": "lcdh-chester",
  "hava-havana-teddington": "lcdh-teddington",
  "davidoff-st-james": "davidoff-london",
  "davidoff-london-st-james": "davidoff-london",
  "hunters-frankau-belgravia": "hunters-frankau-london",
  "jj-fox-st-james": "jj-fox",
  "sautter-mount-street": "sautter-mayfair",
  "london-lanesborough-garden-room": "lanesborough-garden-room",
  "el-titan-bronze": "el-titan-de-bronce",
  "casa-cuba-miami": "casa-de-montecristo-miami",
  "club-macanudo-uppereastside": "club-macanudo-nyc",
  "carnegie-club-nyc": "carnegie-club",
  "chicago-up-down-cigar": "up-down-cigar-chicago",
  "philadelphia-holts-walnut": "philadelphia-holts-cigar-co",
  "la-grand-havana-room-beverly-hills": "grand-havana-room-beverly-hills",
  "sisimbro-lcdh-napoli": "lcdh-naples",
  "davidoff-madison": "davidoff-madison-avenue",
};
/** One spelling per city, so a city is never counted twice. */
const CITY_ALIAS: Record<string, string> = {
  "Monte-Carlo": "Monte Carlo",
  "Zürich": "Zurich",
  "Teddington (London)": "Teddington",
};

const bySlug = new Map<string, Venue>();
for (const v of raw as Venue[]) {
  if (typeof v.lat !== "number" || typeof v.lng !== "number") continue;
  bySlug.set(v.slug, v);
}
for (const p of curated) {
  if (bySlug.has(p.slug)) continue;
  if (typeof (p as any).lat !== "number" || typeof (p as any).lng !== "number") continue;
  bySlug.set(p.slug, {
    slug: p.slug, name: p.name, city: p.city, country: p.country,
    address: (p as any).address ?? null, lat: (p as any).lat, lng: (p as any).lng,
    type: p.type as Venue["type"], website: (p as any).website ?? null,
  });
}

for (const drop of Object.keys(DUPLICATE_OF)) bySlug.delete(drop);
for (const v of bySlug.values()) v.city = CITY_ALIAS[v.city] ?? v.city;

export const VENUES: Venue[] = [...bySlug.values()].sort(
  (a, b) => a.country.localeCompare(b.country) || a.city.localeCompare(b.city) || a.name.localeCompare(b.name),
);
export const VENUE_CITIES = [...new Set(VENUES.map((v) => v.city))].sort();
export const VENUE_COUNTRIES = [...new Set(VENUES.map((v) => v.country))].sort();
export const TYPE_LABEL: Record<Venue["type"], string> = {
  casadelhabano: "Casa del Habano", lounge: "Lounge", retailer: "Shop", house: "Brand house", club: "Private club", pub: "Cigar-friendly bar",
};

/** URL slug for a city page: "Malmö" → "malmo". A city name that exists in two
 *  countries (Hamburg, DE and Hamburg, US) gets the country appended. */
/** Letters that NFD does not split into base + accent, so the accent strip
 *  alone would delete them ("Wrocław" → "wroc-aw", "Łódź" → "odz"). */
const TRANSLIT: Record<string, string> = { "ł": "l", "Ł": "l", "ø": "o", "Ø": "o", "æ": "ae", "Æ": "ae", "œ": "oe", "Œ": "oe", "ß": "ss", "đ": "d", "Đ": "d", "ı": "i", "þ": "th", "ð": "d" };
function slugify(x: string): string {
  return x.replace(/[łŁøØæÆœŒßđĐıþð]/g, (c) => TRANSLIT[c]).normalize("NFD").replace(/[\u0300-\u036f]/g, "").toLowerCase().replace(/[^a-z0-9]+/g, "-").replace(/^-+|-+$/g, "");
}
const AMBIGUOUS = new Set<string>();
{
  const seen = new Map<string, Set<string>>();
  for (const v of VENUES) { const k = slugify(v.city); if (!seen.has(k)) seen.set(k, new Set()); seen.get(k)!.add(v.country); }
  for (const [k, cs] of seen) if (cs.size > 1) AMBIGUOUS.add(k);
}
export function citySlug(city: string, country?: string): string {
  const k = slugify(city);
  return AMBIGUOUS.has(k) && country ? `${k}-${slugify(country)}` : k;
}
/** Distinct (city, country) pairs, with their rooms. */
export const CITY_GROUPS: { city: string; country: string; rooms: Venue[] }[] = (() => {
  const m = new Map<string, { city: string; country: string; rooms: Venue[] }>();
  for (const v of VENUES) { const k = v.city + "|" + v.country; if (!m.has(k)) m.set(k, { city: v.city, country: v.country, rooms: [] }); m.get(k)!.rooms.push(v); }
  return [...m.values()];
})();
