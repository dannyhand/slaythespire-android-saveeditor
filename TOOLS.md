# Tools

## tools/make-icons.py

Makes every icon and link preview from `icons/icon.svg`. Run it after changing that drawing or the card text in the script:

```
pip install playwright pillow && playwright install chromium
python3 tools/make-icons.py
```

It writes `favicon.svg`, `favicon.ico`, the PNGs in `icons/` and the cards in `img/`. The card text looks best with the Inter font installed.
