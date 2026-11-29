
def inspect_page(page):

    print("\nINSPECTING WEBSITE...")

    # 1. Website title
    title = page.title()

    # 2. Headings
    headings = page.locator(
        "h1, h2, h3"
    ).all_inner_texts()

    # 3. Buttons
    buttons = page.locator(
        "button, input[type='submit'], input[type='button']"
    ).evaluate_all(
        """elements => elements.map(el => ({
            text: (el.innerText || el.value || "").trim(),
            type: el.type,
            id: el.id,
            name: el.name
        }))"""
    )

    # 4. Input fields
    inputs = page.locator("input").evaluate_all(
        """elements => elements.map(el => ({
            type: el.type,
            placeholder: el.placeholder,
            name: el.name,
            id: el.id
        }))"""
    )

    # 5. Textareas
    textareas = page.locator("textarea").evaluate_all(
        """elements => elements.map(el => ({
            placeholder: el.placeholder,
            name: el.name,
            id: el.id
        }))"""
    )

    # 6. Dropdowns
    dropdowns = page.locator("select").evaluate_all(
        """elements => elements.map(el => ({
            name: el.name,
            id: el.id,
            options: Array.from(el.options).map(o => o.text)
        }))"""
    )

    # 7. Website links
    links = page.locator("a").evaluate_all(
        """elements => elements.slice(0, 20).map(el => ({
            text: el.innerText.trim(),
            href: el.href
        }))"""
    )

    # 8. Visible page content
    page_content = page.locator("body").inner_text()[:3000]

    website_info = {
        "title": title,
        "headings": headings,
        "buttons": buttons,
        "inputs": inputs,
        "textareas": textareas,
        "dropdowns": dropdowns,
        "links": links,
        "page_content": page_content
    }

    print("\nWEBSITE INSPECTION COMPLETED!")

    return website_info
