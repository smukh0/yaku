# How to calibrate Yaku for your land

Yaku has two settings you can change. This guide explains, in plain
language, how a community can choose values that fit its own soils
and canal. There is no single correct value: the people who know the
land decide, and Yaku only applies the numbers you give it.

## The two settings

- `--threshold 30` — the soil-moisture percentage below which Yaku
  suggests irrigating. The default is 30.
- `--tolerance 0.15` — the fraction of flow that may be lost between
  the upstream and downstream sensors before Yaku warns about a
  possible leak. The default is 0.15, meaning 15%.

Example:

```bash
python -m yaku readings.csv --threshold 30 --tolerance 0.15
```

## Choosing the moisture threshold

1. Start with the default (30) for a few days and watch what Yaku
   suggests alongside what you see in the field.
2. Note the sensor reading when the soil feels right for your crop,
   and the reading when plants first show stress. Sandy soils dry out
   faster and often need a higher threshold (irrigate sooner); clay
   soils hold water longer and may need a lower one.
3. If Yaku suggests irrigating when the soil is still wet enough,
   lower the threshold a little (for example 30 to 25). If plants are
   stressed before Yaku suggests watering, raise it a little
   (for example 30 to 35).
4. Change one step at a time and observe for several days before
   changing again. Different crops and growth stages may need
   different values, so revisit the choice each season.

## Choosing the leak tolerance

1. Start with the default (0.15). Some loss is normal: evaporation,
   seepage, and sensor error all make downstream flow smaller than
   upstream flow even in a healthy canal.
2. On a day when you have walked the canal and know there is no leak,
   compare the upstream and downstream readings. That difference is
   your canal's normal loss.
3. Set the tolerance a little above that normal loss. If Yaku warns
   about leaks that turn out not to exist, raise the tolerance
   slightly (for example 0.15 to 0.20). If a real leak was missed,
   lower it slightly (for example 0.15 to 0.10).
4. A warning means "inspect", not "there is definitely a leak".
   Always confirm by walking the canal before organising repair work.

## A simple routine

- Keep a notebook (paper is fine) of the date, the settings used,
  what Yaku suggested, and what you actually found in the field.
- Review the notebook together every few weeks and adjust one
  setting at a time.
- Share what you learn with neighbouring communities, but expect
  their best values to differ from yours.

## Limits

Yaku is a proof of concept with simple, transparent rules. It has not
been validated against real canals, and the sample data is synthetic.
Calibration makes the suggestions fit your land better, but local
knowledge always comes first.
