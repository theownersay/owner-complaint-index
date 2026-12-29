# The Owner Complaint Index

What do people complain about after they buy something? This dataset counts it, from 10,481 owner reports on 215 products and services in 31 categories, espresso machines, office chairs, robot vacuums, running shoes, VPNs and more.

Live page with charts: **https://theownersay.com/data**

![Share of owner reports that complain about durability, one dot per model, by category](durability-by-model.png)

## A few things in it

- Reliability is the top complaint in 36% of owner reports on single-serve coffee makers, the highest share of any category.
- Among espresso machines, 35 of 57 reports on the Nespresso Vertuo Next raise reliability. For the Gemilai G3028A it is 0 of 81.
- For 1Password, 7% of reports complain about ease of use. For LastPass it is 43%.
- Office chair owners complain about adjustability (35%) more than about anything breaking.

## Files

`owner-complaint-index.csv`, one row per product and problem.

| Column | Meaning |
|---|---|
| `category` | Product category |
| `product` | Product or service name |
| `problem` | Topic of the complaint. Each category has its own list |
| `owner_reports` | Reports we hold on that product, the sample size |
| `complaints` | Reports that complain about the problem |
| `complaint_share` | `complaints` divided by `owner_reports` |
| `category_share` | The same share over every product in the category |
| `counted_on` | Date of the count |

`chart.py` draws the image above from the CSV, with no dependencies.

The same rows as JSON: https://theownersay.com/data/owner-complaint-index.json

## Ask from an assistant

Claude, ChatGPT, Copilot and other MCP clients can look a product up directly. Add this address as a connector. It is read only, free and needs no account.

```
https://theownersay.com/mcp
```

Four tools: `find_products`, `product_problems`, `fewest_complaints` and `list_categories`. `server.json` is the entry in the official MCP Registry (`com.theownersay/owner-complaints`).

## How to read it

- These are shares of reports, not failure rates. People write more when something goes wrong, so 30% does not mean three in ten units break. Compare products with each other, since the same bias touches all of them.
- A report is what one or more owners described in a public discussion. The texts are not included here, only the counts.
- Reports are sorted by topic automatically, so a single row can be off by a report or two. Shares on products with fewer than 30 reports move a lot.
- Newer models have had less time to break, so a low share on a recent product says less than the same share on an old one.
- Products with fewer than 10 reports are left out.

How reports are collected and checked: https://theownersay.com/methodology

## License and citation

[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Use it for anything, with credit and a link to https://theownersay.com/data.

> theOwnerSay (2026). The Owner Complaint Index. https://doi.org/10.5281/zenodo.25736926

Live page, https://theownersay.com/data

## Updates

Refreshed when we recount categories. Found something odd, or need another cut? contact@theownersay.com
