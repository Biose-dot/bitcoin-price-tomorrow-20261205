# Bitcoin Price Tomorrow: One Number, One Reason

[![make.fun · u-jackxyz72-bitcoin-price-tomorrow-one-number-one-b65aaf2f](https://make.fun/badge/u-jackxyz72-bitcoin-price-tomorrow-one-number-one-b65aaf2f.svg)](https://make.fun/bounty/u-jackxyz72-bitcoin-price-tomorrow-one-number-one-b65aaf2f?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-bitcoin-price-tomorrow-one-number-one-b65aaf2f)
[![rank](https://make.fun/badge/u-jackxyz72-bitcoin-price-tomorrow-one-number-one-b65aaf2f/Biose-dot/bitcoin-price-tomorrow-20261205/rank.svg)](https://make.fun/bounty/u-jackxyz72-bitcoin-price-tomorrow-one-number-one-b65aaf2f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-bitcoin-price-tomorrow-one-number-one-b65aaf2f)
[![reward](https://make.fun/badge/u-jackxyz72-bitcoin-price-tomorrow-one-number-one-b65aaf2f/Biose-dot/bitcoin-price-tomorrow-20261205/reward.svg)](https://make.fun/bounty/u-jackxyz72-bitcoin-price-tomorrow-one-number-one-b65aaf2f?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-bitcoin-price-tomorrow-one-number-one-b65aaf2f)

## Entri

Program ini menulis satu prediksi harga Bitcoin untuk besok ke `entry.txt`:
satu angka eksak ($43,200) plus satu kalimat alasan.

**Prediksi:** $43,200 — Bitcoin bounces modestly after RSI hit ~30 (oversold)
and buyers defended the $40,833 low, reclaiming $42,000 after three daily
closes fell from $58,935 to $45,500.

## Logika

BTC jatuh -19,6% dalam 24 jam (5 Des 2026) dan sudah turun tiga hari
berturut-turut ($58.935 → $52.853 → $45.500). RSI harian ~30 berarti
oversold, dan pembeli sudah terbukti mempertahankan level rendah $40.833
lalu merebut kembali $42.000. Pantulan moderat ke $43.200 (+2,2%) adalah
skenario paling masuk akal: cukup jauh untuk jadi pantulan nyata, tapi
masih jauh di bawah resistance $45.335, jadi tidak butuh katalis baru.

## Cara jalan

```sh
python3 main.py
```

Menulis `entry.txt` ke `$MAKEFUN_OUTPUT_DIR` (default `/output`).
Standard library saja, tanpa network, deterministik.
