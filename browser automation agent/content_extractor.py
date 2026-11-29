
def extract_main_content(page):

    print("\nExtracting clean article content...")

    # Remove unnecessary website elements
    unwanted_selectors = [
        "header",
        "footer",
        "nav",
        "aside",
        "form",
        "button",
        "script",
        "style",
        "iframe",
        ".advertisement",
        ".ads",
        ".social-share",
        ".related-articles",
        ".comments",
        ".newsletter",
        ".cookie-banner"
    ]

    for selector in unwanted_selectors:

        try:
            page.locator(selector).evaluate_all(
                "(elements) => elements.forEach(el => el.remove())"
            )
        except Exception:
            pass

    # Look for the main article
    selectors = [
        "article",
        "main article",
        '[itemprop="articleBody"]',
        '[role="main"]',
        "main",
        ".article-content",
        ".post-content",
        ".entry-content"
    ]

    for selector in selectors:

        try:

            element = page.locator(selector).first

            if element.count() > 0:

                content = element.inner_text(timeout=5000).strip()

                if len(content) > 300:

                    print("\nClean article content extracted!")

                    return content[:12000]

        except Exception:
            continue

    print("\nNo clear article section found.")

    return ""
