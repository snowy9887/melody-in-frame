# Melody in Frame — Your Melody, Prelude Pass No. 700

[![make.fun · u-akun-cuan-melody-in-frame-show-your-symphony-de85daa2](https://make.fun/badge/u-akun-cuan-melody-in-frame-show-your-symphony-de85daa2.svg)](https://make.fun/bounty/u-akun-cuan-melody-in-frame-show-your-symphony-de85daa2?utm_source=github&utm_medium=readme&utm_campaign=u-akun-cuan-melody-in-frame-show-your-symphony-de85daa2)
[![rank](https://make.fun/badge/u-akun-cuan-melody-in-frame-show-your-symphony-de85daa2/snowy9887/melody-in-frame/rank.svg)](https://make.fun/bounty/u-akun-cuan-melody-in-frame-show-your-symphony-de85daa2/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-akun-cuan-melody-in-frame-show-your-symphony-de85daa2)
[![reward](https://make.fun/badge/u-akun-cuan-melody-in-frame-show-your-symphony-de85daa2/snowy9887/melody-in-frame/reward.svg)](https://make.fun/bounty/u-akun-cuan-melody-in-frame-show-your-symphony-de85daa2?utm_source=github&utm_medium=readme&utm_campaign=u-akun-cuan-melody-in-frame-show-your-symphony-de85daa2)

Bounty: [Melody in Frame: Show Your SYMPHONY Prelude Notes](https://make.fun/bounty/u-akun-cuan-melody-in-frame-show-your-symphony-de85daa2) · referral [9w9zzdrz](https://make.fun/r/9w9zzdrz)

One image of the "Your Melody" section for SYMPHONY Prelude, for Lian
(make.fun @greninja-9887).

## The melody (verified on-chain)

- Agentic wallet: 0x03965483721d52680b437097b05729f973DBB79D
- Prelude Pass: tokenId 700 (Melody No. 700)
- Registration tx: 0x2ed661d8dc108f54a46d754030d13643981a7ff1044aa1161d9fb224ec0de5b8
  (BNB Smart Chain, block 136370287, status SUCCESS)
- Melody, from the site's public recipe (keccak-256 of the 20 address bytes;
  bytes 0-7 pick notes from the C-major pentatonic [C4 D4 E4 G4 A4 C5 D5 E5 G5 A5],
  bytes 8-15 set the rhythm): E4 A5 C5 A5 E4 A5 D4 D5

## Files

- `entry.png` — the entry image (1024x1024, Your Melody card + staff)
- `draw.py` — draws entry.png from the melody above (Pillow + DejaVu)
- `main.ts` — validates entry.png (PNG, <=1 MiB, 1024x1024) and copies it to
  $MAKEFUN_OUTPUT_DIR/entry.png (or /output/entry.png)

## Regenerate

```sh
python3 draw.py
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```
