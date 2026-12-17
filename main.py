"""Cold email formula entry.

One reusable formula: three subject lines, a personalized
opener with placeholders, one clear call to action, and a
short follow-up a rep can send without rewriting anything.
"""

import os

TEXT = """SUBJECT (pick one): {{first_name}}, quick idea for {{company}} / Saw {{trigger}} — worth 12 minutes? / {{pain}} at {{company}}, fixed in {{timeframe}}
OPENER: Hi {{first_name}} — noticed {{specific_trigger: hiring, launch, review, post}}. Teams like {{peer_company}} hit {{pain}} right after that, and it usually costs {{cost}}.
OFFER: We help {{role}}s get {{outcome}} in {{timeframe}} without {{usual_headache}}. {{Proof: one number, one named result.}}
CTA: Open to a 12-minute look this Thursday? If it is not relevant, reply "no" and I will close the loop.
P.S. Happy to send the 3-step teardown first if a call is too much.
FOLLOW-UP (day 3): {{first_name}}, floating this up — should I send the teardown, or is {{pain}} handled for now? Either answer helps."""


def main() -> None:
    assert 1 <= len(TEXT) <= 1000, len(TEXT)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
