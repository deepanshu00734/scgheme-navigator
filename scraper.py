import asyncio
import json
from playwright.async_api import async_playwright

async def scrape_all():
    all_schemes = []
    
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=False)
        page = await browser.new_page()
        
        await page.goto("https://myscheme.gov.in/search")
        await page.wait_for_timeout(5000)
        print("Website khul gayi! Scraping shuru...")
        
        current_page = 1
        max_pages = 50
        
        while current_page <= max_pages:
            print(f"Page {current_page}...", end=" ", flush=True)
            
            await page.wait_for_timeout(2000)
            
            # Cards scrape karo
            cards = await page.evaluate('''() => {
                const cards = document.querySelectorAll("a[href*='/schemes/']")
                const data = []
                cards.forEach(card => {
                    const href = card.href || ""
                    if(!href.includes("/schemes/")) return
                    const lines = (card.innerText || "").split("\\n").filter(l => l.trim())
                    if(lines.length > 0) {
                        data.push({
                            title: lines[0].trim(),
                            ministry: lines[1] ? lines[1].trim() : "",
                            description: lines[2] ? lines[2].trim() : "",
                            tags: lines.slice(3).join(", "),
                            url: href
                        })
                    }
                })
                return data
            }''')
            
            print(f"{len(cards)} schemes", flush=True)
            all_schemes.extend(cards)
            
            # Har 5 pages pe save karo
            if current_page % 5 == 0:
                print(f"  >>> Total so far: {len(all_schemes)} schemes saved!")
                with open("scraped_raw.json", "w", encoding="utf-8") as f:
                    json.dump(all_schemes, f, ensure_ascii=False, indent=2)
            
            # Next button click karo — > arrow
            try:
                # Scroll to pagination
                await page.evaluate("window.scrollTo(0, document.body.scrollHeight)")
                await page.wait_for_timeout(500)
                
                next_clicked = await page.evaluate(f'''() => {{
                    // SVG arrow button dhundo — > wala
                    const allBtns = document.querySelectorAll("button, a, li, span")
                    
                    for(const btn of allBtns) {{
                        const text = btn.innerText?.trim()
                        const ariaLabel = btn.getAttribute("aria-label") || ""
                        
                        // Next page number dhundo
                        if(text === "{current_page + 1}" && btn.tagName !== "SPAN") {{
                            btn.click()
                            return "page_clicked_" + text
                        }}
                    }}
                    
                    // > arrow dhundo
                    const svgBtns = document.querySelectorAll("button")
                    for(const btn of svgBtns) {{
                        if(btn.querySelector("svg") || btn.innerHTML.includes("chevron") || 
                           btn.innerHTML.includes("next") || btn.innerHTML.includes("arrow")) {{
                            const rect = btn.getBoundingClientRect()
                            if(rect.right > window.innerWidth * 0.7) {{
                                btn.click()
                                return "svg_next_clicked"
                            }}
                        }}
                    }}
                    
                    return "not_found"
                }}''')
                
                if "not_found" in next_clicked:
                    # Last resort — page number directly click
                    next_num = current_page + 1
                    try:
                        await page.get_by_text(str(next_num), exact=True).first.click()
                        print(f"  Page {next_num} clicked via text!")
                    except:
                        print(f"\nPage navigation failed at page {current_page}")
                        break
                else:
                    print(f"  Nav: {next_clicked}")
                
                current_page += 1
                await page.wait_for_timeout(2500)
                
            except Exception as e:
                print(f"\nError: {e}")
                break
        
        await browser.close()
    
    # Final save
    print(f"\n=== SCRAPING COMPLETE ===")
    print(f"Total schemes: {len(all_schemes)}")
    
    with open("scraped_raw.json", "w", encoding="utf-8") as f:
        json.dump(all_schemes, f, ensure_ascii=False, indent=2)
    
    # Duplicates hatao aur format karo
    seen = set()
    schemes = []
    
    for s in all_schemes:
        title = s.get('title', '').strip()
        if not title or title in seen or len(title) < 5:
            continue
        seen.add(title)
        
        # Category detect karo tags se
        tags = s.get('tags', '').lower()
        desc = s.get('description', '').lower()
        ministry = s.get('ministry', '').lower()
        
        category = "General"
        if any(w in tags+desc+ministry for w in ['farmer', 'agriculture', 'kisan', 'crop', 'rural']):
            category = "Agriculture"
        elif any(w in tags+desc+ministry for w in ['student', 'scholarship', 'education', 'school', 'college']):
            category = "Education"
        elif any(w in tags+desc+ministry for w in ['health', 'medical', 'hospital', 'disease', 'wellness']):
            category = "Health"
        elif any(w in tags+desc+ministry for w in ['housing', 'house', 'home', 'shelter', 'awas']):
            category = "Housing"
        elif any(w in tags+desc+ministry for w in ['women', 'girl', 'mahila', 'widow', 'mother']):
            category = "Women"
        elif any(w in tags+desc+ministry for w in ['business', 'loan', 'entrepreneur', 'employment', 'skill', 'job']):
            category = "Business"
        
        scheme = {
            "id": title.lower().replace(" ", "-").replace("/", "-")[:60],
            "name": title,
            "ministry": s.get('ministry', 'Government of India'),
            "category": category,
            "state": "all",
            "eligibility": {
                "occupation": ["any"],
                "min_age": 0,
                "max_age": 100,
                "income_max": None,
                "category": ["general", "sc", "st", "obc"]
            },
            "benefits": s.get('description', 'Visit website for scheme details'),
            "documents": ["Aadhaar card", "Bank account"],
            "apply_url": s.get('url', 'https://myscheme.gov.in'),
            "searchable_text": f"{title} {s.get('ministry', '')} {s.get('description', '')} {s.get('tags', '')} India government scheme"
        }
        schemes.append(scheme)
    
    with open("raw_schemes.json", "w", encoding="utf-8") as f:
        json.dump(schemes, f, ensure_ascii=False, indent=2)
    
    print(f"raw_schemes.json: {len(schemes)} unique schemes!")
    
    # Category breakdown
    from collections import Counter
    cats = Counter(s['category'] for s in schemes)
    print("\nCategory breakdown:")
    for cat, count in cats.most_common():
        print(f"  {cat}: {count}")
    
    print("\nAb build_index.py chalao!")

asyncio.run(scrape_all())
