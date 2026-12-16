"""Write a reusable cold-email formula to /output/entry.txt."""

import os

FORMULA = """SUBJECT - pick one:
1. {{firstName}}, quick idea for {{company}}'s {{goal}}
2. Saw {{trigger}} at {{company}} - worth a look?
3. How {{similarCompany}} cut {{pain}} by {{result}}
4. One idea to {{outcome}} at {{company}}

Hi {{firstName}} - saw {{specific trigger: launch, hire, post or expansion}} at {{company}}. Teams like {{similarCompany}} use {{product}} to {{measurable outcome}} without {{usual cost or hassle}}.

If {{pain}} is on your list this quarter, I can show how it would work for {{company}} in 15 minutes - your workflow, no generic deck.

Open to it? Reply "yes" and I will send two times.

- {{yourName}}, {{yourCompany}}
P.S. Proof: {{one-line result or customer quote}}.

FOLLOW-UP (day 3, same thread):
Hi {{firstName}}, floating this up with something useful: I made a 1-page {{asset: teardown or checklist}} for {{company}}. Reply "send" and it is yours, no call needed. If {{pain}} is not a priority, reply "later" and I will close the loop. - {{yourName}}"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(FORMULA)


if __name__ == "__main__":
    main()
