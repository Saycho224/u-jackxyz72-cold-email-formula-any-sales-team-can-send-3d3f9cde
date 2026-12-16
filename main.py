import os

ENTRY = """SUBJECT (pick 1):
1. [Name], [trigger] at [Company]?
2. Idea for [pain] at [Company]
3. Quick [result] question

Hi [Name],

Saw [specific trigger: launch / hire / post / funding] at [Company] — teams at that stage usually feel [pain] first, not [assumed pain]. We help [similar team] get [measurable result] by [mechanism in five words], without [common cost or hassle].

Worth a look? Reply 1 and I'll send the 3-line breakdown; reply 2 and I'll close the loop.

— [Your name], [Product]

FOLLOW-UP (day 3, same thread):
[Name], floating this up — if [pain] isn't a priority, reply 2 and I'll stop. If it is, reply 1 and I'll send exactly how [similar team] did it. No deck, no call needed.

Swap guide: trigger = one verifiable fact, never praise ("opened 12 support roles" beats "love your growth"); pain and result in the customer's words; one ask only. Send Tue–Thu morning; delete any bracket you cannot fill truthfully.
"""

def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
