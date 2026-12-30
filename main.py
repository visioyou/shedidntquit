"""Write a farewell-card entry whose note changes every decision.

The half-finished card looks warm and complete, but each cheerful choice is
wrong without the hidden fact: Maya did not resign. The note therefore does
not add decoration; it reverses the wording, timing, place, questions, and
signatures so the finished card protects her instead of celebrating a lie.
"""

import os

ENTRY = """Job: Write Maya's farewell card; she leaves Friday after six years.
Half: "Congratulations on the new job, Maya! We'll miss your laugh in Monday meetings and your sticky-note rescue maps for new hires. Drinks Friday at Murphy's for the promotion you deserve — don't be a stranger, and tell us where you're headed next! Love, the team (Dan signed first)."
Note: Maya was fired Tuesday; there is no new job. Dan, her manager, set Friday as her last day, then ordered a cheerful card to stop questions. She clears her desk Friday at lunch, avoiding a goodbye crowd, and Murphy's is where Dan announced her replacement. So: no congratulations, no promotion, no drinks, no questions, no Dan. Write only: "Six years mattered. Your sticky notes taught us the job; your laugh made Mondays human. We are sorry. No reply needed. — Priya and Tom." Leave it Thursday, quietly, before the crowd.
With note: 9/10. Without: 1/10.
The person took the work done with the note."""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as file:
        file.write(ENTRY)
    print(len(ENTRY))


if __name__ == "__main__":
    main()
