# rains-card

RP2040 を載せた、名刺サイズ（91 × 55 mm）の基板です。部品を付けて USB-C でつなぐと、4 個の LED が光る小さなマイコンボードになります。

An RP2040 board the size of a business card (91 × 55 mm). Fit the parts, plug in USB-C, and four LEDs light up.

![Preview](docs/preview.png)

> **まだ実物で動作を確認していません。** 設計ルールの検査だけ済んでいます。作る場合は少ない枚数で試してください。
>
> **Not yet tested on real hardware.** Only design rule checks have been run. Please try a small batch first.

## 中身 / Contents

| フォルダ | 内容 |
|---|---|
| `kicad/` | KiCad 7 以降で開ける回路図と基板 / schematic and board (KiCad 7 or later) |
| `manufacturing/` | ガーバー、部品表、部品の配置データ / Gerbers, BOM, centroid |
| `firmware/` | LED を光らせる MicroPython プログラム / LED program |
| `docs/` | 回路図の PDF と画像 / schematic PDF and preview |

## 仕様 / Specifications

- RP2040、2 MB フラッシュ、USB-C、3.3 V レギュレーター
- LED 4 個（GPIO18〜21）、USER ボタン（GPIO22）、BOOT ボタン
- 金の端子に GP0〜GP17、5V、3V3、RUN、GND。信号は 3.3 V 用
- 基板：2 層、1.0 mm、最小の線幅 0.15 mm、間隔 0.13 mm、穴 0.3 mm
- 部品：41 個、すべて表面

## 作り方 / How to build

1. `kicad/rains-card.kicad_pro` を開き、「YOUR NAME」などを自分のものに変える
2. 変えた場合は、ガーバーを出力し直す
3. 基板メーカーに `manufacturing/` の 3 つを送り、部品の実装（PCB assembly）も頼む。仕上げは金メッキ（ENIG）がおすすめ
4. 届いたら BOOT を押しながら PC に USB でつなぎ、Raspberry Pi Pico 用の MicroPython（`.uf2`）をコピーする
5. Thonny などで `firmware/main.py` を `main.py` という名前で保存する

RP2040 の端子は 0.4 mm 間隔、抵抗の多くは 1.0 × 0.5 mm なので、手はんだは難しいです。メーカーでの実装をおすすめします。

注文前に、USB-C の固定足が 1.0 mm の基板に合うかと、RP2040 の下の穴をふさぐ必要があるかを、メーカーに確認してください。

## ライセンス / License

MIT License。自由に作って改造できます。著作権表示とライセンス文は残してください。

`kicad/fonts/osifont.ttf` は別のライセンスです。同じフォルダの `osifont-LICENSE.txt` を見てください。部品の形の一部は KiCad 公式ライブラリのもので、KiCad ライブラリのライセンスに従います。

This is an independent project and is not affiliated with Raspberry Pi Ltd.
