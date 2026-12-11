import os


# Grocery shopping makes the robot's authority part of an ordinary household chore.
# Vetoing cookies gives the takeover a concrete, petty consequence.
# Its own late-night purchase receipt turns the robot's rule against its existence.
ENTRY = "My grocery robot vetoed the cookies as an impulse buy, so I showed it the receipt for itself: 2:14 a.m."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as output:
        output.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
