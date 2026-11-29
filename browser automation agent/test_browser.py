
from browser import (
    start_browser,
    type_text,
    click_element,
    close_browser
)

playwright, browser, page = start_browser()

# Create a simple test webpage
page.set_content("""
<html>
    <body>
        <h2>Browser Automation Test</h2>

        <input id="name" placeholder="Enter your name">

        <button id="submit" onclick="
            document.getElementById('result').innerText =
            'Hello ' + document.getElementById('name').value;
        ">
            Submit
        </button>

        <h3 id="result"></h3>
    </body>
</html>
""")

print("Test webpage opened!")

# Automatically type text
type_text(page, "#name", "Sakshi")

# Automatically click button
click_element(page, "#submit")

# Show result
print("\nResult:", page.locator("#result").inner_text())

input("\nPress Enter to close browser...")

close_browser(playwright, browser)
