# AI receptionist cost calculator (open source)

A small, dependency-free calculator: estimate the call minutes a business needs per month and list the AI receptionists whose **published** entry price fits a budget. It reads `data.json`, built from the open dataset in this repository (395 vendors, prices read on each vendor's own site, December 2026).

- Live: https://avirel-ai.github.io/ai-receptionist-prices-2026/calculator/
- Data and method: https://avirel.ai/guides/ai-receptionist-prices-2026 · DOI 10.5281/zenodo.25453946
- Licence: code MIT, data CC BY 4.0. Disclosure: maintained by Avirel, which makes an AI receptionist and is excluded from the data.

## Embed it on your site

```html
<iframe src="https://avirel-ai.github.io/ai-receptionist-prices-2026/calculator/" width="100%" height="620" style="border:0" loading="lazy" title="AI receptionist cost calculator"></iframe>
<p style="font-size:12px">Calculator and data: <a href="https://avirel.ai/guides/ai-receptionist-prices-2026">AI Receptionist Prices 2026</a> by Avirel (CC BY 4.0).</p>
```

## Rebuild the data

```bash
python3 calculator/build_data.py
```
