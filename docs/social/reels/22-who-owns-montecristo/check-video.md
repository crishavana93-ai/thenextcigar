# Reel 22 "Who owns Montecristo?": final check of the finished video and its article

Checked 30 Nov 2026 by an independent checker. I read all 22 stills, plus extra frames taken from `reel-montecristo.mp4` (91.6 s): a contact sheet of 13–53 s at 2 fps, 84.6 s and the end card at 90.5 s. I checked each on-screen line against script-v2 and opened the sources again myself.

## Sources opened for this check
- [CA25] Cigar Aficionado, "The Making of Montecristo" (2025)
- [CA93] Cigar Aficionado, "The Montecristo War" (1993)
- [MEN] *Menendez v. Faber, Coe & Gregg*, 345 F.Supp. 527 (S.D.N.Y., decided 14 June 1972)
- [HAB] Habanos, Montecristo brand page
- [DEALS] Cigar Aficionado, "The Biggest Deals in the Handmade Cigar Industry"
- [CA20] Cigar Aficionado, "$1.3 Billion Deal for Imperial's Premium Cigar Business" (27 Apr 2020)
- [HW458] halfwheel, "American Sanctions Have Torn Apart the World's Largest Premium Cigar Business" (Dec 2025)
- [HW479] halfwheel, "It's Time To Talk About Habanos S.A.'s Other Owner" (2026)
- [HW481] halfwheel, "Tabacalera USA Announces New Executive Roles"
- Live site: `thenextcigar.com/montecristo` and `/blog/who-owns-montecristo/` both returned **404**. `/blog/cigar-names-that-exist-twice/` returned 200.

## On-screen claims that go beyond the script

| Time | On-screen text | Verdict | Source |
|---|---|---|---|
| 15.5 | "1937: H. Upmann factory / bought with his partner, Pepe García" | VERIFIED | [CA25] "in 1937, Menéndez, García was able to purchase the H. Upmann factory from J. Frankau" |
| 20.5–23 | "15 SEPT 1960 · SEIZED" | VERIFIED | [CA25] "On September 15, 1960 armed troops invaded the H. Upmann factory"; "Montecristo became property of the state" |
| 23 | "The family leaves Cuba" | VERIFIED | [CA25] "The Menéndez family left Cuba." |
| 26 | "A US federal court rules / Cuba's takeover never reached their names in the US" | VERIFIED | [MEN] S.D.N.Y. (a federal court), 14 June 1972. The owners' rights "were not extinguished by the confiscation of their Cuban properties"; the act-of-state defence on the trademarks was rejected |
| 26 | Source line "S.D.N.Y., 14 June 1972" | VERIFIED | [MEN] |
| 31 | "Same year: Consolidated Cigar / An American company buys control of the family's business in exile" | VERIFIED | [CA25] "That same year… bought a controlling interest in CIT" |
| 41–51 | Stamp "1991 · MADRID" | NOT SOURCED | [CA93] does not say where the deal was made. The only Madrid it mentions is the seller's partner, Internacional Cifuentes ("a Madrid-based company"). See issue 2 |
| 41 | "$10 million / Spain's state tobacco company buys a bundle of these names, Montecristo among them" | VERIFIED | [CA93] "$10 million", "the world rights", seller Cuban Cigar Brands; check-v1 covers the fact that Tabacalera was state-controlled |
| 45 | "Worldwide, except Cuba, the US and the Dominican Republic" | VERIFIED | [CA93] |
| 54 | "Alfonso Gota Losada, board secretary (Cigar Aficionado, 1993)" | VERIFIED | [CA93] "Secretary to the board of Tabacalera" |
| 60 | "Tabacalera + Seita = Altadis / France's Seita had just bought Consolidated" | VERIFIED | [DEALS] Seita bought Consolidated for $733m in 1999 and merged with Tabacalera in Nov 1999; EC M.1735 (3 Dec 1999); Seita's tender offer was in Jan 1999 |
| 66 | "2000: Altadis buys half of Habanos" | VERIFIED | [DEALS] "acquired half of Cuba's Habanos S.A. for nearly $500 million in 2000" |
| 73 | "2020: two separate deals, reportedly to the same investors" | VERIFIED | [CA20] Allied Cigar and Gemstone; [HW458] "it was said that both Gemstone and Allied were made up of the same investors" |
| 77 | "Late 2025: separate ways, according to halfwheel" | VERIFIED | [HW458] "the end of a quarter-century of alignment between the Cuban cigar business and Altadis U.S.A." |
| 81–84 | "Habanos · 50% Cuban state" | VERIFIED (not in the script's fact table) | [HW458] "The Cuban government owns 50 percent of each Habanos and Altabana" |
| 84 | "Altadis USA · made outside Cuba" | VERIFIED (not in the script's fact table) | [HW458] the non-Cuban Montecristo is made mainly at Tabacalera de García (Dominican Republic) and Flor de Copán (Honduras) |
| 84.6 | Burned-in caption "BY ALTADIS USA." | OK | The still at 84 s catches it mid-animation ("BY ALTADIS"); "USA." appears by 84.6 s |
| 86.5 | "One name. Two companies." | VERIFIED | Matches the v1 fix |
| 90.5 | End card: "Full timeline + every source · thenextcigar.com/montecristo" | **BROKEN LINK** | The URL returns 404. See issue 1 |

The burned-in captions match the script word for word in every frame I checked. The size jumps in "THE  FAMILY" and "A NEW  YORK" are the word pop-in animation, not errors.

## Issues: video and caption

| # | Time | Problem | Exact fix | Severity |
|---|---|---|---|---|
| 1 | 90.5 (end card) and the voice line "Link in bio" | `thenextcigar.com/montecristo` returns **404**. The article (slug `who-owns-montecristo`) is not live either: `/blog/who-owns-montecristo/` also returns 404. The reel promises "every source" at a dead link. | Publish the article, add a 301 redirect from `/montecristo` (and `/montecristo/`) to `/blog/who-owns-montecristo/`, and confirm both return 200 before posting. Set the bio link to the same article (editorial page, not a shop). | **Blocker** |
| 2 | 41–51 | The stamp "1991 · MADRID" says where the deal happened, but no source gives a place. The Havana and New York stamps are sourced places; this one is not. | Change the stamp to **"1991 · SPAIN"**. | Medium |
| 3 | 8–17 (1935–37 Havana street) | The illustration of 1935–37 has a late-1950s tail-fin car and a chained, padlocked door. The car is about 20 years too late, and the chain suggests the 1960 seizure in a founding scene. Cigar readers will notice. | Regenerate or crop the plate without the car and the chain (keep them for the 1960 plate at 20–24 s, where they fit). At the least, crop the car out of frame. | Medium |
| 4 | 15–16 | Caption chunks "BUY THE" and "BUY THE H. UPMANN FACTORY." stand alone on screen, so they read as an order to buy next to a cigar brand name. | Re-chunk so the subject stays on the line: **"PEPE GARCÍA, BUY THE H. UPMANN FACTORY."** or **"…THEY BUY THE H. UPMANN FACTORY."** (voice unchanged). | Low |
| 5 | about 41–43, 81 | The burned-in caption picks out "MONTECRISTO" (and "$10") in gold accent colour, which gives the brand name extra visual emphasis. KOVFS allows brand names only as history. | Render "MONTECRISTO" in the same cream as the other caption words. "$10" may stay, since it is a trademark price, not a cigar price, but cream is safer. | Low |
| 6 | 60–66 | The source line says "Cigar Aficionado (2008, 2019)", but the caption's source list has no 2008 article. | Add **"Their Man in Havana", 2008** to the caption sources (see C1). | Low |
| 7 | 54 | The attribution breaks inside the brackets: "(CIGAR / AFICIONADO, 1993)". | Set it on two lines as **"ALFONSO GOTA LOSADA, BOARD SECRETARY" / "CIGAR AFICIONADO, 1993"**. | Cosmetic |
| 8 | 37, 86.5 | The top strap "THE NEXT CIGAR · WHO OWNS IT?" is tinted and faint over the archive-room plate. | Put the strap above the grade, or add the same dark scrim used on other scenes. | Cosmetic |
| 9 | about 24.5, 29.5, 38, 52 | Dissolves pass through an almost blank cream frame with ghosted text. | Confirm the flash is intended. If not, use a straight dissolve. | Cosmetic |
| 10 | Fact table in script-v2 | "50% Cuban state" and "made outside Cuba" appear on screen but have no rows in the table. | Add: "Habanos is 50% owned by the Cuban government → HW458"; "US Montecristo made mainly in the Dominican Republic and Honduras → HW458". | Housekeeping |

### Caption (script-v2) rechecked
Every bullet matches the verified voice. No praise, prices of cigars, popularity claims or buying prompts. The disclaimer and the AI line are present.

| # | Problem | Exact fix |
|---|---|---|
| C1 | The sources list leaves out the 2008 Cigar Aficionado article that the video cites. | Replace the Cigar Aficionado part with: **Cigar Aficionado ("The Montecristo War", 1993; "Their Man in Havana", 2008; "The Biggest Deals…", 2019; Imperial sale, April 2020; "The Making of Montecristo", 2025)** |
| C2 | Optional. The voice says "Link in bio" but the caption gives no path. | Optional extra line: **"Full timeline and sources: thenextcigar.com/montecristo (link in bio)."** Use it only once that URL returns 200. |

### KOVFS 2024:2 (video)
I saw no cigars, bands, boxes, logos used as hero images, smoking, prices of cigars, praise, popularity claims or purchase prompts. Every scene is a building, a map, a boardroom or an archive. Only issues 4 and 5 above are small risks, and both have fixes.

---

## Website article: `_preview/mc-article.mdx`

The article is not live yet (404; see issue 1). I checked each sentence against the sources above.

| # | Article text | Verdict | Source | Exact replacement |
|---|---|---|---|---|
| A1 | Front matter `author: cristian-abel-suarez` | CHECK | The live site's existing posts carry the author name "Cristian Ortiz Suárez". This slug may not match the existing author entry, which could break the build or show the wrong byline. | Use the same author slug as `/blog/cigar-names-that-exist-twice/`. |
| A2 | Table: "Habanos S.A., owned 50% by the Cuban state and 50% by Allied Cigar" | VERIFIED | [HW458] "The Cuban government owns 50 percent…"; [CA20] Allied Cigar Corporation S.L. takes "half of Cuba's Habanos S.A."; [HW479] the other half is held through Allied Cigar Corporation S.L.U. | Keep. |
| A3 | Table: "Altadis USA; the US trademark is held by its parent, Tabacalera USA" | VERIFIED | [HW481] "Tabacalera USA owns the trademarks to the non-Cuban versions of Montecristo" | Keep. Add HW481 to Sources. |
| A4 | "1935, Havana. Alonso Menéndez names a new cigar after Alexandre Dumas's novel…" | VERIFIED | [CA25] Particulares 1935, named after *The Count of Monte Cristo*; [HAB] "by Alexander Dumas". CA does not name Dumas; Habanos does. Note that [HAB] says the brand was "founded in 1935 at the H. Upmann factory", which conflicts with CA25's order. The article correctly follows CA25. | Keep. |
| A5 | "…in 1937 Menéndez, García y Cía buy the H. Upmann factory in Havana, where Montecristo is then made" | VERIFIED | [CA25] "production of Montecristo was subsequently transferred there" | Keep. |
| A6 | "15 September 1960. Cuba's government takes over the leading cigar makers, H. Upmann among them." | MOSTLY VERIFIED, wording loose | [CA25] troops "invaded the H. Upmann factory"; "other factories were being taken at the same time"; Castro's forces "nationalized Cuba's entire cigar industry". The source says the whole industry, not "the leading cigar makers". | **"15 September 1960. Armed troops take over the H. Upmann factory as Cuba's government nationalises the whole cigar industry."** |
| A7 | "Montecristo becomes state property in Cuba and the family leaves the island. In exile they start again in the Canary Islands" | VERIFIED | [CA25] "Montecristo became property of the state"; "Menéndez and García regrouped in the Canary Islands"; CIT founded in 1961 | Optional: "…start again in the Canary Islands, founding CIT in 1961 (Cigar Aficionado, 2025)." |
| A8 | "1972, New York. A US federal court rules… did not lose their US trademark rights; the ruling lists 'Monte Cristo' among the marks owned by Menéndez, García y Compañía (…S.D.N.Y., 14 June 1972)" | VERIFIED | [MEN] decided 14 June 1972; "The owners did not lose their rights to these trademarks…"; fn. 15 (per check-v1) lists "'H. Upmann' and 'Monte Cristo', owned by Menendez, Garcia y Compania, Limitada" | Keep. |
| A9 | "The same year… Consolidated Cigar buys a controlling interest in the family's company in exile" | VERIFIED (one source) | [CA25] | Keep. |
| A10 | "1991, Madrid." | NOT SOURCED | [CA93] gives no place for the deal; the only Madrid it mentions is Internacional Cifuentes | **"1991, Spain."** |
| A11 | "Spain's state tobacco company, Tabacalera…" | VERIFIED, but the source for "state" is not listed | [CA93] calls it "the Spanish tobacco monopoly"; state majority ownership comes from Enciclopèdia Catalana (in check-v1), which the article does not list | Add to Sources: **Enciclopèdia Catalana, "Tabacalera"**. Or write "Spain's tobacco monopoly, Tabacalera". |
| A12 | "pays $10 million for the world rights to a bundle of these brand names… everywhere except Cuba, the US and the Dominican Republic" | VERIFIED | [CA93] | Keep. |
| A13 | "It buys them from a partnership of Consolidated and Spain's Internacional Cifuentes." | VERIFIED | [CA93] "Cuban Cigar Brands, a partnership formed by American tobacco giant Consolidated Cigar and Spain's Internacional Cifuentes" | Add the name and a citation: **"It buys them from Cuban Cigar Brands, a partnership of Consolidated and Spain's Internacional Cifuentes (Cigar Aficionado, 1993)."** (The 1991 paragraph currently has no inline citation.) |
| A14 | The Gota Losada quote | VERIFIED | [CA93] | Keep. |
| A15 | "1999–2000. France's Seita buys Consolidated Cigar, then merges with Tabacalera to form Altadis." | VERIFIED (order is correct) | [DEALS] Seita bought Consolidated for $733m in 1999; merger in Nov 1999; SEC tender offer 5 Jan 1999; EC M.1735, 3 Dec 1999 | Keep. |
| A16 | "In 2000, Altadis buys half of Habanos… for nearly $500 million (Cigar Aficionado, 2008 and 2019)" | VERIFIED, but the 2008 source is missing from Sources | [DEALS] | Add to Sources: **Cigar Aficionado, "Their Man in Havana" (2008)**. |
| A17 | "For about twenty years, one group owns half of the seller of Cuba's Montecristo and the American Montecristo too." | VERIFIED | 2000–2020 under Altadis and then Imperial | Keep. |
| A18 | "2020. Imperial (then Imperial Tobacco), which bought Altadis in 2008, sells…" | IMPRECISE | [DEALS] Imperial Tobacco "agreed to acquire Altadis S.A. for 16.2 billion euros" in July 2007; the deal closed in early 2008. In 2020 the company was Imperial Brands, so "(then Imperial Tobacco)" is backwards. | **"2020. Imperial Brands (Imperial Tobacco when it agreed to buy Altadis in 2007) sells its premium cigar business in two separate deals: the half of Habanos to Allied Cigar, and the US business to Gemstone Investment Holding (Cigar Aficionado, April 2020)."** |
| A19 | "halfwheel reported that the same investors were said to be behind both." | VERIFIED | [HW458] "it was said that both Gemstone and Allied were made up of the same investors" | Keep. |
| A20 | "Late 2025. According to halfwheel's sources, the American side now has a new majority owner, ending what halfwheel called 'a quarter-century of alignment'." | Phrase VERIFIED, cause slightly overstated | [HW458] "it marks the end of a quarter-century of alignment between the Cuban cigar business and Altadis U.S.A.". halfwheel ties this to the sanctions split, not only to the new owner. | **"Late 2025. halfwheel reported that, after US sanctions, the two sides split, 'the end of a quarter-century of alignment between the Cuban cigar business and Altadis U.S.A.', and that according to its sources the American side now has a new majority owner (halfwheel, December 2025)."** |
| A21 | "Tabacalera USA has not publicly confirmed a change in ownership." | VERIFIED | [HW481] "While Tabacalera USA has not publicly announced it, halfwheel has reported that it is owned by Turmeric Capital" | Keep. Add HW481 to Sources. |
| A22 | Could not confirm 1: "Who holds the Montecristo trademark in each European country today." | FAIR | Same finding as check-v1 (TMview not checked; no source states it) | Keep. |
| A23 | Could not confirm 2: "Who ultimately owns Tabacalera USA after late 2025." | FAIR, could be more open | halfwheel names Turmeric Capital, but the company has not confirmed it | **"Who ultimately owns Tabacalera USA after late 2025 (halfwheel reports Turmeric Capital; the company has not confirmed it)."** |
| A24 | Could not confirm 3: "Who is behind Renovaire, the partner that owns the rest of Allied Cigar." | VERIFIED as written | [HW479] Chen Zhi 57.1%, Renovaire Group Holding RSC 42.9% | Keep. |
| A25 | FAQ: "Allied Cigar, whose biggest owner, through companies he owns, is Chen Zhi." | OUT OF DATE RISK | [HW479] Chen holds 57.1% through holding companies, but his stake "is under liquidation" and Renovaire is the likeliest buyer. "Is" may already be wrong. | **"The other half belongs to Allied Cigar. Its largest shareholder has been Chen Zhi, through his holding companies; halfwheel reported in 2026 that his stake is being liquidated."** |
| A26 | FAQ: "sold worldwide by Habanos, except in the US, where Cuban cigars can't be sold" | VERIFIED (US embargo) | [HAB]; [HW458] | Keep. |
| A27 | FAQ: "According to Cigar Aficionado, Alonso Menéndez named it after *The Count of Monte Cristo*, the novel by Alexandre Dumas." | MIS-ATTRIBUTED | CA does not name Dumas, and says "most likely"; [HAB] names Dumas | **"Alonso Menéndez named it after *The Count of Monte Cristo*, the novel by Alexandre Dumas; his son told Cigar Aficionado, 'My father read the book and he liked it.'"** (Sources: Cigar Aficionado, 2025; Habanos) |
| A28 | Sources list | INCOMPLETE | Cited in the text or needed for it, but missing: CA "Their Man in Havana" (2008), HW481, Enciclopèdia Catalana | Add all three. |
| A29 | KOVFS (article) | OK | No praise, ratings, prices of cigars, buy links or popularity claims. The map cover is fine. The $10m and $500m figures are trademark and company prices. | Keep. |

## Verdict

**READY WITH FIXES.** Every on-screen fact holds up against the sources, including the added "50% Cuban state" and "made outside Cuba".

Before posting:
1. **Must fix:** issue 1. The end card and "Link in bio" point to a 404. Publish the article (with A1, A6, A10, A13, A18, A20, A25, A27, A28 applied) and redirect `/montecristo` to it. Confirm both return 200.
2. **Should fix:** issue 2 (Madrid → Spain on the stamp) and issue 3 (the 1950s car in the 1935 plate).
3. **Quick fixes:** issues 4–6 and C1. Issues 7–10 are optional polish.
