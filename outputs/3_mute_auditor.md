# Mute vs. Sound-On Video Auditor

- **Input:** `inputs/3_mute_auditor.mp4`
- **Metrics:** 540 tokens | 24.60s | 21.95 tok/s

## Pass 1: Silent Video Only (`use_audio=False`)
- Camera scans a refrigerated beverage shelf stocked with Vitamin C drinks, *Alienergy* electrolyte water, and jasmine tea.
- At `[00:15 – 00:28]`, a hand lifts the white *Alienergy* bottle to inspect the label, though the selection reason is unclear without sound.

## Pass 2: Video + Original Soundtrack (`use_audio=True`)
- Spoken commentary explains the nutritional comparison (zero sugar, zero calories, electrolyte content) while scanning the cooler.
- At `[00:15 – 00:28]`, the speaker highlights the 0-sugar label and lychee sea-salt flavor when picking up the white bottle.

## Mute-Friendliness Score & Captions
- **Score:** **6 / 10**
- **`[00:04]`** Add hook caption summarizing the beverage comparison goal.
- **`[00:17]`** Add callout badge: `0 Sugar • 0 Calories • >=200mg Electrolytes` when lifting the bottle.

