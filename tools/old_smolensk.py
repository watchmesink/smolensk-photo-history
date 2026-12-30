"""Look up archived Old Smolensk articles and Amelin chapter leads offline."""
import argparse

from check import read_csv

BASE = "methods/old-smolensk/"


def norm(text):
    return text.casefold().replace("ё", "е")


def lookup(terms=(), period=None, via=None, page=None, post=None):
    rows = read_csv(BASE + "index.csv")
    ids = {r["post"] for r in rows}
    if page is not None:
        chapter = next((r for r in read_csv(BASE + "chapters.csv")
                        if int(r["first_page"]) <= page <= int(r["last_before_next"])), None)
        if not chapter:
            raise ValueError("Choose a page from 4 to 434 in the 2015 edition")
        ids &= set(chapter["topic_leads"].split())
    if post:
        target = next((r for r in rows if r["post"] == post), None)
        if not target:
            raise ValueError("Unknown post number")
        # Follow one step in both directions. Keep the starting article.
        ids &= ({post} | set(target["related_posts"].split()) |
                {r["post"] for r in rows if post in r["related_posts"].split()})
    for row in rows:
        if row["post"] not in ids or period and row["period"] != period:
            continue
        if via and via[1] not in row[via[0]].split():
            continue
        haystack = norm(row["subject"] + " " + row["title_original"])
        if all(norm(word) in haystack for word in terms):
            yield row


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("terms", nargs="*", help="Words in the title or English subject")
    parser.add_argument("--period", choices=("prewar", "wartime", "postwar", "mixed"))
    parser.add_argument("--page", type=int, help="Find topic leads for a page in the 2015 book")
    parser.add_argument("--related", help="Archive post number to follow in both directions")
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--forum", dest="forum_posts", help="Smolensk forum post number")
    group.add_argument("--pastvu", dest="pastvu_ids", help="PastVu record number")
    group.add_argument("--goskatalog", dest="goskatalog_ids", help="State Catalog object number")
    group.add_argument("--journal", dest="journal_posts", help="LiveJournal author/post")
    group.add_argument("--issue", help="Related GitHub issue number")
    args = parser.parse_args()
    fields = ("forum_posts", "pastvu_ids", "goskatalog_ids", "journal_posts", "issue")
    via = next(((f, getattr(args, f)) for f in fields if getattr(args, f)), None)
    if args.page is not None:
        print("Topic leads only. These articles may predate or postdate the book.")
    try:
        rows = list(lookup(args.terms, args.period, via, args.page, args.related))
    except ValueError as exc:
        parser.error(str(exc))
    for row in rows:
        print(row["post"], row["subject"])
        print(row["archive_url"])
    if not rows:
        print("No matching articles in the index.")


if __name__ == "__main__":
    main()
