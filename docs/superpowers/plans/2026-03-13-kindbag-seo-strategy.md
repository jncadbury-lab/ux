# Kind Bag (kindbag.co) — Full SEO Strategy

**Date:** 2026-03-13
**Industry:** E-commerce (Sustainable Fashion & Accessories)
**Platform:** Shopify (UK: www.kindbag.co | US: us.kindbag.co)
**Status:** Active store, B Corp certified, ~2,300+ reviews

---

## Executive Summary

Kind Bag has strong brand fundamentals — great product, B Corp certification, loyal customers, and solid review volume. However, **organic search performance is being held back by three critical issues:**

1. **Blog content exists but is barely indexed by Google** — only ~7 posts visible across both domains
2. **Duplicate content between UK and US storefronts** is confusing Google's crawler
3. **No structured data (schema markup)** to compete for rich results in search

This plan addresses all three issues plus long-term growth strategies across 4 phases over 12 months.

---

## 1. Current State Audit

### What's Working
| Strength | Detail |
|----------|--------|
| Brand trust | B Corp certified, women-owned, 10M+ bottles saved |
| Reviews | 2,300+ reviews, 95-96% positive (Judge.me + Trustpilot) |
| Product copy | Descriptive, keyword-rich product descriptions |
| International presence | Separate UK and US storefronts |
| Visual brand | Strong, distinctive colourful designs |

### Critical Issues Found
| Issue | Severity | Impact |
|-------|----------|--------|
| Blog posts not indexed | HIGH | Missing all informational traffic |
| No schema markup visible | HIGH | No rich results (stars, price, availability) |
| Duplicate content (UK/US) | HIGH | Google confused about which version to rank |
| Shopify `shpxid` URL parameters | MEDIUM | Creating duplicate URLs in Google's index |
| Thin blog content | MEDIUM | Some posts too short to rank |
| Weak internal linking | MEDIUM | Blog doesn't link to products or vice versa |
| No FAQ content on product/collection pages | LOW | Missing featured snippet opportunities |

---

## 2. Competitive Landscape

### Direct Competitors
| Brand | Market | Differentiator | Estimated Authority |
|-------|--------|---------------|-------------------|
| **Baggu** (baggu.com) | US/Global | Ripstop nylon, 50lb capacity, cult following | Very High |
| **Envirosax** (envirosax.com) | AU/Global | Fashion-forward designs, water-resistant | High |
| **Loqi** (loqi.com) | DE/Global | Artistic museum collaborations | Medium-High |
| **ChicoBag** (chicobag.com) | US | Compact stuff-sack design | Medium |
| **Kind Bag** (kindbag.co) | UK/US | 100% recycled bottles, B Corp, vibrant UK brand | Medium-Low |

### Competitive Gaps (Opportunities for Kind Bag)
- Baggu has strong content but doesn't emphasize recycled materials as heavily
- None of the competitors own the "recycled plastic bottle bags" content niche
- B Corp certification is a unique differentiator — most competitors don't have it
- UK market has less competition than US for sustainable bags content

---

## 3. Keyword Strategy

### Primary Keywords (Transactional — Target on Product/Collection Pages)
| Keyword | Intent | Target Page |
|---------|--------|-------------|
| reusable bags | Transactional | /collections/reusable-bags |
| reusable shopping bags | Transactional | /collections/reusable-bags |
| foldable reusable bags | Transactional | /collections/reusable-bags |
| recycled backpack | Transactional | /collections/hackney-backpacks-recycled |
| sustainable lunch bag | Transactional | /collections/lunch-bags |
| eco friendly tote bag | Transactional | /collections/all |
| reusable bags that fold up | Transactional | /collections/reusable-bags |

### Long-Tail Keywords (Lower Competition — Quick Wins)
| Keyword | Intent | Target |
|---------|--------|--------|
| reusable bags made from recycled plastic bottles | Transactional | Collection page + blog |
| machine washable reusable bags | Transactional | Product pages |
| lightweight reusable bags for groceries UK | Transactional | UK collection page |
| eco friendly bags that hold 20kg | Transactional | Product pages |
| foldable shopping bag with pouch | Transactional | Product pages |
| B Corp certified bags | Informational/Transactional | About page + blog |
| best reusable bags UK 2026 | Informational | Blog post |

### Informational Keywords (Target with Blog Content)
| Keyword | Content Type |
|---------|-------------|
| are reusable bags better for the environment | Blog article |
| what is RPET fabric | Blog article (EXISTS — needs optimization) |
| cotton tote bag vs recycled plastic bag | Blog article |
| how to wash reusable shopping bags | Blog article |
| how many times should you reuse a bag | Blog article |
| best sustainable bag brands | Blog article |
| what does B Corp mean | Blog article |
| zero waste shopping tips | Blog article |
| how to reduce plastic use when shopping | Blog article |

---

## 4. Technical SEO Fixes (URGENT)

### 4.1 Fix Blog Indexing (Priority 1)
**Why your posts aren't indexed:**

1. **Check Google Search Console → Pages → "Not Indexed"**
   - Look for "Discovered — currently not indexed"
   - Look for "Crawled — currently not indexed"
   - Look for "Duplicate without user-selected canonical"

2. **Manual indexing requests:**
   - Go to Google Search Console → URL Inspection
   - Paste each blog post URL
   - Click "Request Indexing" for every post

3. **Verify sitemap includes blog posts:**
   - Check `https://www.kindbag.co/sitemap.xml`
   - Confirm all `/blogs/news/` URLs are listed
   - Submit sitemap in Google Search Console if not already done

### 4.2 Fix Duplicate Content Between UK & US (Priority 1)

**Problem:** Same blog posts exist on both `www.kindbag.co/blogs/news/` and `us.kindbag.co/blogs/news/`. Google doesn't know which to rank.

**Fix:**
```html
<!-- On www.kindbag.co (UK) pages: -->
<link rel="alternate" hreflang="en-gb" href="https://www.kindbag.co/blogs/news/article-slug" />
<link rel="alternate" hreflang="en-us" href="https://us.kindbag.co/blogs/news/article-slug" />
<link rel="alternate" hreflang="x-default" href="https://www.kindbag.co/blogs/news/article-slug" />

<!-- On us.kindbag.co (US) pages: -->
<link rel="alternate" hreflang="en-us" href="https://us.kindbag.co/blogs/news/article-slug" />
<link rel="alternate" hreflang="en-gb" href="https://www.kindbag.co/blogs/news/article-slug" />
<link rel="alternate" hreflang="x-default" href="https://www.kindbag.co/blogs/news/article-slug" />
```

- Apply these to EVERY page (products, collections, blog posts)
- Ensure both versions are in the sitemap with hreflang annotations

### 4.3 Fix Shopify URL Parameters (Priority 2)

**Problem:** URLs indexed with `?shpxid=...` parameters create duplicates.

**Fix:**
```html
<!-- Add canonical tags that strip parameters -->
<link rel="canonical" href="https://www.kindbag.co/blogs/news/article-slug" />
```

Shopify usually handles this automatically, but verify in your theme's `<head>` that canonical tags are present and clean.

### 4.4 Robots.txt Review (Priority 2)

Ensure your `robots.txt` is not blocking:
- `/blogs/`
- `/collections/`
- `/products/`

And IS blocking:
- `/cart`
- `/checkout`
- `/account`
- `/*?shpxid=*`

### 4.5 Core Web Vitals (Priority 3)

Run `https://pagespeed.web.dev/` on:
- Homepage
- Top collection page
- Top product page
- A blog post

**Target scores:**
| Metric | Target |
|--------|--------|
| LCP (Largest Contentful Paint) | < 2.5s |
| INP (Interaction to Next Paint) | < 200ms |
| CLS (Cumulative Layout Shift) | < 0.1 |

**Common Shopify fixes:**
- Compress and lazy-load images
- Remove unused Shopify apps (they inject scripts)
- Minimize custom JavaScript
- Use Shopify's built-in image optimization

---

## 5. Schema Markup Plan

### Product Pages
```json
{
  "@context": "https://schema.org",
  "@type": "Product",
  "name": "Recycled Reusable Bag - Floral",
  "image": ["https://www.kindbag.co/image.jpg"],
  "description": "Reusable shopping bag made from 100% recycled plastic bottles. Holds up to 20kg. Machine washable. Folds into attached pouch.",
  "sku": "KB-FLORAL-MED",
  "brand": {
    "@type": "Brand",
    "name": "Kind Bag"
  },
  "material": "Recycled PET (rPET)",
  "offers": {
    "@type": "Offer",
    "price": "9.95",
    "priceCurrency": "GBP",
    "availability": "https://schema.org/InStock",
    "url": "https://www.kindbag.co/products/reusable-bag-floral",
    "shippingDetails": {
      "@type": "OfferShippingDetails",
      "shippingRate": { "@type": "MonetaryAmount", "value": "0", "currency": "GBP" },
      "deliveryTime": { "@type": "ShippingDeliveryTime", "handlingTime": { "@type": "QuantitativeValue", "minValue": 1, "maxValue": 3, "unitCode": "DAY" } }
    }
  },
  "aggregateRating": {
    "@type": "AggregateRating",
    "ratingValue": "4.8",
    "reviewCount": "150"
  },
  "hasCertification": {
    "@type": "Certification",
    "name": "B Corp Certified"
  }
}
```

### Organization (Site-wide)
```json
{
  "@context": "https://schema.org",
  "@type": "Organization",
  "name": "Kind Bag",
  "url": "https://www.kindbag.co",
  "logo": "https://www.kindbag.co/logo.png",
  "foundingDate": "2019",
  "founder": { "@type": "Person", "name": "Maria" },
  "description": "B Corp certified, women-owned London brand creating reusable bags from 100% recycled plastic bottles",
  "sameAs": [
    "https://www.instagram.com/kindbag",
    "https://www.trustpilot.com/review/www.kindbag.co"
  ],
  "hasCredential": {
    "@type": "EducationalOccupationalCredential",
    "credentialCategory": "B Corp Certification"
  }
}
```

### Blog Posts
```json
{
  "@context": "https://schema.org",
  "@type": "BlogPosting",
  "headline": "RPET vs. Other Sustainable Bag Materials",
  "author": { "@type": "Organization", "name": "Kind Bag" },
  "publisher": { "@type": "Organization", "name": "Kind Bag" },
  "datePublished": "2025-09-14",
  "image": "https://www.kindbag.co/blog-image.jpg"
}
```

### FAQ Schema (on collection and product pages)
```json
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "What are Kind Bags made from?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Every Kind Bag is made from 100% recycled plastic bottles (rPET fabric). Each medium bag saves 6 plastic bottles from landfill and oceans."
      }
    },
    {
      "@type": "Question",
      "name": "How much weight can a Kind Bag hold?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Kind Bags can hold up to 20kg despite being lightweight and foldable."
      }
    },
    {
      "@type": "Question",
      "name": "Are Kind Bags machine washable?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Yes! All Kind Bags are machine washable. Simply wash on a cold cycle and air dry."
      }
    }
  ]
}
```

---

## 6. Content Strategy

### 6.1 Fix Existing Blog Posts

| Post | Issue | Action |
|------|-------|--------|
| Happy Eco News (monthly series) | Thin content, no SEO value | Either bulk up to 800+ words with unique commentary or noindex these |
| What is RPET Fabric? | Good topic, check word count | Expand to 1,200+ words, add images, internal links to products |
| RPET vs. Other Materials | Good topic | Add comparison table, link to specific products |
| From Bottle to Bag | Good topic | Add process images/infographic, link to products |
| Sustainable Wardrobe | Dated (2021) | Update with 2026 data, refresh publish date |
| Eco-Friendly Beauty Products | Off-topic for your niche | Consider noindexing — doesn't drive bag sales |

### 6.2 New Content Calendar (Monthly)

#### Month 1-2: Foundation Content (High-Priority)
| Week | Title | Target Keyword | Type |
|------|-------|---------------|------|
| 1 | "Best Reusable Bags UK 2026: Complete Buyer's Guide" | best reusable bags uk | Buying guide |
| 2 | "Cotton Tote vs Recycled Plastic Bag: Which Is Actually Better for the Planet?" | cotton tote bag vs plastic | Comparison |
| 3 | "How to Wash Reusable Bags (Without Ruining Them)" | how to wash reusable bags | How-to |
| 4 | "What Does B Corp Certification Mean? Why It Matters for the Products You Buy" | what does B Corp mean | Educational |
| 5 | "How Many Times Do You Need to Reuse a Bag? The Real Numbers" | how many times reuse bag | Data-driven |
| 6 | "The Complete Guide to Sustainable Bags: Materials, Brands & What to Look For" | sustainable bags guide | Pillar page |
| 7 | "10 Easy Zero-Waste Shopping Tips for Beginners" | zero waste shopping tips | Listicle |
| 8 | "Reusable Bags for Groceries: What to Look for in 2026" | reusable bags for groceries | Buying guide |

#### Month 3-4: Product-Led Content
| Title | Target Keyword |
|-------|---------------|
| "What is RPET? The Complete Guide to Recycled Plastic Fabric" | what is RPET (UPDATE existing) |
| "Kind Bag vs Baggu: Which Reusable Bag Is Right for You?" | kind bag vs baggu |
| "Best Reusable Lunch Bags for Work & School" | best reusable lunch bags |
| "Why Foldable Bags Are the Smartest Shopping Accessory" | foldable shopping bags |

#### Month 5-6: Authority Content
| Title | Target Keyword |
|-------|---------------|
| "From Ocean Plastic to Fashion: How Kind Bag Saves 10 Million Bottles" | ocean plastic recycling |
| "The Real Environmental Cost of Single-Use Bags (With Data)" | environmental cost plastic bags |
| "How We Make Our Bags: A Factory Tour" | Kind Bag how it's made |
| "Our B Corp Journey: What We Learned Getting Certified" | B Corp certification process |

#### Ongoing (Monthly)
- 1 buying guide or comparison post
- 1 sustainability/educational post
- Update older posts with fresh data and new internal links

### 6.3 Content Quality Requirements
- **Minimum 800 words** per blog post (1,200+ for pillar pages)
- **At least 2 internal links** to product/collection pages per post
- **At least 1 internal link** to another blog post
- **Original images** or branded graphics (not stock photos)
- **Clear H1 → H2 → H3 heading hierarchy** with keywords
- **Meta description** written for every post (150-160 characters)
- **Alt text** on every image with descriptive, keyword-relevant text

---

## 7. Internal Linking Strategy

### Current Problem
Blog posts don't link to products. Product pages don't link to blog content. This wastes link equity and makes it harder for Google to discover and index pages.

### Fix
| From | To | How |
|------|----|-----|
| Blog posts about materials | Reusable bag collection pages | "Shop our recycled bags" CTAs |
| Blog posts about sustainability | About/sustainability page | Contextual links |
| Product pages | Relevant blog posts | "Learn more about RPET" links |
| Collection pages | Buying guide blog posts | "Read our buying guide" section |
| Homepage | Top blog posts | "From the Blog" section |
| Blog posts | Other blog posts | "Related reading" links at the bottom |

### Collection Page Improvements
Add 200-400 words of SEO copy to each collection page:
- `/collections/reusable-bags` — intro paragraph about reusable bags + FAQ
- `/collections/hackney-backpacks-recycled` — intro about recycled backpacks
- `/collections/lunch-bags` — intro about sustainable lunch bags

---

## 8. Link Building & PR Strategy

### Quick Wins
| Tactic | Action | Expected Links |
|--------|--------|---------------|
| "Best Reusable Bags" roundups | Pitch Kind Bag to bloggers writing these lists | 5-10 |
| B Corp directory | Ensure Kind Bag is listed with backlink | 1 |
| Sustainability publications | Pitch founder story / brand story | 3-5 |
| Student discount directories | List on student discount sites | 2-3 |
| Eco-friendly gift guides | Pitch for holiday/seasonal guides | 5-10 |

### Medium-Term
| Tactic | Action |
|--------|--------|
| Charity partnerships | Co-create content with WEA and other partners — get backlinks from their sites |
| Press / PR | Pitch "10 million bottles saved" milestone to eco publications |
| Podcast appearances | Founder interviews on sustainability podcasts |
| University partnerships | Sponsor eco events, get .edu backlinks |

### Avoid
- Buying links from link farms
- Mass directory submissions
- PBN (Private Blog Network) links
- Any link scheme that violates Google guidelines

---

## 9. AI Search Optimization (GEO)

Google AI Overviews and ChatGPT web search are increasingly answering product queries. To get cited:

- [ ] Include clear product specs (weight capacity, dimensions, materials) in structured format
- [ ] Use Product schema with full details
- [ ] Create comparison tables that AI can parse (Kind Bag vs competitors)
- [ ] Write authoritative FAQ content with clear, concise answers
- [ ] Maintain consistent product data across your site, Google Merchant Center, and any marketplaces
- [ ] Include genuine review content with AggregateRating schema
- [ ] Publish original research / data (e.g., "10M bottles saved" with methodology)

---

## 10. Implementation Roadmap

### Phase 1 — Emergency Fixes (Weeks 1-2)
- [ ] **Check Google Search Console** for indexing errors — find out exactly why blog posts aren't indexed
- [ ] **Request indexing** for all existing blog posts via URL Inspection tool
- [ ] **Verify sitemap** includes all blog, product, and collection URLs
- [ ] **Add canonical tags** to all pages (strip `shpxid` parameters)
- [ ] **Add hreflang tags** to all pages on both UK and US stores
- [ ] **Run PageSpeed Insights** on key pages and document baseline scores
- [ ] **Respond to negative Trustpilot reviews** publicly

### Phase 2 — Foundation (Weeks 3-8)
- [ ] **Add Product schema** to all product pages (use Shopify app or theme code)
- [ ] **Add Organization schema** site-wide
- [ ] **Add FAQ schema** to top collection pages
- [ ] **Write SEO copy** for top 5 collection pages (200-400 words each)
- [ ] **Publish first 4 blog posts** from content calendar
- [ ] **Update existing blog posts** — expand thin content, add internal links
- [ ] **Add "Related Products" links** to all blog posts
- [ ] **Add "From the Blog" section** to homepage
- [ ] **Optimize all image alt text** across the site
- [ ] **Set up Google Merchant Center** for free product listings (if not done)

### Phase 3 — Growth (Weeks 9-20)
- [ ] **Publish 2 blog posts per month** consistently
- [ ] **Create pillar page** "Complete Guide to Sustainable Bags"
- [ ] **Pitch to 10 "best reusable bags" roundup articles** for link building
- [ ] **Submit to B Corp directory** and sustainability directories
- [ ] **Create comparison content** (Kind Bag vs Baggu, etc.)
- [ ] **Add BlogPosting schema** to all blog posts
- [ ] **Build internal linking** between all blog posts and products
- [ ] **Optimize for featured snippets** — add FAQ sections to high-traffic pages
- [ ] **Monitor Core Web Vitals** monthly and fix issues

### Phase 4 — Authority (Months 6-12)
- [ ] **Launch PR campaign** around "10 million bottles saved" milestone
- [ ] **Create original data/research content** about plastic waste
- [ ] **Pitch founder for podcast interviews** on sustainability
- [ ] **Expand to seasonal content** (holiday gift guides, back-to-school, etc.)
- [ ] **Build university/charity partnerships** for .edu and .org backlinks
- [ ] **Create video content** (factory tour, how bags are made)
- [ ] **Explore programmatic SEO** for pattern-based product pages
- [ ] **Review and refresh** all content quarterly

---

## 11. KPI Targets

| Metric | Current (Estimated) | 3 Months | 6 Months | 12 Months |
|--------|---------------------|----------|----------|-----------|
| Indexed blog posts | ~7 | 20+ | 35+ | 50+ |
| Organic traffic (monthly) | Unknown — check GA | +30% | +80% | +150% |
| Keywords ranking (top 50) | Unknown — check GSC | +50 | +150 | +300 |
| Keywords ranking (top 10) | Unknown — check GSC | +10 | +30 | +60 |
| Domain Authority (Moz) | Unknown — check Moz | +3 | +8 | +15 |
| Backlinks | Unknown — check Ahrefs | +20 | +50 | +100 |
| Core Web Vitals | Unknown — test now | All green | All green | All green |
| Rich results (products w/ stars) | 0 | 50%+ products | 90%+ products | 100% products |

---

## 12. Tools You Need

| Tool | Purpose | Cost |
|------|---------|------|
| **Google Search Console** | Indexing, rankings, errors | Free |
| **Google Analytics 4** | Traffic, conversions | Free |
| **Google PageSpeed Insights** | Core Web Vitals | Free |
| **Google Merchant Center** | Free product listings in search | Free |
| **Ahrefs or Semrush** | Keyword research, backlink monitoring, competitor analysis | ~$99-199/mo |
| **Schema App or JSON-LD for SEO (Shopify)** | Structured data implementation | ~$0-15/mo |

---

## 13. Top 5 Priorities (Do These First)

1. **Log into Google Search Console RIGHT NOW** and check why blog posts aren't indexed — this is your biggest quick win
2. **Add hreflang tags** between UK and US stores to fix duplicate content
3. **Add Product schema** to all product pages for star ratings in search
4. **Publish 2 new SEO-optimized blog posts** targeting "best reusable bags UK" and "cotton tote vs recycled bag"
5. **Pitch Kind Bag to 5 "best reusable bags" roundup articles** for backlinks

These 5 actions alone will have more impact than anything else in this plan.

---

*Generated using claude-seo skill | Source: https://github.com/AgriciDaniel/claude-seo*
