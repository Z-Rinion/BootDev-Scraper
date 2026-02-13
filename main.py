import sys
import asyncio
from crawl import crawl_site_async
from csv_report import write_csv_report


async def main():
    args = sys.argv
    if len(args) < 2:
        print("Not enough arguments: usage python main.py <base_url> <max_concurrency> <max_pages>")
        sys.exit(1)
    if len(args) > 4:
        print("Too many arguments provided: usage python main.py <base_url> <max_concurrency> <max_pages>")
        sys.exit(1)

    base_url = args[1]
    max_concurrency = int(args[2]) if len(args) > 2 else 10
    max_pages = int(args[3]) if len(args) > 3 else 100

    print(f"Starting async crawl of: {base_url}")

    page_data = await crawl_site_async(base_url, max_concurrency, max_pages)

    write_csv_report(page_data)

    sys.exit(0)


if __name__ == "__main__":
    asyncio.run(main())
