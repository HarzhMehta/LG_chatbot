import asyncio
import os
import re
from playwright.async_api import async_playwright

# Constants
TARGET_URL = "https://lg-wiki-coral.vercel.app/docs/dynamic#65f807b5582647a9ff9d"
SIDEBAR_FILE = os.path.join(os.path.dirname(__file__), "LG Wiki", "sidebar.txt")
OUTPUT_DIR = os.path.join(os.path.dirname(__file__), "LG_Wiki_Docs")

def sanitize_filename(title):
    """Creates a safe filename from a title."""
    name = re.sub(r'[^\w\s-]', '', title).strip()
    name = re.sub(r'[-\s]+', '_', name)
    return f"{name}.md"

async def scrape_single_page():
    if not os.path.exists(OUTPUT_DIR):
        os.makedirs(OUTPUT_DIR)
        print(f"Created output directory: {OUTPUT_DIR}")

    async with async_playwright() as p:
        print("Launching browser...")
        browser = await p.chromium.launch(headless=True)
        context = await browser.new_context(viewport={"width": 1280, "height": 4000})
        page = await context.new_page()

        print(f"Navigating to {TARGET_URL}...")
        await page.goto(TARGET_URL, wait_until="domcontentloaded", timeout=90000)
        
        print("Waiting 20 seconds for full documentation to render...")
        await asyncio.sleep(20)
        
        # Scroll to ensure all lazy-loaded content is visible
        print("Scrolling to bottom...")
        await page.evaluate("window.scrollTo(0, document.body.scrollHeight)")
        await asyncio.sleep(3)
        
        # Extract all sections with their content
        print("Extracting all documentation sections...")
        sections = await page.evaluate("""() => {
            const result = [];
            
            // Find all h2 headers (main topic headers)
            const headers = document.querySelectorAll('h2, h3');
            
            headers.forEach((header, idx) => {
                const title = header.innerText.trim();
                if (!title) return;
                
                // Get all content until next header of same or higher level
                let content = [];
                let currentNode = header.nextElementSibling;
                
                while (currentNode) {
                    const tagName = currentNode.tagName.toLowerCase();
                    
                    // Stop if we hit another header of same or higher level
                    if ((header.tagName === 'H2' && (tagName === 'h1' || tagName === 'h2')) ||
                        (header.tagName === 'H3' && (tagName === 'h1' || tagName === 'h2' || tagName === 'h3'))) {
                        break;
                    }
                    
                    // Extract text content
                    const text = currentNode.innerText || currentNode.textContent || '';
                    if (text.trim()) {
                        content.push(text.trim());
                    }
                    
                    currentNode = currentNode.nextElementSibling;
                }
                
                if (content.length > 0) {
                    result.push({
                        title: title,
                        content: content.join('\\n\\n'),
                        level: header.tagName
                    });
                }
            });
            
            return result;
        }""")
        
        print(f"Found {len(sections)} documentation sections")
        
        # Save each section as a separate file
        for i, section in enumerate(sections):
            title = section['title']
            content = section['content']
            
            # Skip very short sections (likely navigation or headers)
            if len(content) < 50:
                continue
            
            filename = sanitize_filename(title)
            filepath = os.path.join(OUTPUT_DIR, filename)
            
            # Build markdown content
            markdown = f"# {title}\n\n"
            markdown += f"Source: {TARGET_URL}\n\n"
            markdown += f"---\n\n"
            markdown += content
            
            with open(filepath, "w", encoding="utf-8") as f:
                f.write(markdown)
            
            print(f"  [{i+1}/{len(sections)}] Saved: {filename} ({len(content)} chars)")
        
        # Also save full page text for reference
        full_text = await page.evaluate("() => document.body.innerText")
        full_path = os.path.join(OUTPUT_DIR, "_FULL_PAGE_TEXT.txt")
        with open(full_path, "w", encoding="utf-8") as f:
            f.write(full_text)
        print(f"\nSaved full page text to: _FULL_PAGE_TEXT.txt ({len(full_text)} chars)")
        
        await browser.close()
        print(f"\n✓ Scraping completed. Files saved to: {OUTPUT_DIR}")

if __name__ == "__main__":
    asyncio.run(scrape_single_page())
