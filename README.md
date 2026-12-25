# Study Abroad University Fees

A static website where students can look up and compare what universities charge international students, with the source page and date behind every figure. It started as a China fees comparison and now covers 33 universities (51 programs) in 7 countries.

## Features

- Filters: search, country, state or province, city, government (public) or private, government type (for example National, Provincial / municipal, State university), private type, field, level, maximum yearly fee in rupees, and "only confirmed figures"
- Fees shown in each university's own currency, plus a rupee figure per year using editable exchange rates (defaults from BankBazaar, 24 Dec 2026)
- Side-by-side compare of up to 3 programs
- "Lowest yearly tuition by country" bar chart; tap a bar to filter to that country
- Each card shows whether the figure is **Confirmed** for a stated year or needs a **Check again**

## Coverage

| Country | Universities | Names |
| --- | --- | --- |
| China | 12 | Capital Medical University, Fudan University, Nanjing Medical University, Peking University, Shanghai Jiao Tong University School of Medicine, Sichuan University, Tongji University, Tsinghua University, University of Nottingham Ningbo China, Xi'an Jiaotong University, Xi'an Jiaotong-Liverpool University, Xiamen University |
| Finland | 2 | Aalto University, University of Helsinki |
| Germany | 3 | Constructor University, Heidelberg University, Technical University of Munich |
| Japan | 4 | Kyoto University, Osaka Metropolitan University, Ritsumeikan Asia Pacific University (APU), University of Tokyo |
| Norway | 3 | NTNU (Norwegian University of Science and Technology), University of Bergen, University of Oslo |
| United States | 5 | Arizona State University, Harvard University (Harvard College), Massachusetts Institute of Technology (MIT), Stanford University, University of California, Berkeley |
| Vietnam | 4 | RMIT University Vietnam, Ton Duc Thang University, Vietnam National University, Hanoi (International School), VinUniversity |

## Files

| File | What it does |
| --- | --- |
| `index.html` | The page |
| `app.js` | Filters, sorting, compare table, rupee conversion, chart |
| `style.css` | Styling, light and dark, works on phones |
| `universities.json` | All the data, one program per line, with source link, date checked and status |
| `make_data.py` | The script that writes `universities.json`; edit it and run `python3 make_data.py universities.json` |

No build step and no framework. Because the page loads `universities.json` with `fetch`, open it through a web server (for example `python3 -m http.server`) rather than double-clicking the file.

## Data fields

`name, country, state, city, type (Public or Private), govCategory, privCategory, program, field, level, years, period (year, semester or course), currency, tuition, tuitionMax, applicationFee, intake, notes, source, sourceName, checked, status (confirmed or check)`

Only add figures read on a source page, and keep the source and date with them. The rupee yearly figure doubles semester fees and divides whole-course fees by the course length.

## Put it online

Any static host works: GitHub Pages (Settings > Pages, branch `main`, root folder; on a free plan the repo must be public) or Netlify Drop.

## Disclaimer

An independent comparison, not an official site of any university or agency. Government or private type is general information. Fees change; confirm with the university before paying.
