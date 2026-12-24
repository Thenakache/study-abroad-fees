# China University Fees

A simple, static website where students can look up and compare what universities in China charge international students: yearly tuition, full course tuition, application fee and hostel cost. Every figure links to the page it was taken from, with the date it was checked.

## What's in it

| File | What it does |
| --- | --- |
| `index.html` | The page: search, field filter, sort, max tuition, RMB to INR rate, side-by-side compare (up to 3) |
| `data.js` | All university data, one entry per program, with source link, date checked and status |
| `app.js` | Filtering, sorting, the compare table and INR conversion |
| `style.css` | Styling; works on phones |

No build step, no framework, no server code.

## Universities covered (10 programs at 8 universities)

All fees are in RMB per academic year, read on 24 Dec 2026.

| University | Program | Tuition / year | Intake year on source | Status |
| --- | --- | --- | --- | --- |
| Fudan University | MBBS (English) | 75,000 | 2026 | Confirmed |
| Shanghai Jiao Tong University School of Medicine | MBBS (English) | 75,000 | 2026 | Confirmed |
| Capital Medical University | Clinical Medicine (English) | 50,000 | 2026 | Confirmed |
| Tongji University | MBBS (English) | 45,000 | 2024 | Check again |
| Sichuan University | Clinical Medicine (MBBS) | 45,000 | Not stated | Check again |
| Sichuan University | Science and engineering | 22,000 | Not stated | Check again |
| Sichuan University | Humanities, economics and management | 17,500 | Not stated | Check again |
| Xi'an Jiaotong University | MBBS (English) | 40,000 | 2026 | Confirmed |
| Xiamen University | MBBS (English) | 38,000 | 2026 | Confirmed |
| Nanjing Medical University | MBBS (English) | 34,000 | 2026 | Confirmed |

**Confirmed** means the figure was read on the university's own page for the intake year shown. **Check again** means the source page is older or gives no year. Sources are listed in `data.js` and on each card.

## Run it locally

Open `index.html` in any browser. That's it.

## Put it online

Any static host works. Two easy options:

- **GitHub Pages:** in the repository, go to Settings > Pages, choose "Deploy from a branch", pick `main` and `/ (root)`. Note that on a free GitHub plan, Pages needs the repository to be public.
- **Netlify Drop:** drag the folder onto https://app.netlify.com/drop.

## Add or update a university

Add an entry to `data.js` with these fields:

```js
{
  name: "University name",
  city: "City",
  program: "MBBS (English-taught)",
  category: "Medicine",          // used by the Field filter
  years: 6,                      // null if the source doesn't say
  intake: "2026",                // intake year the source covers
  tuition: 40000,                // RMB per year
  applicationFee: 600,           // null if not stated
  housing: 8000,                 // RMB per year, null if not stated
  housingNote: "What the source says about hostels",
  notes: "Anything else from the source",
  source: "https://...",         // the page you read
  sourceName: "Short name of that page",
  checked: "2026-12-24",         // date you read it
  status: "confirmed"            // or "check"
}
```

Only add figures you read on a source page, and keep the source and date with them.

## Disclaimer

This is an independent comparison, not an official site of any university or agency. Fees change; confirm with the university before paying.
