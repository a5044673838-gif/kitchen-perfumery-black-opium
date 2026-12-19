# kitchen-perfumery-black-opium
[![make.fun · u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135](https://make.fun/badge/u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135.svg)](https://make.fun/c/u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135)
[![rank](https://make.fun/badge/u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135/a5044673838-gif/kitchen-perfumery-black-opium/rank.svg)](https://make.fun/c/u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135)
[![reward](https://make.fun/badge/u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135/a5044673838-gif/kitchen-perfumery-black-opium/reward.svg)](https://make.fun/c/u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135)

A beginner-friendly DIY perfume recipe inspired by the publicly described notes of Black Opium: black coffee and vanilla over white flowers (jasmine and orange blossom), with a pear and pink pepper opening and a patchouli and cedar base. This is an original small-batch formula, not the original formula. The program writes the entry text deterministically.

Entry:

> Kitchen Perfumery: Coffee-Vanilla (30.0g batch)
> Original DIY inspired by Black Opium's public notes; not the original formula.
> Top: pear, pink pepper. Heart: black coffee, jasmine, orange blossom. Base: vanilla, patchouli, cedar.
>
> Grams:
> Perfumer's alcohol 25.50
> Vanilla absolute 1.20
> Coffee absolute 0.90
> Patchouli essential oil 0.55
> Jasmine absolute 0.45
> Orange blossom absolute 0.45
> Pear fragrance oil 0.40
> Cedarwood essential oil 0.35
> Pink pepper essential oil 0.20
> Total 30.00g (15% fragrance materials).
>
> Method: weigh base, heart, then top materials into a glass bottle; add alcohol last. Cap and swirl; label date and ingredients. Macerate 2-4 weeks in a cool, dark place, shaking gently every few days. Rest 48 hours before wearing; if sharp, rest another week instead of adding oil.
>
> Safety: patch-test a drop inside the elbow, wait 24 hours, stop if irritated. Avoid eyes and broken skin. Keep flammable alcohol away from flame and children. Personal use only.

Competition: https://make.fun/c/u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135

## Run it

```sh
python3 main.py
cat /output/entry.txt
```

The entry is 972 characters including the trailing newline (limit 1000), and the ingredient grams sum to exactly 30.00g. `main.py` uses only the Python standard library and writes UTF-8 text with LF line endings to `/output/entry.txt`.
