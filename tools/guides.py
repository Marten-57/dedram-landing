# Guide pages (SEO). Executed inside build.py, so head(), FOOT, faq_schema(), faq_html(), OUT, BASE exist.
import json as _json

CTA = '''
<div class="callout"><p><b>Have invoices like these?</b> Send your A/R aging report or a short list of the accounts and get an
indication within 3 business days. Customer names are optional. <a href="/sell-receivables.html">How to get an offer</a>.</p></div>'''

GUIDES = [
dict(slug="write-off-or-sell-bad-debt",
     title="Write off or sell bad debt at year-end? | DeDram",
     h1="Year-end: write off bad debt, or sell it?",
     desc="Before you write off unpaid business invoices at year-end, compare the options: keep collecting, write off, use an agency, or sell the accounts for cash.",
     sub="Many businesses clean up their receivables in December. Writing an invoice off is an accounting step; it does not make the debt go away, and it is not the only option.",
     body='''
<h2>What a write-off does and doesn't do</h2>
<p>A write-off removes an invoice from your receivables so your books reflect what you realistically expect to collect. For tax purposes, a business that already reported the invoice as income can usually deduct a business bad debt in the year it becomes worthless (ask your accountant how this applies to you). But the customer still owes the money: the claim stays alive until it is paid, settled, sold, or barred by the statute of limitations.</p>
<h2>Your four options</h2>
<ol>
<li><b>Keep collecting yourself.</b> Cheapest if the customer is still responsive. Costly in staff time once they stop answering.</li>
<li><b>Write off and stop.</b> Clean books, no cash. The claim slowly loses value as it ages.</li>
<li><b>Place it with a collection agency.</b> No upfront cost, but agencies typically keep a large share of what they recover (often 25–50% for older commercial accounts), and you wait months without knowing the outcome.</li>
<li><b>Sell the accounts.</b> A fixed price now, the account leaves your books, and the buyer carries the cost and the risk of collecting. You get less than face value, but you get it with certainty.</li>
</ol>
<h2>When selling makes sense</h2>
<ul>
<li>The invoices are more than 90 days past due and your own follow-up has stalled.</li>
<li>The customer is still operating, or is in bankruptcy, so there is something to recover from.</li>
<li>You would rather have cash and closure this year than an open question next year.</li>
<li>The amounts are too small to justify lawyers, but too large to simply forget.</li>
</ul>
<h2>What a buyer needs to price them</h2>
<p>The balance, invoice and due dates, the type of customer, and what has happened so far (disputed, slow, stopped answering, closed, in bankruptcy). An A/R aging report covers most of it. Invoices you have already written off can be sent as a simple list.</p>''' + CTA,
     faq=[("Can I sell an invoice I already wrote off?", "Yes. A write-off is an accounting entry; the customer still owes the money and the claim can be sold. If you later receive cash for it, your accountant will treat it as a recovery."),
          ("Is it better to write off or sell?", "Writing off gives clean books but no cash. Selling gives clean books and some cash now. If the account still has a realistic chance of being collected by someone, selling usually beats writing off alone.")]),

dict(slug="sell-unpaid-invoices",
     title="Can you sell an overdue or written-off invoice? (Not factoring) | DeDram",
     h1="Can you sell an invoice your customer won't pay?",
     desc="Yes. Invoices months past due or already written off can be sold for cash, without recourse. How it works, what buyers look at, and how it differs from factoring and collection agencies.",
     sub="Yes. Unpaid business-to-business invoices are assets that can be sold, even when they are months or years past due.",
     body='''
<h2>How selling an unpaid invoice works</h2>
<p>You assign your right to collect the invoice to a buyer in exchange for a price paid now. After the sale, the buyer owns the claim and handles collection; you are no longer involved. The paperwork is short: a purchase agreement and an assignment of the account, plus copies of the invoice and supporting documents.</p>
<h2>Selling is not factoring</h2>
<p>Factoring companies buy <i>current</i> invoices from customers who are expected to pay, usually at 80–95% of face value, often with recourse back to you if the customer doesn't pay. Buyers of overdue receivables buy invoices that are already late, without recourse, at a lower price that reflects the risk.</p>
<h2>Selling is not a collection agency</h2>
<p>An agency collects on your behalf and keeps a percentage of what it recovers. You keep the risk and wait for the result. When you sell, the price is fixed and paid upfront, whatever happens next.</p>
<h2>What determines the price</h2>
<ul>
<li><b>The customer:</b> still operating and able to pay, or closed, or in bankruptcy.</li>
<li><b>Age:</b> older invoices are worth less, and very old ones may be past the statute of limitations.</li>
<li><b>Documentation:</b> invoice, proof of delivery, contract or purchase order, correspondence.</li>
<li><b>Disputes:</b> a documented dispute about quality or quantity lowers the price.</li>
<li><b>Size and number of accounts:</b> single invoices of a few hundred dollars can be sold; groups of accounts are priced together.</li>
</ul>''' + CTA,
     faq=[("Do I need my customer's permission to sell the invoice?", "Usually not. Most commercial contracts allow receivables to be assigned, and the Uniform Commercial Code generally makes restrictions on assigning accounts ineffective. Check your contract for anything unusual."),
          ("Will my customer know?", "Not before the sale. After the sale, the buyer (or its collection partner) contacts the customer to collect.")]),

dict(slug="customer-filed-bankruptcy-unpaid-invoices",
     title="Customer filed for bankruptcy with unpaid invoices: what to do | DeDram",
     h1="Your customer filed for bankruptcy. What happens to your unpaid invoices?",
     desc="If a customer files Chapter 11 or Chapter 7, your unpaid invoices become a claim in the case. How to file a proof of claim, priority for goods, and how to sell a bankruptcy trade claim.",
     sub="Your invoices don't disappear. They become a claim in the bankruptcy case, and you have choices: wait for the case to pay out, or sell the claim now.",
     body='''
<h2>First steps</h2>
<ol>
<li><b>Stop collecting directly.</b> The automatic stay forbids collection actions against the debtor once the case is filed.</li>
<li><b>Find the case.</b> The court notice, the debtor's claims agent website, or PACER shows the case number, the chapter and the deadlines.</li>
<li><b>File a proof of claim before the bar date.</b> List what you are owed as of the filing date, with invoices attached. In Chapter 11 a claim listed in the debtor's schedules as undisputed may count without filing, but filing your own is the safe course.</li>
<li><b>Check for priority.</b> Goods delivered in the 20 days before the filing can qualify as an administrative claim under section 503(b)(9), which is paid ahead of general unsecured creditors.</li>
</ol>
<h2>Chapter 11 vs Chapter 7</h2>
<p>In <b>Chapter 11</b> the company keeps operating and proposes a plan. Unsecured trade creditors are paid what the plan provides, sometimes in full, often a fraction, and usually only after many months. In <b>Chapter 7</b> a trustee sells the assets and pays creditors in order of priority; unsecured creditors often receive little or nothing.</p>
<h2>Selling your bankruptcy claim</h2>
<p>Trade claims in bankruptcy cases are bought and sold. The buyer pays you now and takes over the claim, the wait and the risk of a low payout; a short notice of the transfer is filed with the court. Selling makes sense when you need the cash, want to close the file, or doubt how much the plan will pay.</p>
<h2>A warning about preference claims</h2>
<p>Payments you received from the customer in the 90 days before the filing may be challenged as preferences. A claim buyer will ask about them; defenses such as ordinary course of business and new value often apply.</p>''' + CTA,
     faq=[("What is a bankruptcy trade claim?", "The right of a supplier or service provider to be paid for invoices owed by a company in bankruptcy. It can be held until the case pays out, or sold."),
          ("Can I still sell the claim if I haven't filed a proof of claim?", "Yes, but the buyer will usually want one on file, or the claim to be listed in the debtor's schedules as undisputed.")]),

dict(slug="disputed-invoice-options",
     title="Customer disputes your invoice: what are your options? | DeDram",
     h1="Your customer disputes an invoice. What are your options?",
     desc="Options when a business customer disputes an invoice: document, negotiate, split the undisputed amount, mediation, small claims or lawsuit, and when a disputed invoice can still be sold.",
     sub="A dispute doesn't mean the money is lost. It changes the path to getting paid.",
     body='''
<h2>1. Separate the dispute from the debt</h2>
<p>Ask the customer to put the dispute in writing: which items, what is wrong, how much they think they owe. Often only part of the invoice is disputed. Ask for payment of the undisputed part now; a customer who refuses to pay anything is telling you something.</p>
<h2>2. Gather your evidence</h2>
<p>Purchase order or contract, proof of delivery or completion, acceptance emails, change orders, and earlier correspondence where the work or goods were accepted without complaint. Disputes raised only after a payment reminder are weaker than those raised on delivery.</p>
<h2>3. Negotiate a settlement</h2>
<p>A discount in exchange for payment within a fixed number of days is often cheaper than months of argument. Put any settlement in writing.</p>
<h2>4. Escalate if needed</h2>
<ul>
<li>A demand letter from a lawyer or collection agency.</li>
<li>Mediation or arbitration, if your contract provides for it.</li>
<li>Small claims court for smaller amounts (limits vary by state), or a lawsuit for larger ones.</li>
</ul>
<h2>5. Sell it</h2>
<p>Disputed invoices are harder to sell than undisputed ones, but they can be sold when the documentation is solid, especially when the dispute covers only part of the amount. Expect a lower price that reflects the dispute.</p>''' + CTA,
     faq=[("Can a disputed invoice be sold?", "Sometimes. Buyers look at how strong your documentation is and how much is actually in dispute. Partially disputed invoices are often a fit."),
          ("How long do I have to sue over an unpaid invoice?", "It depends on the state and the type of contract, typically 3 to 6 years. See our guide on how long a business debt stays collectible.")]),

dict(slug="subcontractor-not-paid",
     title="Subcontractor not paid: liens, bonds, or selling the claim | DeDram",
     h1="Subcontractor or supplier not paid? Liens, payment bonds, or selling the claim.",
     desc="Options for unpaid construction subcontractors and suppliers: mechanic's liens on private projects, payment bond claims on public projects, prompt-pay laws, and selling the claim for cash.",
     sub="Construction has its own tools for getting paid, but they come with strict deadlines.",
     body='''
<h2>Private projects: the mechanic's lien</h2>
<p>On private projects, most states let unpaid contractors, subcontractors and suppliers record a lien against the property they improved. Deadlines are strict and vary by state: preliminary notices may be required early in the job, and the lien itself usually has to be recorded within roughly 60 to 120 days of last furnishing work or materials, then enforced by a lawsuit within a further set period. Missing a deadline usually loses the lien.</p>
<h2>Public projects: payment bond claims</h2>
<p>Public property can't be liened. Instead, the general contractor on federal projects must post a payment bond under the Miller Act, and states have similar "Little Miller Acts". Subcontractors and suppliers claim against the bond. On federal jobs, a second-tier claimant must give notice within 90 days of last furnishing and sue within one year.</p>
<h2>Prompt payment laws</h2>
<p>Many states require owners and contractors to pass payments down within a set number of days and add interest on late payments. Citing the statute in a demand letter often moves things.</p>
<h2>When the money still doesn't come</h2>
<p>If the general contractor is slow, out of business or in bankruptcy, the claim can still be worth something: through the lien, the bond, or a claim in the bankruptcy case. Selling it turns that into cash now, and the buyer takes on the time and cost of pursuing it.</p>''' + CTA,
     faq=[("Can I sell a claim that has a mechanic's lien or bond claim behind it?", "Yes. A recorded lien or a timely bond claim makes the claim more valuable, because it gives the buyer a second source of payment."),
          ("What about retainage?", "Unpaid retainage is a receivable like any other and can be sold, especially on projects that are finished.")]),

dict(slug="customer-not-paying-still-in-business",
     title="Customer still in business but not paying? What to do | DeDram",
     h1="Your customer is still in business but won't pay. What now?",
     desc="Steps for a business customer that is operating but not paying invoices: escalation, payment plans, stopping supply, demand letters, collection agencies, lawsuits, or selling the account.",
     sub="A customer that is still operating is the best kind of late payer to recover from. The question is how much time and money it is worth to you.",
     body='''
<h2>Escalate in steps</h2>
<ol>
<li><b>Go past accounts payable.</b> Contact the owner, CFO or controller directly; late payment is often a cash-flow decision made above the clerk you've been talking to.</li>
<li><b>Offer a payment plan.</b> Smaller amounts on fixed dates, confirmed in writing, often beat waiting for the full balance.</li>
<li><b>Stop further credit.</b> Put the account on cash-in-advance until it is current.</li>
<li><b>Send a formal demand.</b> A final letter with a deadline, the amount, interest if your terms allow it, and what will happen next.</li>
<li><b>Choose the next step:</b> collection agency, lawsuit, or sale of the account.</li>
</ol>
<h2>Agency, lawsuit or sale?</h2>
<p>An <b>agency</b> works on contingency and keeps a share of what it recovers. A <b>lawsuit</b> can get you a judgment, but costs money upfront and a judgment still has to be collected. A <b>sale</b> gives you a fixed price now and hands the whole effort to the buyer.</p>
<h2>Watch for warning signs</h2>
<p>Partial payments that stop, new excuses each month, staff turnover in their finance team, liens or lawsuits filed by other suppliers, or layoffs. These suggest the customer may be heading for closure or bankruptcy, and acting earlier is worth more.</p>''' + CTA,
     faq=[("Is it worth selling if the customer can still pay?", "Often yes. A customer that is still operating is exactly what buyers look for, so the price is better than for a closed business."),
          ("Should I charge interest on late invoices?", "Only if your contract or terms provide for it, or a state prompt-pay law applies.")]),

dict(slug="how-long-business-debt-collectible",
     title="How long is a business debt collectible? Statute of limitations by state | DeDram",
     h1="How long does a business debt stay collectible?",
     desc="The statute of limitations on unpaid business invoices: typical periods for written contracts, oral agreements and sale of goods, with examples from Texas, California, New York, Florida and Illinois.",
     sub="Each state sets a deadline for suing over an unpaid debt. After it passes, the claim becomes very hard to collect, and very hard to sell.",
     body='''
<h2>The general rule</h2>
<p>The limitation period usually starts when payment was due (or the last payment was made) and depends on the state and the type of agreement. For business debts, the common categories are:</p>
<ul>
<li><b>Sale of goods:</b> four years in most states, under the Uniform Commercial Code (UCC § 2-725), and parties can shorten it to as little as one year by contract.</li>
<li><b>Written contracts:</b> typically 4 to 6 years, longer in some states.</li>
<li><b>Oral agreements and open accounts:</b> often shorter, typically 2 to 6 years.</li>
</ul>
<h2>Examples</h2>
<table>
<tr><th style="text-align:left">State</th><th style="text-align:left">Written contract</th><th style="text-align:left">Oral / open account</th></tr>
<tr><td>Texas</td><td>4 years</td><td>4 years</td></tr>
<tr><td>California</td><td>4 years</td><td>2 years (open book account: 4 years)</td></tr>
<tr><td>New York</td><td>6 years</td><td>6 years</td></tr>
<tr><td>Florida</td><td>5 years</td><td>4 years</td></tr>
<tr><td>Illinois</td><td>10 years</td><td>5 years</td></tr>
</table>
<p style="font-size:14px;margin-top:10px">General information, not legal advice. Contracts can choose another state's law, and partial payments or written acknowledgments of the debt can restart the period in many states. Ask a lawyer about a specific claim.</p>
<h2>What this means in practice</h2>
<p>An invoice that is one or two years old is usually well within the limit, and still collectible. Waiting has a cost even inside the limit: the older the invoice, the harder it is to collect and the lower its value to a buyer. Claims near the end of the period are worth the least.</p>''' + CTA,
     faq=[("Does a judgment last longer than the original debt?", "Yes. A court judgment is typically enforceable for 10 years or more and can often be renewed, depending on the state."),
          ("Can I sell an invoice that is past the statute of limitations?", "Generally no; buyers look for claims that can still be enforced.")]),
]

INDUSTRIES = [
    ("construction", "Construction", "general contractors, subcontractors, suppliers and equipment rental companies",
     "Unpaid progress billings, change orders, retainage, and claims backed by mechanic's liens or payment bonds.",
     "subcontractor-not-paid"),
    ("it-managed-services", "IT and managed services", "managed service providers, software and IT consulting firms",
     "Unpaid monthly service invoices, project fees, and hardware resold to clients that stopped paying or closed.",
     "customer-not-paying-still-in-business"),
    ("distribution", "Wholesale and distribution", "distributors and wholesalers",
     "Open accounts of retailers, contractors and other trade customers that fell behind, closed, or filed for bankruptcy.",
     "customer-filed-bankruptcy-unpaid-invoices"),
    ("manufacturing", "Manufacturing", "manufacturers, including chemicals, metals and components",
     "Unpaid invoices for goods shipped to customers that disputed, delayed or stopped paying, including claims in customers' bankruptcy cases.",
     "customer-filed-bankruptcy-unpaid-invoices"),
    ("trucking-logistics", "Trucking and logistics", "carriers, freight brokers and logistics providers",
     "Unpaid freight bills and brokerage invoices, including those from shippers and brokers that went out of business.",
     "sell-unpaid-invoices"),
]
for slug, name, who, what, rel in INDUSTRIES:
    GUIDES.append(dict(
        slug=f"sell-receivables-{slug}",
        title=f"Sell overdue receivables: {name} | DeDram",
        h1=f"Sell overdue and written-off receivables — {name.lower()}",
        desc=f"DeDram buys overdue and written-off B2B invoices from {who}. {what}",
        sub=f"For {who} carrying invoices their customers haven't paid.",
        body=f'''
<h2>What we buy</h2>
<p>{what} Single accounts or groups of accounts, from 30 days past due to several years old, including accounts already written off.</p>
<h2>How it works</h2>
<ol><li>Send your A/R aging report or a short list of the accounts. Customer names are optional.</li>
<li>Within 3 business days we tell you which accounts we could buy and an indicative price.</li>
<li>If you go ahead, we sign a confidentiality agreement, review the documents and confirm the offer.</li>
<li>The accounts are assigned to DeDram and the price is paid.</li></ol>
<p>Related guide: <a href="/guides/{rel}.html">{next(g["h1"] for g in GUIDES if g["slug"] == rel)}</a></p>''' + CTA,
        faq=[]))

def _article(g):
    schema = '<script type="application/ld+json">' + _json.dumps({
        "@context": "https://schema.org", "@type": "Article", "headline": g["h1"], "description": g["desc"],
        "author": {"@type": "Organization", "name": "DeDram"}, "publisher": {"@type": "Organization", "name": "DeDram"},
        "mainEntityOfPage": f"{BASE}/guides/{g['slug']}.html"}) + '</script>\n'
    if g["faq"]:
        schema += faq_schema(g["faq"])
    faq = (f'''<section><div class="wrap"><div class="section-head"><div class="kicker">FAQ</div><h2>Common questions</h2></div>
<div class="faq-list">
{faq_html(g["faq"])}
</div></div></section>''' if g["faq"] else "")
    return head(g["title"], g["desc"], f"/guides/{g['slug']}.html", schema) + f'''
<section class="page-head">
  <div class="wrap">
    <div class="kicker"><a href="/guides.html" style="text-decoration:none">Guides</a></div>
    <h1>{g["h1"]}</h1>
    <p class="sub">{g["sub"]}</p>
  </div>
</section>
<section><div class="wrap"><div class="prose">{g["body"]}</div></div></section>
{faq}''' + FOOT

(OUT / "guides").mkdir(exist_ok=True)
for g in GUIDES:
    (OUT / "guides" / f"{g['slug']}.html").write_text(_article(g))

_q = [g for g in GUIDES if not g["slug"].startswith("sell-receivables-")]
_i = [g for g in GUIDES if g["slug"].startswith("sell-receivables-")]
(OUT / "guides.html").write_text(head("Guides: unpaid business invoices and claims | DeDram",
    "Practical guides for businesses with unpaid invoices: write off or sell, disputes, customer bankruptcy, liens and bonds, statute of limitations.",
    "/guides.html") + '''
<section class="page-head"><div class="wrap"><div class="kicker">Guides</div><h1>Unpaid invoices: your options</h1>
<p class="sub">Short, practical answers for businesses whose customers haven't paid.</p></div></section>
<section><div class="wrap"><div class="value-list">''' +
    "".join(f'<div class="value-row"><h3><a href="/guides/{g["slug"]}.html">{g["h1"]}</a></h3><p>{g["desc"]}</p></div>' for g in _q) +
    '''</div><div class="section-head" style="margin-top:48px"><div class="kicker">By industry</div></div><div class="value-list">''' +
    "".join(f'<div class="value-row"><h3><a href="/guides/{g["slug"]}.html">{g["h1"].split("— ")[1].capitalize()}</a></h3><p>{g["sub"]}</p></div>' for g in _i) +
    '</div></div></section>' + FOOT)
