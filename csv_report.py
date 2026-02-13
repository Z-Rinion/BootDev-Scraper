import csv;

def write_csv_report(data: dict, filename="report.csv"):
    with open(filename, "w", newline="", encoding="utf-8") as csvfile:
        writer = csv.DictWriter(csvfile, fieldnames=["page_url", "h1", "first_paragraph", "outgoing_link_urls", "image_urls"])
        writer.writeheader()
        for page in data.values():
            writer.writerow({
                "page_url": page["url"],
                "h1": page["h1"],
                "first_paragraph": page["first_paragraph"],
                "outgoing_link_urls": ";".join(page["outgoing_links"]),
                "image_urls": ";".join(page["image_urls"]),
            })
        