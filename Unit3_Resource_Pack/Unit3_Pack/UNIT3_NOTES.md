# Unit 3 notes: Measures of Central Tendency
Source: IGNOU Unit 3 (Prof. Suhas Shetgovekar), in our own words.

## Concept
A measure of central tendency is one value that describes the centre of a data set.
It summarises data, reduces it to one figure, helps estimate the population mean, supports decisions and allows comparison.

A good measure is clearly defined, easy to compute, based on all the data, taken from a representative sample, stable across samples, resistant to outliers and usable in further maths.

## The three measures
| Measure | Meaning | Best for |
|---|---|---|
| Mean | total ÷ count | interval/ratio data, roughly normal |
| Median | middle of sorted data (P50) | ordinal or skewed data |
| Mode | most frequent value | nominal data |

## Properties, advantages, limitations
**Mean.** Uses every score; deviations from it sum to zero; good for further maths; stable across samples. Affected by outliers and skew; cannot be computed with open-ended classes or missing scores.

**Median.** Resists outliers; works with skewed and open-ended data. Needs sorting; ignores the size of most values; less stable than the mean.

**Mode.** Works on categories; found by inspection; not affected by outliers. May be absent or multiple; ignores most data; unstable; little use in further maths.

## Formulas
- Ungrouped mean: `M = ΣX / N`
- Grouped mean: `M = ΣfX / N`
- Assumed mean: `M = AM + (Σfx′ / N) × i`, where `x′ = (X − AM) / i`
- Median, odd count: the `(N+1)/2`-th sorted score
- Median, even count: average of the `N/2`-th and `(N/2+1)`-th scores
- Grouped median: `Md = L + [(N/2 − F) / fm] × i`
- Grouped mode, method 1: `Mode = 3 × Median − 2 × Mean` (approximation)
- Grouped mode, method 2: `Mo = L + [d1 / (d1 + d2)] × i`

## Exercise answers
| Exercise | Mean | Median | Mode |
|---|---|---|---|
| Worked: 10 scores | 45 | 37 | 34 |
| Worked: 30 students, grouped | 26 | 26.5 | 32 (method 2) |
| Progress IV Q1 | 49.8 | 45 | 67 |
| Progress IV Q2 | 28.92 | – | – |
| Unit end Q4 | 56.2 | 55 | 54 |
| Unit end Q5 | 30.75 | 30.61 | 50.93 (method 2), 30.33 (method 1) |

In Q5 the frequencies are nearly flat, so the mode says little.

**Unit end Q1 (concept and good measure).** See Concept above.

**Unit end Q2 and Q3 (properties and limitations).** See Properties, advantages, limitations above.

## Textbook corrections (printed page numbers)
| Page | Printed | Correct |
|---|---|---|
| 79 | `(N/2 − F / fm)` | `(N/2 − F) / fm` |
| 81 | `54.522.5` | `22.5` |
| 81 | `1370 / 50` | `1345 / 50 = 26.9` |
| 82 | 30-student table beside the median working | working uses the 50-student table |
| 82 | `d1 / d1 + d2` | `d1 / (d1 + d2)` |
| 83 | d2 uses the class "below" | class above |
| 88 | grouped mean 28.83 | 28.92 with class 1–9 (28.83 assumes 0–9) |
