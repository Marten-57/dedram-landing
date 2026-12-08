"""Generates the DeDram static pages (shared head/header/footer). Output: dedram-landing/site/."""
import json, pathlib
OUT = pathlib.Path(__file__).resolve().parent.parent / "site"
BASE = "https://www.dedram.com"

def head(title, desc, path, extra=""):
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{BASE}{path}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{BASE}{path}">
<meta property="og:type" content="website">
<!-- Google tag (gtag.js) -->
<script async src="https://www.googletagmanager.com/gtag/js?id=G-X824GP9F68"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){{dataLayer.push(arguments);}}
  gtag('js', new Date());
  gtag('config', 'G-X824GP9F68');
  function trackEvent(name, label){{
    if (typeof gtag === 'function') {{ gtag('event', name, {{event_label: label}}); }}
  }}
</script>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Newsreader:ital,opsz,wght@0,6..72,400;0,6..72,500;0,6..72,600;1,6..72,600;1,6..72,700&family=IBM+Plex+Sans:wght@400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/style.css">
{extra}</head>
<body>

<header>
  <div class="wrap">
    <div class="logo"><a href="/">De<span class="logo-accent">Dram</span></a></div>
    <nav class="nav">
      <a class="link" href="/#what-we-buy">What we buy</a>
      <a class="link" href="/trustees.html">For trustees</a>
      <a class="link" href="/guides.html">Guides</a>
      <a class="link" href="/sell-receivables.html">Get an offer</a>
      <a class="nav-cta" href="/#contact" onclick="trackEvent('cta_click','header')">Contact</a>
    </nav>
  </div>
</header>
'''

CONTACT = '''
<section id="contact">
  <div class="wrap">
    <div>
      <h2 style="font-size:30px;">{h}</h2>
      <p class="contact-note">{p}</p>
      <div class="contact-methods">
        <div class="contact-method">
          <span class="contact-method-label">Email</span>
          <a class="contact-email" href="mailto:info@dedram.com" onclick="trackEvent('email_click','{tag}')">info@dedram.com</a>
        </div>
        <div class="contact-method">
          <span class="contact-method-label">Phone</span>
          <a class="contact-email" href="tel:+17753477540" onclick="trackEvent('phone_click','{tag}')">+1 (775) 347-7540</a>
        </div>
      </div>
      <p class="cta-reassurance">{r}</p>
    </div>
  </div>
</section>
'''

FOOT = '''
<footer>
  <div class="wrap">
    <span>DeDram LLC · 539 W Commerce St, Dallas, TX 75208 · +1 (775) 347-7540</span>
    <span><a href="/guides.html">Guides</a> · <a href="/sell-receivables.html">Get an offer</a> · <a href="/trustees.html">For trustees</a> · &copy; 2026 DeDram LLC</span>
  </div>
</footer>

</body>
</html>
'''

def faq_schema(items):
    return '<script type="application/ld+json">' + json.dumps({
        "@context": "https://schema.org", "@type": "FAQPage",
        "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in items]
    }) + '</script>\n'

def faq_html(items):
    return "\n".join(f'''      <details class="faq-item">
        <summary>{q}</summary>
        <p>{a}</p>
      </details>''' for q, a in items)

ORG = '<script type="application/ld+json">' + json.dumps({
    "@context": "https://schema.org", "@type": "Organization", "name": "DeDram", "url": BASE,
    "email": "info@dedram.com", "telephone": "+1-775-347-7540",
    "description": "DeDram buys commercial receivables and claims from U.S. businesses and bankruptcy estates."}) + '</script>\n'

# ------------------------------------------------------------------ home
HOME_FAQ = [
    ("Will my customer be contacted?", "Not during the review or offer process. If you accept and the receivable is purchased, established third-party recovery professionals take over the follow-up from there — not before."),
    ("How do you determine the purchase price?", "Each receivable or claim is reviewed individually — the debtor, the age, the documentation, and the likelihood of recovery. There's no fixed formula or blanket discount rate."),
    ("What information do I need to provide?", "To start, a high-level description is enough: approximate balance, age, debtor type, and collection history. An A/R aging report speeds things up but isn't required. Detailed documents are only requested if there's a potential fit, with confidentiality protections established first."),
    ("Do you buy invoices that have already been written off?", "Yes. Many of the receivables we look at have been written off or reserved against. A write-off is an accounting entry; the customer still owes the money, and selling the account turns it into cash."),
    ("Do you buy claims against a customer that filed for bankruptcy?", "Yes. If your customer is in Chapter 11, your unpaid invoices are a claim in that case, and we can make an offer for the claim."),
    ("Do you work with bankruptcy trustees?", "Yes. We buy remaining receivables, remnant assets, tax refunds, judgments and other claims from Chapter 7 and Chapter 11 estates, as-is, in a form ready for court approval. See the page for trustees."),
    ("What happens after I accept an offer?", "We finalize a short purchase agreement. Once it is signed, the receivable or claim is assigned to DeDram and the agreed price is paid according to its terms."),
    ("What if I reject the offer?", "Nothing further happens. There's no cost or obligation at any stage before you accept."),
]

home = head("DeDram — Cash for business receivables and claims",
            "DeDram buys overdue and written-off B2B invoices from U.S. businesses, and remaining receivables, remnant assets and claims from bankruptcy estates.",
            "/", ORG + faq_schema(HOME_FAQ)) + f'''
<section class="hero" style="border-top:none;">
  <div class="wrap">
    <div>
      <h1>Turn overdue receivables and claims into cash.</h1>
      <p class="sub">DeDram buys commercial receivables and claims that are hard to collect — from U.S. businesses carrying overdue or written-off invoices, and from bankruptcy estates closing out what is left.</p>
      <div class="hero-actions">
        <a class="btn-primary" href="/sell-receivables.html" onclick="trackEvent('cta_click','hero')">Get an offer</a>
        <a class="btn-secondary" href="#what-we-buy">What we buy</a>
      </div>
      <p class="cta-reassurance">No invoice or customer information required to start. No cost or obligation.</p>
    </div>
    <div>
      <div class="invoice-mock">
        <div class="row headline-row">
          <span class="label">Invoice issued</span>
          <span class="value">Day 0</span>
        </div>
        <div class="row">
          <span class="label">Payment due</span>
          <span class="value">Net 30</span>
        </div>
        <div class="row">
          <span class="label">Still outstanding</span>
          <span class="value">90+ days or written off</span>
        </div>
        <div class="offer">
          <span class="label">Sell to DeDram</span>
          <span class="value">Funds sent after acceptance</span>
        </div>
      </div>
      <p class="mock-caption">Illustrative timeline. Whether a receivable is a fit, and at what price, depends on the specific account and debtor.</p>
    </div>
  </div>
</section>

<section>
  <div class="wrap">
    <div class="section-head">
      <div class="kicker">Who we work with</div>
      <h2>Two kinds of sellers, one simple process.</h2>
    </div>
    <div class="lines">
      <div class="line-card">
        <h3>Operating businesses</h3>
        <p>For U.S. companies with commercial invoices their customers haven't paid — distributors, manufacturers, contractors, IT and business service firms, logistics companies and others.</p>
        <ul>
          <li>Overdue and written-off B2B invoices</li>
          <li>Customer still operating, or in bankruptcy</li>
          <li>Single accounts or small portfolios</li>
          <li>Indication within 3 business days</li>
        </ul>
        <a class="btn-secondary" href="/sell-receivables.html">How to get an offer</a>
      </div>
      <div class="line-card">
        <h3>Bankruptcy estates</h3>
        <p>For Chapter 7 trustees, Chapter 11 debtors, liquidating trustees and plan administrators with assets that are slow or costly to collect.</p>
        <ul>
          <li>Remaining receivables and remnant assets</li>
          <li>Tax refunds and credits, judgments, notes</li>
          <li>As-is, cash at closing</li>
          <li>Documents ready for court approval</li>
        </ul>
        <a class="btn-secondary" href="/trustees.html">For trustees</a>
      </div>
    </div>
  </div>
</section>

<section id="what-we-buy">
  <div class="wrap">
    <div class="section-head">
      <div class="kicker">What we buy</div>
      <h2>Commercial receivables and claims.</h2>
      <p>We review each one individually. Small balances are welcome.</p>
    </div>
    <div class="buy-grid">
      <div class="buy-item"><div class="num">1</div><h3>Unpaid and written-off business invoices</h3><p>B2B receivables 30 days to several years past due, including accounts already written off.</p></div>
      <div class="buy-item"><div class="num">2</div><h3>Bankruptcy receivables and remnant assets</h3><p>What an estate has left to collect, and the leftovers before a case closes.</p></div>
      <div class="buy-item"><div class="num">3</div><h3>Tax refund claims</h3><p>Pending tax refunds and credits owed to a business.</p></div>
      <div class="buy-item"><div class="num">4</div><h3>Court judgments and notes</h3><p>Commercial money judgments and promissory notes, collected or not.</p></div>
      <div class="buy-item"><div class="num">5</div><h3>Bankruptcy trade claims</h3><p>Unpaid invoices owed by a customer in Chapter 11, bought as a claim in the case.</p></div>
    </div>
  </div>
</section>

<section>
  <div class="wrap">
    <div class="section-head">
      <div class="kicker">Guides</div>
      <h2>Unpaid invoices: your options.</h2>
      <p>Short, practical answers for businesses whose customers haven't paid. <a href="/guides.html">All guides</a></p>
    </div>
    <div class="value-list">
      <div class="value-row"><h3><a href="/guides/write-off-or-sell-bad-debt.html">Write off bad debt, or sell it?</a></h3><p>Year-end options for invoices you no longer expect to collect.</p></div>
      <div class="value-row"><h3><a href="/guides/customer-filed-bankruptcy-unpaid-invoices.html">Your customer filed for bankruptcy</a></h3><p>What happens to your unpaid invoices, and how to sell the claim.</p></div>
      <div class="value-row"><h3><a href="/guides/how-long-business-debt-collectible.html">How long a business debt stays collectible</a></h3><p>Statute of limitations for unpaid invoices, with state examples.</p></div>
    </div>
  </div>
</section>

<section>
  <div class="wrap">
    <div class="section-head">
      <div class="kicker">Why DeDram</div>
      <h2>A straightforward process.</h2>
    </div>
    <div class="value-list">
      <div class="value-row">
        <h3>Individually assessed</h3>
        <p>We look at the debtor, age, documentation, collection history and other circumstances before discussing terms. There is no automatic approval or standard purchase price.</p>
      </div>
      <div class="value-row">
        <h3>Confidential from the start</h3>
        <p>You do not need to provide customer names, invoices or contracts to begin. We discuss the receivables at a high level first and request details only if there is a potential fit.</p>
      </div>
      <div class="value-row">
        <h3>Professional recovery</h3>
        <p>After a purchase, collection is handled by established third-party commercial collection professionals.</p>
      </div>
      <div class="value-row">
        <h3>No obligation</h3>
        <p>There is no cost to discuss your receivables or receive an assessment. If the terms do not work for you, you can simply decline.</p>
      </div>
    </div>
  </div>
</section>

<section id="how-it-works">
  <div class="wrap">
    <div class="section-head">
      <div class="kicker">How it works</div>
      <h2>From a first conversation to a completed purchase.</h2>
    </div>
    <div class="steps-list">
      <div class="step-row"><div class="step-num">1</div><div class="step-body"><h3>Tell us what you have</h3><p>Approximate balance, age, type of debtor and collection history — or simply send an A/R aging report.</p></div></div>
      <div class="step-row"><div class="step-num">2</div><div class="step-body"><h3>We review it</h3><p>We let you know whether there is a potential fit and, where possible, give an indicative price.</p></div></div>
      <div class="step-row"><div class="step-num">3</div><div class="step-body"><h3>Details under confidentiality</h3><p>If appropriate, confidentiality protections are put in place before we review account details and documents.</p></div></div>
      <div class="step-row"><div class="step-num">4</div><div class="step-body"><h3>Terms</h3><p>We confirm the price and the purchase terms in a short agreement.</p></div></div>
      <div class="step-row"><div class="step-num">5</div><div class="step-body"><h3>Purchase completed</h3><p>The receivable or claim is assigned to DeDram and the agreed price is paid.</p></div></div>
    </div>
  </div>
</section>

<section>
  <div class="wrap">
    <div class="section-head">
      <div class="kicker">Why sell instead of wait</div>
      <h2>Waiting has a cost too. It's just not on your invoice.</h2>
    </div>
    <div class="value-list">
      <div class="value-row"><h3>Time and attention back</h3><p>Stop spending staff hours on accounts that aren't your core business and have already taken too much of them.</p></div>
      <div class="value-row"><h3>Certainty</h3><p>A fixed amount now replaces an uncertain amount later. You know exactly what you're getting, and when.</p></div>
      <div class="value-row"><h3>Cash for written-off accounts</h3><p>An account carried at zero on your books can still bring in cash.</p></div>
      <div class="value-row"><h3>No obligation to sell</h3><p>The assessment and offer are free. If the number doesn't work for you, walk away — nothing owed.</p></div>
    </div>
  </div>
</section>

<section>
  <div class="wrap">
    <div class="section-head">
      <div class="kicker">FAQ</div>
      <h2>Questions worth answering before you reach out.</h2>
    </div>
    <div class="faq-list">
{faq_html(HOME_FAQ)}
    </div>
  </div>
</section>
''' + CONTACT.format(h="Discuss your receivables or claims", tag="contact_section",
    p="Tell us what you have. We'll review it and let you know if we're interested in taking it further — no cost or obligation.",
    r="No documents required to start · Confidential · No cost · No obligation") + FOOT

# ------------------------------------------------------------------ trustees
TR_FAQ = [
    ("What do you buy from estates?", "Remaining accounts receivable, remnant assets (everything left at closing, known or unknown), tax refunds and credits, judgments, notes, and other claims — including small and hard-to-collect ones."),
    ("Do you buy small amounts?", "Yes. Small balances that are not worth the estate's time or cost to collect are often the best fit."),
    ("How is the sale documented?", "A short as-is, where-is purchase agreement without warranties beyond the trustee's authority to sell, structured for approval under section 363. We are happy to work with your motion and notice."),
    ("Can you take the estate's lists and records?", "Yes. An aging report or a list of open accounts with balances is enough for an initial price; we ask for supporting records only for the accounts that matter."),
    ("How fast can you price an asset?", "An indicative price is usually possible within a few business days of receiving the list or the description of the asset."),
]
trustees = head("For bankruptcy trustees — DeDram buys remaining receivables and remnant assets",
                "DeDram buys remaining receivables, remnant assets, tax refunds, judgments and other claims from Chapter 7 and Chapter 11 estates — as-is, for cash, ready for court approval.",
                "/trustees.html", faq_schema(TR_FAQ)) + f'''
<section class="page-head">
  <div class="wrap">
    <div class="kicker">For trustees and estate fiduciaries</div>
    <h1>We buy what the estate has left to collect.</h1>
    <p class="sub">For Chapter 7 trustees, Chapter 11 debtors, liquidating trustees and plan administrators. Remaining receivables, remnant assets and claims — bought as-is, for cash, with documents ready for court approval.</p>
    <div class="hero-actions"><a class="btn-primary" href="#contact" onclick="trackEvent('cta_click','trustees_hero')">Describe the asset</a></div>
  </div>
</section>

<section>
  <div class="wrap">
    <div class="section-head"><div class="kicker">What we buy from estates</div><h2>Small, slow or uncertain assets are a fit.</h2></div>
    <div class="buy-grid">
      <div class="buy-item"><div class="num">1</div><h3>Remaining accounts receivable</h3><p>Open customer accounts the estate has not collected, at any age.</p></div>
      <div class="buy-item"><div class="num">2</div><h3>Remnant assets</h3><p>All remaining assets at closing, known and unknown, as one package.</p></div>
      <div class="buy-item"><div class="num">3</div><h3>Tax refunds and credits</h3><p>Pending refunds and credits whose payment timing is uncertain.</p></div>
      <div class="buy-item"><div class="num">4</div><h3>Judgments and notes</h3><p>Money judgments, promissory notes and settlement payments due to the estate.</p></div>
      <div class="buy-item"><div class="num">5</div><h3>Other claims</h3><p>Claims against third parties and allowed claims in other bankruptcy cases.</p></div>
    </div>
  </div>
</section>

<section>
  <div class="wrap">
    <div class="section-head"><div class="kicker">How it works</div><h2>Simple for the estate.</h2></div>
    <div class="value-list">
      <div class="value-row"><h3>Fast pricing</h3><p>Send an aging report, a list of open accounts, or a short description. We reply with an indicative price, usually within a few business days.</p></div>
      <div class="value-row"><h3>As-is, cash at closing</h3><p>No warranties on collectability. The purchase price is paid in full at closing; the estate keeps no collection work.</p></div>
      <div class="value-row"><h3>Ready for court approval</h3><p>A short purchase agreement structured for a sale under section 363, with or without overbid procedures, as you prefer.</p></div>
      <div class="value-row"><h3>Helps close the case</h3><p>Turning the last small assets into cash lets the final report go out sooner.</p></div>
    </div>
  </div>
</section>

<section>
  <div class="wrap">
    <div class="section-head"><div class="kicker">FAQ</div><h2>Questions from trustees.</h2></div>
    <div class="faq-list">
{faq_html(TR_FAQ)}
    </div>
  </div>
</section>
''' + CONTACT.format(h="Describe the asset", tag="trustees_contact",
    p="Send the case name and number and a short description or list of what the estate wants to sell. We will reply with a first view and the next steps.",
    r="Any size · As-is · Cash at closing · Ready for court approval") + FOOT

# ------------------------------------------------------------------ sell receivables / A/R aging
SR_FAQ = [
    ("Do I have to send customer names?", "No. You can remove names or replace them with numbers. We need the balance, the age and the type of customer to give a first view; names come later, under a confidentiality agreement, and only if there is a fit."),
    ("Which invoices are a fit?", "U.S. business-to-business invoices where goods or services were delivered, from 30 days past due to several years old, including invoices already written off. Customers can be operating or in bankruptcy."),
    ("Is there a minimum size?", "No. Single invoices of a few hundred dollars can be a fit."),
    ("What does an offer look like?", "A cash price for each account or for the group of accounts, paid when the purchase agreement is signed and the accounts are assigned to DeDram."),
]
sell = head("Sell unpaid or written-off invoices — send your A/R aging report | DeDram",
            "Send your accounts receivable aging report (QuickBooks, Xero or any system) and get an indication for overdue and written-off B2B invoices within 3 business days.",
            "/sell-receivables.html", faq_schema(SR_FAQ)) + f'''
<section class="page-head">
  <div class="wrap">
    <div class="kicker">Get an offer</div>
    <h1>Send your A/R aging report. Get an indication within 3 business days.</h1>
    <p class="sub">The fastest way to find out what your overdue and written-off invoices are worth. Customer names are optional.</p>
    <div class="hero-actions"><a class="btn-primary" href="mailto:info@dedram.com?subject=A%2FR%20aging%20report%20for%20review" onclick="trackEvent('email_click','sell_hero')">Email your report</a></div>
  </div>
</section>

<section>
  <div class="wrap">
    <div class="prose">
      <h2>1. Export the report</h2>
      <p>Most accounting systems produce it in a minute. Excel, CSV or PDF all work.</p>
      <ul>
        <li><b>QuickBooks Online:</b> Reports → search "A/R Aging Detail" → Export → Excel.</li>
        <li><b>QuickBooks Desktop:</b> Reports → Customers &amp; Receivables → A/R Aging Detail → Excel.</li>
        <li><b>Xero:</b> Accounting → Reports → Aged Receivables Detail → Export.</li>
        <li><b>Other systems:</b> any list with customer (or a number), invoice date, due date and open balance.</li>
      </ul>
      <p>Written-off invoices often no longer appear in the aging report. A simple list of them with dates and amounts is enough.</p>
      <h2>2. Send it to us</h2>
      <p>Email it to <a href="mailto:info@dedram.com?subject=A%2FR%20aging%20report%20for%20review">info@dedram.com</a>. If you prefer, replace customer names with numbers and add one line per customer on what happened (disputed, slow, stopped answering, closed, in bankruptcy).</p>
      <h2>3. Receive an indication</h2>
      <p>Within 3 business days we tell you which accounts we could buy and an indicative price. If you want to go ahead, we sign a confidentiality agreement, review the documents for those accounts and confirm the offer.</p>
      <div class="callout"><p>No cost, no obligation. Your customers are not contacted unless you sell the account to us.</p></div>
    </div>
  </div>
</section>

<section>
  <div class="wrap">
    <div class="section-head"><div class="kicker">FAQ</div><h2>Before you send it.</h2></div>
    <div class="faq-list">
{faq_html(SR_FAQ)}
    </div>
  </div>
</section>
''' + CONTACT.format(h="Prefer to talk first?", tag="sell_contact",
    p="Describe the accounts in a few lines — total balance, age, type of customers — and we will tell you whether they are a fit.",
    r="Customer names optional · Confidential · No cost · No obligation") + FOOT

for name, html in [("index.html", home), ("trustees.html", trustees), ("sell-receivables.html", sell)]:
    (OUT / name).write_text(html)

exec((pathlib.Path(__file__).resolve().parent / "guides.py").read_text())
pages = ["/", "/trustees.html", "/sell-receivables.html", "/guides.html"] + [f"/guides/{g['slug']}.html" for g in GUIDES]
(OUT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
    "".join(f"  <url><loc>{BASE}{p}</loc></url>\n" for p in pages) + "</urlset>\n")
(OUT / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {BASE}/sitemap.xml\n")
print("built", [p.name for p in OUT.iterdir()])
