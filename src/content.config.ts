import { defineCollection, z } from "astro:content";
import { glob, file } from "astro/loaders";

const blog = defineCollection({
  loader: glob({ pattern: "**/*.{md,mdx}", base: "./src/content/blog" }),
  schema: ({ image }) =>
    z.object({
      title: z.string(),
      slug: z.string(),
      excerpt: z.string().optional().nullable().default(""),
      publishedAt: z.coerce.date(),
      updatedAt: z.coerce.date().optional().nullable(),
      category: z.string().nullable().default(null),
      author: z.string().nullable().default(null),
      // Cover/thumbnail accept three shapes, validated in order:
      //   1. An http(s) URL (Unsplash, AliExpress CDN, etc.)
      //   2. An absolute path served from /public (CMS-uploaded media at
      //      /uploads/foo.jpg — these are NOT image() assets, they're
      //      static files Astro should not try to import-process)
      //   3. A relative path resolved by image() (./images/foo.jpg —
      //      gets Astro image-optimization pipeline)
      // Order matters: image() will eagerly accept anything string-like
      // and then crash at build with [ImageNotFound] when it tries to
      // import a public/ path. Filtering URL/absolute strings out FIRST
      // routes them safely through z.string().
      cover: z.union([
        z.string().regex(/^(https?:\/\/|\/)/),
        image(),
        z.string(),
      ]).optional().nullable(),
      thumbnail: z.union([
        z.string().regex(/^(https?:\/\/|\/)/),
        image(),
        z.string(),
      ]).optional().nullable(),
      // Photo credit and alt text for the cover, e.g. "Photo: Jane Doe / Wikimedia Commons, CC BY-SA 4.0".
      coverCredit: z.string().optional(),
      coverCreditUrl: z.string().optional(),
      coverAlt: z.string().optional(),
      // Set when the story was also a reel or carousel: it then shows as a tile on
      // /links/ (the Instagram link in bio). `cover` is the 4:5 post cover; `label`
      // is printed over it when the cover has no title of its own.
      post: z.object({ type: z.enum(["reel", "carousel"]), label: z.string().optional(), cover: image().optional() }).optional(),
      featured: z.boolean().default(false),
      sidebarFeatured: z.boolean().default(false),
      isPremium: z.boolean().default(false),
      // Cinematic full-viewport hero — when true, the article renders with a
      // 100vh photo at the top with the title overlaid, then reveals the
      // article on scroll. Best for cover-story features. Default off.
      heroBleed: z.boolean().default(false),
      // Comma-separated SKU slugs to seed the "Cigars like this" recs at
      // the bottom of the article. If empty, we auto-detect from the title.
      relatedSkus: z.array(z.string()).optional().default([]),
      sourceId: z.string().optional(),
      // Gear-roundup products — populated on roundup posts so we can emit
      // ItemList + Product JSON-LD for Google rich results / Shopping panel.
      // Optional; only roundups need it. Schema mirrors schema.org/Product.
      products: z
        .array(
          z.object({
            name: z.string(),
            image: z.string(),                   // absolute URL
            price: z.union([z.number(), z.string()]).optional(),
            priceLow: z.number().optional(),     // numeric low end (for range pricing)
            priceHigh: z.number().optional(),    // numeric high end
            currency: z.string().default("USD"),
            url: z.string(),                     // affiliate / retailer URL
            brand: z.string().optional(),
            sku: z.string().optional(),
            description: z.string().optional(),
            rating: z.number().min(0).max(5).optional(),
            reviewCount: z.number().int().optional(),
            availability: z
              .enum(["InStock", "OutOfStock", "PreOrder"])
              .default("InStock")
              .optional(),
          })
        )
        .optional()
        .nullable(),
      // SEO fields (optional, populated by Decap CMS editor)
      // "The one to buy": up to three picks shown under the byline of a buying guide.
      oneToBuy: z
        .object({
          title: z.string().optional(),
          checked: z.string(),
          picks: z.array(z.object({ label: z.string(), name: z.string(), url: z.string(), why: z.string(), rating: z.string().optional(), price: z.string().optional(), image: z.string().optional() })).max(3),
        })
        .optional(),
      seo: z
        .object({
          metaTitle: z.string().optional().nullable(),
          metaDescription: z.string().optional().nullable(),
          focusKeyword: z.string().optional().nullable(),
          ogImage: z.union([
            z.string().regex(/^(https?:\/\/|\/)/),
            image(),
            z.string(),
          ]).optional().nullable(),
          canonicalUrl: z.string().optional().nullable(),
          noIndex: z.boolean().default(false).optional(),
        })
        .optional(),
    }),
});

const categories = defineCollection({
  loader: glob({ pattern: "**/*.json", base: "./src/content/categories" }),
  schema: z.object({
    slug: z.string(),
    name: z.string(),
    description: z.string().optional().nullable().default(""),
    thumbnail: z.string().optional().nullable(),
  }),
});

const authors = defineCollection({
  loader: glob({ pattern: "**/*.json", base: "./src/content/authors" }),
  schema: z.object({
    slug: z.string(),
    name: z.string(),
    jobTitle: z.string().optional().nullable(),
    excerpt: z.string().optional().nullable(),
    bio: z.string().optional().nullable().default(""),
    email: z.string().optional().nullable(),
    website: z.string().optional().nullable(),
    twitter: z.string().optional().nullable(),
    facebook: z.string().optional().nullable(),
    instagram: z.string().optional().nullable(),
    linkedin: z.string().optional().nullable(),
    avatar: z.string().optional().nullable(),
    portrait: z.string().optional().nullable(),
  }),
});

// ─────────────────────────────────────────────────────────────────────
// PRODUCTS — non-tobacco only (accessories, branded merch, digital goods).
// Snipcart reads these via their HTML JSON crawler, so the schema must
// include Snipcart's required attributes when rendered.
// ─────────────────────────────────────────────────────────────────────
const products = defineCollection({
  loader: glob({
    // Only top-level product files — never descend into images/ or README.md notes.
    pattern: ["*.{md,mdx}", "!**/README.md"],
    base: "./src/content/products",
  }),
  schema: ({ image }) =>
    z.object({
      // Identity
      name: z.string(),
      slug: z.string(),
      sku: z.string(),                    // Snipcart's data-item-id
      // Google needs an identifier on a merchant listing: a GTIN, or a brand
      // paired with an MPN. Most of what we sell is unbranded factory stock we
      // put our own name on, so brand + mpn is the honest pair — a GTIN is a
      // registered number and is only ever set here when the product really
      // has one. Third-party goods carry the maker's brand, not ours.
      brand: z.string().default("The Next Cigar"),
      mpn: z.string().optional().nullable(),   // defaults to sku when absent
      gtin: z.string().optional().nullable(),  // real registered barcode only
      excerpt: z.string().optional().nullable(),
      // Pricing
      price: z.number(),                  // USD
      compareAtPrice: z.number().optional().nullable(),
      currency: z.string().default("USD"),
      // Type — drives fulfillment / shipping
      type: z.enum(["digital", "merch", "accessory"]).default("accessory"),
      // Imagery. Optional on purpose: a product with no honest photograph
      // shows the "Photographed when it lands" stamp, which is truer than a
      // stock picture of something else. See the covers cleared in Sept 2026.
      cover: z.union([
        z.string().regex(/^(https?:\/\/|\/)/),
        image(),
        z.string(),
      ]).optional().nullable(),
      gallery: z.array(
        z.union([
          z.string().regex(/^(https?:\/\/|\/)/),
          image(),
          z.string(),
        ]),
      ).optional(),
      // Categorization
      category: z.string().optional().nullable(),
      featured: z.boolean().default(false),
      // Inventory / shipping
      inStock: z.boolean().default(true),
      requiresShipping: z.boolean().default(true),
      weight: z.number().optional(),       // grams (for shipping calc)
      // Variants (e.g. tee size — Snipcart custom field)
      variants: z
        .array(
          z.object({
            name: z.string(),
            options: z.array(z.string()),
            priceModifiers: z.record(z.number()).optional(),
          })
        )
        .optional(),
      // Digital download (for type: digital)
      downloadUrl: z.string().optional().nullable(),
      // Affiliate / drop-ship metadata (internal — never shown publicly)
      // Slugs shown under "Goes with it" on the product page. Curated, not computed.
      related: z.array(z.string()).optional(),
      supplier: z.string().optional().nullable(),
      supplierUrl: z.string().optional().nullable(),
      // Publication state
      publishedAt: z.coerce.date(),
      isArchived: z.boolean().default(false),
      // Coming Soon — true for products that don't have real photos /
      // confirmed inventory yet. ProductCard renders a "COMING SOON" badge
      // instead of a price, and the CTA becomes "Notify me when it lands".
      // Real available products keep this false (default).
      comingSoon: z.boolean().default(false),
      // Optional date string used in the Coming Soon caption ("Arriving August 2026")
      expectedArrival: z.string().optional().nullable(),
      // SEO
      seo: z
        .object({
          metaTitle: z.string().optional().nullable(),
          metaDescription: z.string().optional().nullable(),
        })
        .optional(),
    }),
});

const mondayFile = defineCollection({
  loader: glob({ pattern: "**/*.md", base: "./src/content/monday-file" }),
  schema: z.object({
    title: z.string(),
    issue: z.number(),
    publishedAt: z.coerce.date(),
    excerpt: z.string(),
    draft: z.boolean().optional().default(false),
  }),
});

export const collections = { blog, categories, authors, products, mondayFile };
