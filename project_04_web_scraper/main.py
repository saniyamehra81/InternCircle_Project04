from scraper import scrape_headlines, scrape_quotes, save_to_csv


def show_menu():
    print("\n" + "=" * 48)
    print("       WEB SCRAPER: HEADLINES & QUOTES")
    print("=" * 48)
    print("1. Scrape news headlines")
    print("2. Scrape quotes and authors")
    print("3. Scrape both")
    print("4. Exit")
    print("-" * 48)


def run_headlines():
    print("\nFetching headlines...")
    headlines = scrape_headlines()
    if headlines:
        save_to_csv(
            headlines,
            "headlines.csv",
            fieldnames=["headline", "url"],
        )
        print(f"\nSuccessfully saved {len(headlines)} headlines to headlines.csv")
    else:
        print("\nNo headlines were collected. Check your internet connection or try again.")


def run_quotes():
    print("\nFetching quotes...")
    quotes = scrape_quotes()
    if quotes:
        save_to_csv(
            quotes,
            "quotes.csv",
            fieldnames=["quote", "author", "tags"],
        )
        print(f"\nSuccessfully saved {len(quotes)} quotes to quotes.csv")
    else:
        print("\nNo quotes were collected. Check your internet connection or try again.")


def main():
    while True:
        show_menu()
        choice = input("Choose an option (1-4): ").strip()

        if choice == "1":
            run_headlines()
        elif choice == "2":
            run_quotes()
        elif choice == "3":
            run_headlines()
            run_quotes()
        elif choice == "4":
            print("\nThank you for using the Web Scraper. Goodbye!")
            break
        else:
            print("\nInvalid choice. Please enter a number from 1 to 4.")


if __name__ == "__main__":
    main()
