# Data register

Every dataset used in this project, where it came from, and what the licence allows.

| Dataset | Source | Licence | Downloaded | Notes |
|---|---|---|---|---|
| FreshRetailNet-50K | Hugging Face dataset (Dingdong); paper: [arXiv 2505.16319](https://arxiv.org/abs/2505.16319) | CC BY 4.0 (from the [Hugging Face dataset card](https://huggingface.co/datasets/Dingdong-Inc/FreshRetailNet-50K)) | 2026-12-01 | Hourly sales, 865 perishable products, 898 stores, 18 cities, 50,000 store-product series, stockout flags, discounts, weather. Train 4,500,000 rows (90 days), eval 350,000 rows (7 days). Downloaded with `src/download_data.py`. **Product count:** the paper abstract (arXiv 2505.16319) says 863 SKUs; the released data has 865 product_ids (0 to 864), matching the Hugging Face card; the difference is not explained by the data. |
| Context figures | [UNEP Food Waste Index 2024, via UN News](https://news.un.org/en/node/1148036) | Cited, not re-hosted | _date_ | 1.05 bn tonnes wasted in 2022; 131 Mt in retail. |

**Policy:** raw files stay in `data/raw/` and are never committed. Published outputs are code, aggregates and charts.
