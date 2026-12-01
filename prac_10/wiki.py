"""Look up Wikipedia pages until the user enters a blank line."""

import wikipedia
from wikipedia.exceptions import DisambiguationError, PageError


def main():
    """Read queries and display a page or a helpful message."""
    query = input("Enter page title: ").strip()
    while query:
        try:
            page = find_page(query)
            print(page.title)
            print(page.summary)
            print(page.url)
        except DisambiguationError as error:
            print("We need a more specific title. Try one of the following, or a new search:")
            print(error.options)
        except PageError as error:
            print(error)

        print()
        query = input("Enter page title: ").strip()

    print("Thank you.")


def find_page(query):
    """Look up an exact title first, then try a keyword search."""
    try:
        return wikipedia.page(query, auto_suggest=False)
    except PageError:
        titles = wikipedia.search(query, results=1)
        if not titles:
            raise
        return wikipedia.page(titles[0], auto_suggest=False)


if __name__ == "__main__":
    main()