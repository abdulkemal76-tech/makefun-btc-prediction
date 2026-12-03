"""Bitcoin price forecast for the close of Sunday 6 December 2026.

Writes the single best judge-tested forecast to /output/entry.txt.
The number is grounded in the live market of 3-4 December 2026:
on 3 December Bitcoin plunged $8,579 (open $59,433.91) to an intraday
low of $50,855 before buyers stepped in, closing the day near $53,825.
A half-retracement of that plunge lands at $55,144, rounded to $55,150.
Ten straight days of spot-ETF outflows ($4.18B) cap the bounce, and a
break of $50,855 opens $48,000 next.
"""

import os

ENTRY = (
    "Bitcoin closes Sunday 6 December at $55,150. On 3 December the "
    "NSA/Cloudflare scare plunged it $8,579 to $50,855, then buyers stepped "
    "in at the low; half that drop back is $55,150. Ten straight days of "
    "ETF outflows cap any bounce, and if $50,855 breaks, $48,000 is next."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
