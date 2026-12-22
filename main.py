#!/usr/bin/env python3

def main():
    # Funny excuse for forgetting to reply
    excuse = "Sorry I was busy training my pet rock to fetch the mail, but it kept dropping it in the ocean."
    with open('/output/entry.txt', 'w') as f:
        f.write(excuse)
    print("Entry written to /output/entry.txt")

if __name__ == "__main__":
    main()
