#!/usr/bin/env python3
"""Creator Money Wire — static blog generator. Run: python3 build.py
Colour: hard purple #8E24AA on pure white — the Wire desk purple.
Host (planned): creator-money-wire.pages.dev
EDITORIAL RULES: the Wire desk voice only — no fake author personas, no fake
earnings claims, no screenshots of anyone's dashboard. Every number on this
site traces to an official YouTube help or announcement page, named in the
source box on the page, with a checked-on date. Information only."""
import json, os

BASE = "https://creator-money-wire.pages.dev"
ROOT = os.path.dirname(os.path.abspath(__file__))
CHECKED = "5 December 2026"
PUBDATE = "2026-12-04"
PUBDATE_HUMAN = "4 December 2026"
NEWDATE = "2026-12-05"
NEWDATE_HUMAN = "5 December 2026"
INDEXNOW_KEY = "56109ef3a81dee17b79b2164b8802b81"
ACCENT = "#8E24AA"

LOGO = ('<svg width="24" height="24" viewBox="0 0 64 64" aria-hidden="true">'
        '<circle cx="32" cy="32" r="27" fill="#ffffff"/>'
        '<path d="M27 19 L49 32 L27 45 Z" fill="#8E24AA" stroke="#8E24AA" '
        'stroke-width="3" stroke-linejoin="round"/></svg>')

NAV = [("/", "Home"), ("/category/policy-changes/", "Policy Changes"),
       ("/category/earnings-maths/", "Earnings Maths"), ("/category/getting-paid/", "Getting Paid"),
       ("/ypp-checker/", "Eligibility Checker"), ("/ypp-change-log/", "Change Log"),
       ("/saved/", "Saved"), ("/about/", "About")]

CATEGORIES = {
    "policy-changes": "Policy Changes",
    "earnings-maths": "Earnings Maths",
    "getting-paid": "Getting Paid",
}

TOOLS = [
    ("YT Earnings", "Y", "#C62828", "https://yt-earnings.pages.dev", "YouTube earnings calculator by views, niche and country"),
    ("PriceMyDeal", "P", "#6A1B9A", "https://pricemydeal.pages.dev", "Sponsorship and brand-deal rate calculators for creators"),
    ("CreatorFlow", "C", "#00897B", "https://creatorsflow-ai.pages.dev", "Free tools and guides for YouTube creators"),
    ("SubtitleFlow", "S", "#3949AB", "https://subtitleflow-ai.pages.dev", "Subtitle tools: convert, merge, resync and fix SRT files"),
    ("CutMint", "C", "#00BFA5", "https://cutmint.pages.dev", "Auto video editor in your browser"),
]

SRC_CHANGES = ("YouTube Help — “Changes to the YouTube Partner Program” (support.google.com/youtube/answer/12843009), "
               "and YouTube’s announcement of 10 August 2026. Read 4 December 2026.")
SRC_SHORTS = ("YouTube Help — “YouTube Shorts monetization policies” (support.google.com/youtube/answer/12504220), "
              "and “Changes to the YouTube Partner Program” (answer/12843009). Read 4 December 2026.")
SRC_EXPANDED = ("YouTube Help — “Overview of the expanded YouTube Partner Program” (support.google.com/youtube/answer/13429240), "
                "country list read in full, 4 December 2026.")
SRC_INAUTHENTIC = ("TeamYouTube — “Response to creator questions about YPP policies (July 2025)” (support.google.com/youtube/thread/356734251), "
                   "and YouTube Help — channel monetization policies. Read 4 December 2026.")
SRC_ADSENSE = ("Google AdSense Help — “Payment thresholds” (support.google.com/adsense/answer/1709871), "
               "“Payment timelines for AdSense” (answer/7164703) and “Steps to getting paid” (answer/1709858). "
               "Read in full 5 December 2026.")
SRC_EXPANDED5 = ("YouTube Help — “Overview of the expanded YouTube Partner Program” (support.google.com/youtube/answer/13429240), "
                 "country list and thresholds read in full, 5 December 2026; February 2027 position from “Changes to the YouTube Partner Program” (answer/12843009).")

# ---------------------------------------------------------------- posts
# body is HTML. Every post carries: checked line + source box (added by template).
POSTS = [
 dict(slug="adsense-pakistan-payment-thresholds-and-holds",
      title="AdSense for Pakistani YouTubers: Payment Thresholds, Holds and the Monthly Timeline",
      category="getting-paid",
      date=NEWDATE, date_human=NEWDATE_HUMAN,
      dek="Getting into YPP is only half the job — AdSense pays nothing until your balance crosses a set of thresholds, in the right order, with no holds. Google’s own numbers, and the Pakistan currency catch nobody mentions.",
      source=SRC_ADSENSE,
      body="""
<p>Ask a room of newly monetized Pakistani creators when their first payment arrives and you will hear a confident answer: “When I hit $100.” That number is real — it is in Google’s own AdSense help pages — but it is only one of <strong>five thresholds</strong> standing between your channel and your bank, and it is not even the first one you meet. This post walks the whole staircase, in the order Google built it, using only Google’s published figures — including the part that matters most in Pakistan and is almost never said out loud: <strong>Google’s threshold table has no Pakistani rupee row.</strong></p>
<h2>The five thresholds, in Google’s own table</h2>
<p>AdSense Help’s “Payment thresholds” page is explicit that thresholds “vary depending on the reporting currency in your account” — currency, not country. For an account reporting in US dollars, the table reads:</p>
<ul>
<li><strong>Tax information — $0.</strong> Depending on your location, tax information may be required from the start.</li>
<li><strong>Identity verification — $0.</strong> Google states the identity verification threshold “is now $0”: you must verify your identity before the account can start showing ads and receiving payments.</li>
<li><strong>Address verification — $10</strong> (or local equivalent). At this level Google verifies your payment address with a PIN sent by post. The “Steps to getting paid” page says the PIN may take up to 2–3 weeks to arrive, and you have 4 months from the date it is generated to enter it.</li>
<li><strong>Payment method selection — $10.</strong> Only when your balance reaches this threshold can you choose a form of payment; the methods offered to your account are the ones shown in AdSense at that point.</li>
<li><strong>Payment — $100.</strong> “You’ll be paid out when your outstanding earnings reach the payment threshold, as long as there are no holds on your account and you’re in compliance with our Program policies.”</li>
</ul>
<p>There is also a cancellation threshold of $10: close an account with a balance above it and the final payment follows within approximately 90 days of the end of the month, provided the steps to get paid are complete.</p>
<h2>The Pakistan catch: read the currency rows, not the rumours</h2>
<p>Read Google’s table in full — we did, on 5 December 2026 — and you will find rows for the US dollar, euro (€70 payment threshold), pound (£60), Indian neighbour currencies and more than two dozen others. <strong>There is no PKR row.</strong> That is not an oversight you can appeal; it is how the system is documented. What it means practically is simple: the threshold that governs your account is the one attached to <em>your account’s reporting currency</em>, shown on your own Payments page — for a US-dollar-reporting account, the $100 line above. Anyone quoting you a rupee threshold is quoting a number Google does not publish. Check your own Payments page; it is the only page whose figure applies to you.</p>
<p>One more structural point Pakistani creators miss: thresholds apply <strong>per payments account</strong>. If you hold separate payments accounts for AdSense and YouTube, Google states each one “needs to reach the payment threshold to be paid out” — balances do not merge to cross the line.</p>
<h2>The monthly timeline, once you are over the line</h2>
<p>Crossing $100 does not put money in motion the same day. Google’s “Payment timelines” page runs a fixed monthly cycle:</p>
<ul>
<li><strong>7th–12th:</strong> finalized YouTube earnings for the previous month are added to your YouTube payments account balance in AdSense.</li>
<li><strong>By the 20th:</strong> changes to payment information — including removing payment holds — must be completed on or before the 20th, and your total balance on the 20th must reach the payment threshold. Miss either condition and “you will not be paid that month and your balance will be rolled over to the following month.” Nothing is lost; it is deferred.</li>
<li><strong>21st–26th:</strong> a “Payment pending” line appears and the payment is issued to your banking institution. Google says you receive it up to seven business days after it was issued, and if the 21st falls on a weekend or holiday, issuing may shift to the first business day after.</li>
</ul>
<p>So the honest answer to “when does June’s money arrive?” is: finalized in early July, issued between 21 and 26 July if the balance and holds were right on the 20th, in your hands up to seven business days after issue. Every “AdSense is late” panic that ignores the 20th-of-the-month rule is a panic about a calendar, not a company.</p>
<h2>Holds: the reasons money stops even above $100</h2>
<p>A payment hold overrides the threshold entirely. From Google’s own pages, the blocking conditions are the unfinished items on the “steps to getting paid” path: identity not verified, address not verified (the PIN step), required tax information not submitted, no payment method selected, or an account not in compliance with program policies. Google also lets you place a <strong>self-hold</strong> — a deliberate pause of up to one year, set in Payments settings — which is worth knowing about mainly so you can check you have not set one by accident, and so you know a raised personal payment threshold in your settings is your own doing, not Google’s. The fix for every hold is the same shape: the alert sits on your Payments page, names the missing step, and must be cleared <strong>by the 20th</strong> to make that month’s payment run.</p>
<h2>The Wire desk checklist</h2>
<ol>
<li>Verify identity as soon as AdSense asks — the threshold is $0, so it can be asked immediately.</li>
<li>At $10, order the address PIN early and enter it well inside the 4-month window; postal time to Pakistan is your risk, not Google’s.</li>
<li>At $10, select your payment method in the same session.</li>
<li>Submit any tax information your account requests before it becomes a hold.</li>
<li>Read your balance on the 20th, not the 21st — that is the day the month is decided.</li>
</ol>
<h2>The Wire desk view</h2>
<p>For a Pakistani channel, the $100 threshold is not a finish line; at local RPMs it can be most of a year of earnings, which is exactly why the smaller gates matter — a PIN left unentered for four months can cost more than a slow quarter. The system is not mysterious. It is a staircase with published numbers, a monthly calendar with published dates, and one honest gap — no PKR row — that your own Payments page, and only that page, fills in.</p>
"""),
 dict(slug="the-3-uploads-in-90-days-rule-explained",
      title="The 3 Uploads in 90 Days Rule: The Lower Tier’s Quiet Condition",
      category="getting-paid",
      date=NEWDATE, date_human=NEWDATE_HUMAN,
      dek="Everyone quotes the lower YPP tier as “500 subscribers”. Almost nobody quotes its second condition: 3 valid public uploads in the last 90 days. What counts, how the rolling window traps returning creators, and why Pakistan watches from outside.",
      source=SRC_EXPANDED5,
      body="""
<p>Quote the expanded YouTube Partner Program anywhere and you will hear two numbers: 500 subscribers, and 3,000 watch hours or 3 million Shorts views. There is a third condition, sitting in the middle of YouTube’s own sentence, that decides real applications — and it is the one that quietly expires while you are not looking: <strong>3 valid public uploads in the last 90 days</strong>. This post gives that rule the full treatment: what it is, where it applies, how the rolling window works against returning creators, and the February 2027 position.</p>
<h2>The full sentence, from YouTube’s help page</h2>
<p>YouTube’s expanded-YPP page states the eligibility thresholds as two complete routes, and the upload rule appears in both:</p>
<ul>
<li><strong>500 subscribers</strong>, with <strong>3 valid public uploads in the last 90 days</strong>, and <strong>3,000 qualified watch hours in the last 12 months</strong> — or</li>
<li><strong>500 subscribers</strong>, with <strong>3 valid public uploads in the last 90 days</strong>, and <strong>3 million qualified Shorts views in the last 90 days</strong>.</li>
</ul>
<p>Meeting them — in a country where the expanded tier is available — lets a creator apply for earlier access to fan funding (channel memberships, Super Chat, Super Stickers, Super Thanks) and YouTube Shopping features. It does <strong>not</strong> unlock ad or Premium revenue sharing; that still requires the full tier of 1,000 subscribers plus the watch thresholds. The same page lists the standing requirements around the numbers: follow the channel monetization policies, be based in an available country, have 2-Step Verification on, and link one active AdSense for YouTube account. If you are not yet eligible, the page’s own advice is to select “Get notified” in the Earn area of YouTube Studio.</p>
<h2>Why the upload rule exists — and why it bites</h2>
<p>The watch thresholds measure your past year or past quarter. The upload rule measures something else: whether the channel is <em>currently alive</em>. Three uploads across 90 days is a deliberately low bar — roughly one public upload a month — but it is a <strong>rolling</strong> window, and rolling windows have a property that fixed deadlines do not: they move while you sleep. An upload that counted in October ages out in January. A channel can hold 500 subscribers and 3,000 hours permanently — subscribers rarely leave in bulk and hours stay counted for 12 months — while its upload count silently drops from 3 to 2 on an ordinary Tuesday, taking eligibility with it.</p>
<p>The trap case is the returning creator. A channel that published heavily in 2025, paused, and comes back in 2027 with its hours intact will find the audience thresholds met and the activity condition failed — not because of anything it did wrong, but because the last 90 days are empty. The fix is equally unglamorous: three genuine public uploads, spaced so the window never empties again. One upload every three weeks keeps the count at three with margin; one a month keeps it alive with none. Note that February 2027 brings a separate, programme-wide activity test for partners — a different rule, covered in <a href="/posts/ypp-bar-doubles-february-2027/">our explainer</a> — do not merge the two in your planning.</p>
<h2>What “valid public” is doing in that sentence</h2>
<p>Two words in the rule carry weight. <strong>Public</strong>: an upload only counts while it is a public upload — work sitting in private or unlisted form is not an upload the public, or this rule, can see. <strong>Valid</strong>: the upload must be a real, policy-compliant upload to your channel; the application that follows is reviewed against the channel monetization policies as a whole, so three uploads manufactured to trip a counter — near-identical, mass-produced filler — walk straight into the <a href="/posts/inauthentic-content-july-2025-what-gets-rejected/">inauthentic content policy</a> at review. The rule is an activity test, not a loophole, and YouTube reviews the channel, not the counter.</p>
<h2>The Pakistan paragraph — read it before planning around this tier</h2>
<p>Everything above describes a tier that, as we have reported twice and re-checked on the official country list on 5 December 2026, <strong>is not available in Pakistan</strong>. The expanded programme is a country rollout; Pakistan is not on the list, and YouTube’s page states that creators outside the listed countries see “no changes to the YouTube Partner Program for you.” So for a Pakistani channel, the 3-uploads rule is knowledge, not a target: your first door remains full YPP, and the uploads habit is still worth building — because the same consistency is what the February 2027 activity test rewards, and because a channel uploading steadily is the only kind that reaches 4,000 (soon 8,000) hours anyway. If you create from a country on the list — India is — the rule is a live condition of your application, and the rolling window deserves a calendar reminder of its own. Our full fact-check of the confusion this causes is <a href="/posts/the-500-subscriber-myth-pakistan-fact-check/">here</a>.</p>
<h2>February 2027 changes nothing here</h2>
<p>YouTube’s changes page is explicit that the February 2027 update makes <strong>no changes to the eligibility requirements for fan funding</strong> — the tier this rule belongs to. The 500 subscribers, the 3 valid public uploads in 90 days, and the 3,000 hours or 3 million Shorts views all survive the doubling untouched, in the countries that have them. What doubles is the ad-revenue door above it. Which produces the odd, true summary of 2027: the lower tier’s quiet condition stays exactly as demanding as it is today — three uploads, every 90 days, forever rolling — while the door it leads towards gets twice as far away for new applicants.</p>
<h2>The Wire desk view</h2>
<p>Thresholds get the headlines because they are big numbers. Conditions get the applications, because they are the part that expires. If you are in an eligible country and anywhere near 500 subscribers, treat the upload rule as a standing order rather than a milestone: it is never “done”, only currently true. And if you are in Pakistan, file this post under the most useful category there is — a rule you fully understand, that does not apply to you, quoted daily by people who have not read it.</p>
"""),
 dict(slug="ypp-bar-doubles-february-2027",
      title="1 February 2027: The YPP Bar Doubles — The Full Explainer",
      category="policy-changes",
      dek="From 1 February 2027, new applicants for ad and Premium revenue need 1,000 subscribers plus 8,000 watch hours or 20 million Shorts views. Here is exactly what changes, who it touches, and who it does not.",
      source=SRC_CHANGES,
      body="""
<p>On 10 August 2026, YouTube announced the biggest change to the YouTube Partner Program since 2018. From <strong>1 February 2027</strong>, the viewing thresholds a new channel must clear to earn advertising and YouTube Premium revenue <strong>double</strong>. The subscriber requirement does not move. If you are a small creator working towards monetization right now, this date — not some vague “next year” — is the one your plan has to be built around.</p>
<h2>The new numbers, side by side</h2>
<p>Until 31 January 2027, a channel applying for ad and Premium revenue sharing needs 1,000 subscribers plus either 4,000 qualified public watch hours in the last 12 months, or 10 million qualified Shorts views in the last 90 days. From 1 February 2027, the same application needs:</p>
<ul>
<li><strong>1,000 subscribers</strong> — unchanged.</li>
<li><strong>8,000 qualified watch hours</strong> in the last 365 days — double the current 4,000, <em>or</em></li>
<li><strong>20 million qualified Shorts views</strong> in the last 90 days — double the current 10 million.</li>
</ul>
<p>It is still one path or the other. You do not need both the hours and the Shorts views, and the hours are counted over a rolling 365 days, not a calendar year. “Qualified” matters: watch time from private, unlisted or deleted videos does not count, and Shorts views must be valid public views.</p>
<h2>Who this actually hits</h2>
<p>The doubled bar applies to <strong>new applicants</strong> — channels applying for ad and Premium revenue sharing on or after 1 February 2027. YouTube’s help page is explicit that creators already earning ad and Premium revenue keep their place: existing partners do <strong>not</strong> have to re-qualify against 8,000 hours or 20 million Shorts views. If you are already in, the entry change is not your problem. Two other changes are — the new terms deadline and the Shorts earnings floor, both covered below and in their own Wire posts.</p>
<p>The practical consequence is a two-tier world for the next few months. A channel that clears 4,000 hours and applies in January 2027 gets reviewed under the old bar. The identical channel applying on 2 February needs twice the watch time. Nothing about the channel changed — only the calendar did. That is why the Wire desk’s advice is blunt: if you are within reach of the current thresholds, treat January 2027 as your application deadline, not February.</p>
<h2>What does not change</h2>
<p>Three things stay exactly as they are, and each one is widely misreported:</p>
<ul>
<li><strong>Fan funding and Shopping thresholds are unchanged.</strong> YouTube states there are no changes to the eligibility requirements for fan funding, YouTube Creator Partnerships or YouTube Shopping. In countries with the expanded tier, the 500-subscriber route to fan funding survives untouched.</li>
<li><strong>The review itself is unchanged.</strong> Meeting the numbers still only earns you a review against the channel monetization policies — it has never been a guarantee of acceptance.</li>
<li><strong>Long-form revenue share is unchanged.</strong> The split on watch-page ads is not part of this announcement.</li>
</ul>
<h2>The two changes that reach existing partners</h2>
<p>First, <strong>every current partner must review and accept the updated terms in YouTube Studio by 31 January 2027</strong>. Miss it, and from 1 February you stop earning from the affected features until you accept — you are not expelled, but the money pauses. We walk through the clicks in <a href="/posts/accept-new-ypp-terms-by-31-january-2027/">our step-by-step post</a>.</p>
<p>Second, from 1 February 2027, <strong>Shorts earnings get a rolling floor</strong>: to earn from the Shorts Creator Pool and Shorts Premium revenue in a given month, a channel needs at least 10 million qualified Shorts views in the last 90 days. This one applies to everyone in the program, veterans included. Our <a href="/posts/under-10m-shorts-views-2027-plan/">planning post</a> works through what to do if you are under that line.</p>
<h2>One more thing: the new activity test</h2>
<p>The same announcement quietly rewrites what counts as an “active” channel. From 1 February 2027, a channel is considered active if it meets <em>any one</em> of: 1,000 qualified watch hours in the past 365 days; 1 million qualified Shorts views in the last 90 days; or uploading 2 long-form videos or 5 Shorts every 90 days. For most working channels this is a low bar — but a channel that monetized once and went silent is exactly who it is aimed at.</p>
<h2>The Wire desk view</h2>
<p>Doubling the bar does not change what a view is worth; it changes how long you work unpaid before the first ad dollar. For creators in Pakistan, India and the wider global South — where RPMs are already at the low end — the honest reading is that the runway just got longer, and the maths of whether a niche can pay you back matters more, not less. Run your own numbers with the free <a href="https://yt-earnings.pages.dev/?ref=creator-money-wire" target="_blank" rel="noopener">YT Earnings estimator</a> before you commit another six months to a format. And if you are close to the old thresholds, do not drift: January is the last month the old door is open.</p>
"""),
 dict(slug="under-10m-shorts-views-2027-plan",
      title="Under 10M Shorts Views Every 90 Days? Your 2027 Plan",
      category="earnings-maths",
      dek="From February 2027, Shorts only earn from the Creator Pool in months where your channel holds 10 million qualified Shorts views across the last 90 days. If you are under that line, here is the honest plan.",
      source=SRC_SHORTS,
      body="""
<p>Here is the sentence that matters, straight from YouTube’s Shorts monetization policies: starting 1 February 2027, to be eligible to earn a share of Shorts ad revenue from the Creator Pool — and YouTube Premium revenue for Shorts — in a given month, you need at least <strong>10 million qualified Shorts views in the last 90 days</strong>. Not once. Every rolling 90 days, for every month you want Shorts money.</p>
<h2>What this rule is — and what it is not</h2>
<p>It is <strong>not</strong> an entry requirement and it is <strong>not</strong> an expulsion rule. Falling under 10 million does not remove you from the YouTube Partner Program, and it does not touch your long-form watch-page ad revenue or long-form Premium revenue at all. What pauses is one income line: Shorts pool payouts for the months in which you are under the floor. Climb back over it, and Shorts earnings resume for the months you qualify. Think of it as a tap that turns off and on with your trailing 90-day view count, not a door that locks behind you.</p>
<p>Notice, too, that this floor is separate from the new entry bar. A brand-new applicant from February 2027 needs 20 million Shorts views in 90 days to get in through the Shorts path. An existing partner needs “only” 10 million in 90 days to keep Shorts paying. Two different numbers, two different jobs — confusing them is how bad advice spreads.</p>
<h2>The arithmetic of 10 million in 90 days</h2>
<p>Ten million views over 90 days is roughly <strong>111,000 views a day, every day</strong> — about 3.33 million a month, sustained. That is not a viral spike; a single 10-million-view week followed by silence fails by week thirteen, because the window rolls. The views that carried you age out day by day, and the floor is tested against what remains. Any plan built on “one big hit” is a plan to earn Shorts money for about one quarter and then stop.</p>
<p>This is also why the Wire desk will not print the sentence “Shorts pay $X per 1,000 views” as if it were a rate card. Shorts money comes out of a pooled split — see <a href="/posts/shorts-creator-pool-how-the-45-percent-splits/">how the 45% actually splits</a> — so the same 10 million views pay different amounts in different countries and months. What the floor controls is whether you are in the pool at all.</p>
<h2>A plan for channels under the line</h2>
<h3>1. Decide whether Shorts money is even your business</h3>
<p>For most small channels, Shorts pool payouts were always the smallest line in the dashboard — pocket money next to long-form ads, memberships, or a single brand deal. If your Shorts exist to funnel viewers to long-form videos, products or clients, the floor changes almost nothing about your real economics. Price the work that actually pays with <a href="https://pricemydeal.pages.dev/?ref=creator-money-wire" target="_blank" rel="noopener">PriceMyDeal</a> and keep Shorts as marketing, not income.</p>
<h3>2. If you chase the floor, chase consistency, not spikes</h3>
<p>A rolling 90-day window rewards a metronome. Three decent Shorts a day that each pull steady views will hold a trailing total far more reliably than one monthly gamble. It also keeps you clear of the channel activity test (5 Shorts every 90 days is the minimum upload route — you will be far past it) and gives the algorithm more surface to learn from.</p>
<h3>3. Protect the funnel, whatever you choose</h3>
<p>Every Short should point somewhere you own the economics: a long-form video, a playlist, a product. Related-video links and pinned comments are the plumbing. If Shorts pool money pauses in a weak quarter, the funnel keeps paying.</p>
<h3>4. Watch the trailing number, not the monthly one</h3>
<p>Your decision metric from February 2027 is “qualified Shorts views, last 90 days” — the figure in YouTube Analytics on a 90-day view. Check it weekly. If it is sliding towards 10 million, you have weeks to react while the window still holds your older, stronger days.</p>
<h2>The honest bottom line</h2>
<p>Most small creators reading this will not hold 10 million Shorts views every 90 days, and the Wire desk will not pretend otherwise. The 2027 rules quietly reclassify Shorts for small channels: from an income source into an audience source. Channels that accept that early — and build long-form, fan funding and deals on top of the audience — will barely notice February. Channels that keep budgeting around Shorts payouts are budgeting around money that is about to become conditional.</p>
"""),
 dict(slug="pakistan-creators-no-500-subscriber-tier",
      title="Pakistan Creators: There Is No 500-Subscriber Tier — What That Changes",
      category="getting-paid",
      dek="The expanded YPP tier — 500 subscribers, fan funding, Shopping — is not available in Pakistan. YouTube’s own country list settles it. Here is what that means for your first rupee, and what to do instead.",
      source=SRC_EXPANDED,
      body="""
<p>Somewhere in almost every Pakistani creator group, someone is giving this advice: “Get to 500 subscribers and you can start earning — memberships, Supers, Shopping.” It is good advice in India. It is wrong in Pakistan, and YouTube’s own help pages prove it in about thirty seconds.</p>
<h2>The two lists YouTube actually publishes</h2>
<p>YouTube runs two different country lists, and mixing them up is the source of the confusion. The first list — <strong>YPP availability</strong> — names the countries where the Partner Program exists at all. Pakistan is on it: Pakistani creators can join YPP, run ads and get paid. Nobody is disputing that.</p>
<p>The second list sits on the help page for the <strong>expanded YouTube Partner Program</strong> — the earlier-access tier that lets eligible creators apply at <strong>500 subscribers</strong> with 3 valid public uploads in the last 90 days, plus either 3,000 qualified watch hours in 12 months or 3 million qualified Shorts views in 90 days. That tier unlocks fan funding (channel memberships, Super Chat, Super Stickers, Super Thanks) and Shopping features — earlier than ad revenue.</p>
<p>Read that second list carefully and you will find India on it. You will find Bangladesh’s neighbours, half of Asia, most of the world. <strong>You will not find Pakistan.</strong> As of our check on 4 December 2026, Pakistan is not among the countries where the expanded tier is available. The help page even adds the line that settles arguments: if you are not in one of the listed countries, “there are no changes to the YouTube Partner Program for you.”</p>
<h2>What that means in practice</h2>
<ul>
<li><strong>Your first monetization door is the full one:</strong> 1,000 subscribers plus 4,000 watch hours or 10 million Shorts views — and from 1 February 2027, 8,000 hours or 20 million Shorts views for new applicants. There is no earlier door.</li>
<li><strong>No fan funding before full YPP.</strong> Memberships and Supers are features Indian creators at 500 subscribers can switch on. A Pakistani channel cannot — they arrive only with full partnership.</li>
<li><strong>No Shopping early access either.</strong> The product-tagging route into affiliate income follows the same tier.</li>
<li><strong>Nothing about this is a ban or a penalty.</strong> It is a rollout list. Pakistan is simply not in this wave of it, the same way Pakistan <em>is</em> in the main program. Do not let anyone sell you a “fix” — there is no setting, VPN trick or channel-country change that legitimately changes which list your audience and tax residency put you on, and faking your location risks the account itself.</li>
</ul>
<h2>What to do instead</h2>
<p><strong>Plan for one threshold, not two.</strong> Every hour of strategy that assumes a 500-subscriber income milestone is wasted. Your plan has exactly one gate — full YPP — and until February 2027 it is the lowest it will ever be again. If you are anywhere near 4,000 hours, the calendar is your biggest asset; see <a href="/posts/ypp-bar-doubles-february-2027/">the full explainer on the doubling</a>.</p>
<p><strong>Build income that does not need YPP at all.</strong> Brand deals, UGC work for local businesses, affiliate links in descriptions, and services sold to your audience all pay before monetization — and in Pakistan’s low-RPM reality, they often keep paying better after it. When a brand does approach you, price it properly with <a href="https://pricemydeal.pages.dev/?ref=creator-money-wire" target="_blank" rel="noopener">PriceMyDeal</a> instead of accepting the first number in a DM.</p>
<p><strong>Keep an eye on the list, not on rumours.</strong> Country lists change; YouTube has expanded the tier in waves before. The page to bookmark is YouTube’s own expanded-YPP help page, and the day “Pakistan” appears on it, the Wire will report it — with the date we checked, as always.</p>
<p>One more consequence worth naming: because the fan-funding door is closed, a Pakistani channel’s early audience has nothing to buy from you inside YouTube — no membership to join, no Super Thanks to send. If your viewers want to support you before full YPP, that support has to live somewhere else: a product, a service, a community off the platform. Creators in expanded-tier countries can postpone building that outside income. You cannot — and, built early, it becomes the income line that survives every policy change YouTube announces next.</p>
<h2>The Wire desk view</h2>
<p>The 500-subscriber tier was designed to let small creators earn something while they climb. Pakistani creators climb without it. That is not a reason to quit; it is a reason to plan honestly — one gate, a February deadline, and income built outside AdSense from day one. Anyone telling you otherwise is reading an Indian help page and calling it yours.</p>
"""),
 dict(slug="accept-new-ypp-terms-by-31-january-2027",
      title="Accept the New YPP Terms by 31 January 2027: Step by Step",
      category="policy-changes",
      dek="Every existing partner must review and accept YouTube’s updated monetization terms in Studio by 31 January 2027, or earnings from the affected features pause on 1 February. The exact clicks, and what happens if you miss it.",
      source=SRC_CHANGES,
      body="""
<p>This is the shortest post on the Wire and possibly the most valuable. If your channel is already in the YouTube Partner Program, there is one administrative task standing between you and an uninterrupted February: <strong>review and accept the updated YPP terms in YouTube Studio by 31 January 2027</strong>. It takes a few minutes. Missing it does not get you expelled — but from 1 February 2027, YouTube says plainly, you stop earning from the associated monetization features until you accept.</p>
<h2>What you are actually accepting</h2>
<p>The updated terms arrive as modules, and you may see more than one:</p>
<ul>
<li>The <strong>Watch Page Monetization Module</strong> — the terms behind long-form ad and Premium revenue.</li>
<li>The <strong>Shorts Monetization Module</strong> — the terms behind Shorts ad revenue sharing and Shorts Premium revenue.</li>
<li>The <strong>Commerce Product Module</strong> — YouTube is moving everyone onto the current version of these fan-funding terms. YouTube states this move changes no eligibility thresholds, no product behaviour and no revenue share; it is a legal-consistency update. Accept it by the same 31 January deadline.</li>
</ul>
<p>These modules sit on top of the changes taking effect 1 February 2027 — the doubled entry bar for new applicants, the 10-million-view Shorts earnings floor, and the updated channel activity test — all explained in <a href="/posts/ypp-bar-doubles-february-2027/">our full explainer</a>. Accepting the terms does not re-qualify you against the new entry thresholds; existing partners keep their status.</p>
<h2>Step by step</h2>
<ol>
<li><strong>Sign in to YouTube Studio</strong> — on desktop or in the Studio app — with the account that owns the channel. If you run the channel through a Brand Account, be the owner, not an editor: only the right permission level can accept terms.</li>
<li><strong>Find the terms notification.</strong> YouTube places it on your Studio dashboard, or in the <strong>Earn</strong> tab. If a banner about updated Partner Program terms is sitting there, that is the one.</li>
<li><strong>Open each module and read it.</strong> Watch Page, Shorts, and Commerce Product if it is shown. The Wire desk’s rule: at minimum, read the sections on revenue share, payment and termination — the parts that decide your money.</li>
<li><strong>Accept and submit each one.</strong> Tick, confirm, submit — per module, not once for the account. Half-done is the common failure: the Watch Page module accepted, the Shorts module still pending, Shorts money paused in February.</li>
<li><strong>Verify.</strong> Return to the Earn tab and confirm no pending terms remain. A clean Earn page in January is the whole job done.</li>
</ol>
<h2>If you miss the deadline</h2>
<p>Nothing explodes. You are not removed from YPP and your videos are not demonetized retroactively. What happens is narrower and dumber: from 1 February 2027, earnings from the features covered by the unaccepted modules <strong>stop</strong>, and they restart when you accept. Views earned while the tap was off are not back-paid. A channel that notices in March has simply donated February’s revenue from those features to nobody. Set the reminder for January, not for the 31st.</p>
<h2>Two traps to avoid</h2>
<p><strong>Phishing.</strong> A deadline like this is bait. YouTube’s acceptance flow lives inside YouTube Studio — you navigate there yourself. Treat any email, DM or “creator support” message asking you to accept terms through a link, or to “verify” your channel by signing in on an unfamiliar page, as hostile until proven otherwise. The Wire desk rule for every deadline on this site: open Studio by typing the address yourself.</p>
<p><strong>The wrong channel.</strong> Creators with several channels must accept per channel, in each channel’s Studio. Accepting on your big channel does nothing for the small one.</p>
<h2>While you are in Studio: two free checks</h2>
<p>Accepting the terms puts you in the Earn tab anyway, so spend the extra minute on the two numbers February will judge you by. First, your qualified Shorts views over the last 90 days — the figure that decides whether Shorts pool money flows in February (see <a href="/posts/under-10m-shorts-views-2027-plan/">the plan if you are under 10 million</a>). Second, your activity position: 1,000 watch hours in 365 days, 1 million Shorts views in 90 days, or the upload minimums — any one of the three keeps you “active” under the new test. Knowing both numbers in December turns February from a surprise into a schedule.</p>
<h2>The countdown is on this page</h2>
<p>The Wire’s home page carries a live counter of the days left to accept. Do it today, while it is a two-minute task, instead of in the last week of January, when every creator on earth remembers at once. Then get back to the work that actually grows the channel — February’s other changes are already explained on this site, and unlike this one, they reward preparation measured in months.</p>
"""),
 dict(slug="shorts-creator-pool-how-the-45-percent-splits",
      title="The Shorts Creator Pool: How the 45% Actually Splits",
      category="earnings-maths",
      dek="“Creators keep 45% of Shorts revenue” is true and almost useless. 45% of what, decided by whom, in which country? YouTube’s own four-step model, worked through with its own example numbers.",
      source=SRC_SHORTS,
      body="""
<p>Ask how YouTube pays for Shorts and you will hear one number: 45%. It is a real number — it is in YouTube’s Shorts monetization policies — but on its own it explains nearly nothing, because it is 45% of an <em>allocation</em>, not 45% of the money advertisers spent near your video. Shorts has no per-view price. It has a pool, a split, and then your 45%. Here is the machinery, in the order YouTube itself describes it.</p>
<h2>Step 1: Pool the month’s Shorts Feed ad revenue</h2>
<p>Ads on Shorts do not run on your video; they run <em>between</em> videos in the Shorts Feed. So there is no “ad on your Short” to price. Instead, each month, the revenue from all those in-between ads is added together into one pot. That pot has two jobs: rewarding creators, and covering the cost of music licensing.</p>
<h2>Step 2: Calculate the Creator Pool</h2>
<p>From the pot, YouTube calculates the <strong>Creator Pool</strong> — the share of the money attributed to monetizing creators’ Shorts, based on engaged views and music usage across those Shorts. Music is where the first quiet deduction happens:</p>
<ul>
<li>A Short uploaded by a monetizing creator <strong>with no music</strong>: all of the revenue associated with it goes into the Creator Pool.</li>
<li>A Short <strong>with music</strong>: the revenue associated with its views is split between the Creator Pool and music partners, based on the number of tracks used.</li>
</ul>
<p>Read that again if you build on trending audio: the track is not free. Its cost comes out before your percentage is ever applied — and your 45% is calculated the same either way, on whatever your allocation turns out to be.</p>
<h2>Step 3: Allocate the pool, country by country</h2>
<p>The Creator Pool is then divided among monetizing creators according to each creator’s share of total engaged views from monetizing creators’ Shorts — <strong>in each country separately</strong>. This is the step that makes “what does 1 million Shorts views pay?” an unanswerable question without a geography attached. A million engaged views in a high-ad-spend country claim a slice of a rich pool; the same million in a low-spend country claim a slice of a thin one. The view counts are identical. The money is not.</p>
<h2>Step 4: Apply the 45%</h2>
<p>Only now does the famous number appear: monetizing creators keep <strong>45% of their allocated revenue</strong>, whether or not music was used. YouTube’s own worked example makes it concrete: if the allocation maths assigns $900 of pool revenue to a creator’s views in a country, the 45% share is applied to that $900, and the creator earns <strong>$405</strong>. Note what the example quietly teaches: the $900 was never “their ad money” — it was an allocation from a shared pool, and the 45% is the last step, not the first.</p>
<p>The same 45% rate applies to Shorts Premium revenue: YouTube pays 45% of the net Premium revenue allocated to monetizing creators for Shorts. And from February 2027 there is one addition — <strong>targeted Shorts ads</strong>: when an advertiser targets an ad to a small group of five or fewer channels, eligible creators earn a direct 45% of that specific ad’s net revenue, outside the pool logic.</p>
<h2>What is not in the pool</h2>
<p>Not every Short earns. Views from channels that are not monetizing partners do not generate pool allocations, and YouTube’s policy page lists exclusions — including views it counts as ineligible under its rules. From 1 February 2027, one more gate applies to the whole mechanism: you only participate in a month’s pool if your channel holds <strong>10 million qualified Shorts views in the last 90 days</strong> — the floor we plan around in <a href="/posts/under-10m-shorts-views-2027-plan/">this post</a>.</p>
<h2>The Wire desk view</h2>
<p>So when someone quotes you a Shorts “RPM”, understand what you are holding: the residue of a four-step division — total feed revenue, minus music’s share, divided by engaged views country by country, times 45%. Every step moves. That is why two channels with identical view counts post wildly different screenshots, and why this site will never print a single “Shorts pay rate” as fact. Estimate your own range with the <a href="https://yt-earnings.pages.dev/?ref=creator-money-wire" target="_blank" rel="noopener">YT Earnings calculator</a>, treat it as a range rather than a promise, and remember the only fixed number in the whole system is the last one: 45% of whatever the pool says you earned.</p>
"""),
 dict(slug="inauthentic-content-july-2025-what-gets-rejected",
      title="“Inauthentic Content” (July 2025): What Actually Gets Rejected",
      category="policy-changes",
      dek="On 15 July 2025 YouTube renamed “repetitious content” to “inauthentic content” — and a thousand panic videos were born. YouTube’s own words say it was a clarification, not a crackdown. What the policy actually refuses, and what it does not.",
      source=SRC_INAUTHENTIC,
      body="""
<p>On 15 July 2025, a line changed in YouTube’s channel monetization policies: the policy long called <strong>“repetitious content”</strong> was renamed <strong>“inauthentic content”</strong>. Within days, the rename had been reported as everything from a ban on AI videos to the end of faceless channels. YouTube saw the confusion coming and answered it in advance, in an official community post dated 10 July 2025. This post sticks to what YouTube actually said — because on this policy, the gap between the rumour and the text is where channels get hurt.</p>
<h2>What YouTube said changed</h2>
<p>In YouTube’s own words: “We’re not introducing a new YPP policy. This is a minor update to our long-standing ‘repetitious content’ guideline.” The update clarified that the policy includes content that is <strong>mass-produced or repetitive</strong> — “content viewers often consider spam” — and renamed the policy to say so. The underlying rule did not move: this content “has always been ineligible for monetization”, because YPP has always required content to be original and authentic. The guidelines, YouTube added, “apply regardless of how the content was made.”</p>
<p>That last sentence is the one to underline. The policy judges the output, not the tooling. A hand-edited channel can violate it; an AI-assisted channel can pass it.</p>
<h2>What actually gets rejected</h2>
<p>YouTube gave concrete examples of the “mass-produced” pattern the policy targets:</p>
<ul>
<li><strong>A channel that uploads narrated stories with only superficial differences between them</strong> — the same template, the same structure, names and details swapped.</li>
<li><strong>A channel that uploads slideshows that all have the same narration</strong> — one recording, endless cosmetic variation.</li>
</ul>
<p>The pattern to see is sameness at scale: content manufactured by changing the minimum possible input per video. Reviewers — and the policy — are looking at your channel as a body of work. Ten videos that are one video wearing ten hats is the textbook case. This is the rejection that lands on templated story channels, auto-generated slideshow farms and bulk “top 10” machines, and it lands at application review or later, whenever a human looks at the channel as a whole.</p>
<h2>What does not get rejected — despite the rumours</h2>
<ul>
<li><strong>AI-assisted content.</strong> “We welcome creators using AI tools to enhance their storytelling, and channels that use AI in their content remain eligible to monetize.” AI voice, AI images, AI help with scripts — none of it is banned. What is refused is mass-produced sameness, with or without AI.</li>
<li><strong>Reused content — under its own, unchanged policy.</strong> YouTube stated there were <strong>no changes to the reused content policies</strong> covering commentary, clips, compilations and reaction content. That material remains monetizable where you have added significant original commentary, modifications, or educational or entertainment value. Reused content (other people’s material, insufficiently transformed) and inauthentic content (your own material, mass-produced) are different policies refusing different things — most “I was rejected” stories that blur them are impossible to learn from.</li>
<li><strong>Faceless channels as such.</strong> No official YouTube page sets a separate rule for channels without a face on camera. The camera is not the test; originality is.</li>
</ul>
<h2>How to stay on the right side of it</h2>
<p>The practical test the Wire desk uses: watch five of your own videos back to back, the way a reviewer would. If the experience is one video five times — same structure, same narration pattern, interchangeable content — you are building the pattern this policy names, whatever tools you used. The fixes are editorial, not technical: vary the substance, not the wallpaper; put a recognisable point of view in the work; let each video contain something the previous one did not. Tools like CreatorFlow can help you draft hooks and structures — but a generator producing fifty near-identical scripts is the policy’s example, not its escape route. (Captions and editing polish from tools such as SubtitleFlow are presentation; they never were the issue.)</p>
<h2>The Wire desk view</h2>
<p>July 2025 changed a label, clarified a definition, and changed no outcomes for channels making genuinely varied work. The channels at risk were at risk on 14 July too, under the old name. If you take one sentence from this post, take YouTube’s: the policy is about content that is mass-produced or repetitive — and it applies regardless of how the content was made.</p>
"""),
 dict(slug="miss-the-31-january-2027-terms-deadline",
      title="Miss the 31 January 2027 Terms Deadline? Exactly What Happens",
      category="policy-changes",
      dek="YouTube’s own FAQ answers the panic question directly: you are not kicked out of YPP. What actually happens is narrower, dumber and entirely recoverable — but the paused weeks are not paid back. The module-by-module truth.",
      source=SRC_CHANGES,
      body="""
<p>Every deadline produces two kinds of content: instructions, and fear. Our <a href="/posts/accept-new-ypp-terms-by-31-january-2027/">step-by-step post</a> covers the instructions. This one covers the fear — because the question landing in every creator group right now is some version of “will I lose my channel if I don’t accept the new YPP terms by 31 January 2027?” YouTube anticipated the panic and answered it in a FAQ on the official changes page. Here is that answer, in full, with the parts most summaries leave out.</p>
<h2>The headline answer, in YouTube’s own words</h2>
<p>The FAQ question is blunt: “Am I going to get kicked out of the YouTube Partner Program if I don't sign the updated contracts?” The answer begins: <strong>“No.”</strong> If you do not accept the updated terms by 31 January 2027, you <strong>stop earning from the associated monetization features beginning 1 February 2027</strong>. To regain those features, you accept the updated terms in YouTube Studio. And, in the sentence that settles the status question: <strong>“Your decision to accept these terms does not impact your channel’s status in the YouTube Partner Program.”</strong></p>
<p>So the true shape of the penalty is this: not expulsion, not a strike, not a review, not a flag on the channel. A pause on money from the features covered by whichever terms you left unaccepted, lasting exactly as long as you leave them unaccepted.</p>
<h2>“Associated features” is doing real work in that sentence</h2>
<p>The updated terms are not one contract; they are modules, and YouTube is explicit that you can accept <strong>some or all</strong> of them. The consequence follows the same shape — it is per-module:</p>
<ul>
<li><strong>Watch Page Monetization Module not accepted</strong> — long-form ad and Premium revenue pauses.</li>
<li><strong>Shorts Monetization Module not accepted</strong> — Shorts ad revenue sharing and Shorts Premium revenue pause.</li>
<li><strong>Commerce Product Module not accepted</strong> — the fan funding features it covers stop earning. YouTube notes this module is a legal-consistency move (creators who enabled fan funding before 2023 may still be on the older Commerce Product Addendum): no eligibility thresholds, product behaviour or revenue share change with it — but the acceptance deadline is the same 31 January.</li>
</ul>
<p>The realistic failure mode is therefore not total. It is the channel that accepted the module it saw first, missed the second banner, and discovers in February that Shorts money stopped while long-form money did not — or the reverse. Partial acceptance produces a partial pause, and partial pauses are the ones that go unnoticed for weeks.</p>
<h2>What does not happen — the full reassurance list</h2>
<ul>
<li><strong>You are not removed from YPP.</strong> Status is unaffected, by YouTube’s own statement.</li>
<li><strong>Your videos are not retroactively demonetized.</strong> The pause is dated: earnings stop <em>beginning 1 February 2027</em>, from the features concerned. January’s earnings were earned under terms you had accepted.</li>
<li><strong>You do not re-qualify.</strong> Accepting late does not send you back through the entry thresholds — and those doubled thresholds (8,000 hours / 20 million Shorts views) apply to <em>new applicants</em>, not to partners restoring access. See <a href="/posts/ypp-bar-doubles-february-2027/">the full explainer</a>.</li>
<li><strong>There is no late fee, penalty window or second deadline.</strong> The fix is available the day you notice: open Studio, review, accept, submit.</li>
</ul>
<h2>The one real cost: the paused weeks are gone</h2>
<p>Read the official page closely and notice what it promises on recovery: you “regain access” to the monetization features. It does not promise back-payment for the gap. Earnings from a feature stop while its module is unaccepted, and the views your videos collected during those weeks were monetized under no accepted terms — YouTube’s text offers restoration of the tap, not repayment of what would have flowed through it. For a small channel, a forgotten February might cost a few dollars. For a channel whose Shorts do serious numbers, the same forgetfulness costs a month of pool payouts — and February 2027 is also the first month of the new Shorts earnings floor, which makes it an expensive month to be dark. The deadline is soft in every way except the money.</p>
<h2>MCN channels: who has to click</h2>
<p>YouTube’s FAQ splits this by management type. For <strong>Owned-and-Operated</strong> channels, the managing MCN must accept the updated terms by 31 January 2027. For <strong>affiliate</strong> channels, the MCN does not accept on your behalf — the channel itself must accept in its own YouTube Studio, module by module, or its earnings from those features stop on 1 February, restorable whenever it accepts later. If your channel sits inside a network and you have been assuming the network handles paperwork, this is the deadline to verify that assumption in writing.</p>
<h2>Do not confuse this with the activity test</h2>
<p>Two different February changes get merged in group chats. Missing the <em>terms</em> deadline pauses earnings and touches nothing else. Separately, from 1 February 2027 YouTube applies an updated definition of an <em>active</em> channel (1,000 watch hours in 365 days, or 1 million Shorts views in 90 days, or the upload minimums) — and even there, channels that drop below get an extended 90-day window to restore active status. Neither mechanism is an instant expulsion. The terms deadline is the only one with a January date on it, and it is also the only one fixed by five minutes in Studio.</p>
<h2>The Wire desk view</h2>
<p>This is the rare policy deadline where the punishment for missing it is precisely proportional to how long you keep missing it. Nothing breaks; money simply waits on the other side of a checkbox. Which means the correct response to this post is not worry — it is the two minutes the task takes, done today, verified in the Earn tab, per module, per channel. If you are reading this in February with earnings already paused: the same two minutes fix it, and the only thing you have lost is the gap. Accept, confirm the Earn tab is clean, and get back to the thresholds that actually judge you.</p>
"""),
 dict(slug="the-500-subscriber-myth-pakistan-fact-check",
      title="Fact Check: “500 Subscribers Unlocks Monetization” — Not in Pakistan",
      category="getting-paid",
      dek="The claim is everywhere in Pakistani creator groups, and it is half true — the 500-subscriber tier exists, just not here. A full fact check: where the claim comes from, the two official lists that settle it, and what the myth is costing the creators who believe it.",
      source=SRC_EXPANDED + " The February 2027 threshold changes and fan-funding position are from YouTube Help — “Changes to the YouTube Partner Program” (answer/12843009), also read 4 December 2026.",
      body="""
<p><strong>The claim:</strong> “You only need 500 subscribers to start earning on YouTube now. Memberships, Super Thanks, Shopping — it all opens at 500.” It arrives in Pakistani Facebook groups and WhatsApp chats weekly, usually with a screenshot from an Indian creator’s dashboard as proof. This Wire post exists because the claim is not a lie — it is something more dangerous: a true fact about other countries, repeated as a fact about Pakistan. Here is the full check, using only YouTube’s own pages.</p>
<h2>Where the claim comes from — the tier is real</h2>
<p>YouTube genuinely operates an <strong>expanded YouTube Partner Program</strong>: an earlier-access tier for eligible creators. Its requirements, from YouTube’s own help page, are <strong>500 subscribers</strong>, <strong>3 valid public uploads in the last 90 days</strong>, and either <strong>3,000 qualified watch hours in the last 12 months</strong> or <strong>3 million qualified Shorts views in the last 90 days</strong>. Meeting them unlocks fan funding — channel memberships, Super Chat, Super Stickers, Super Thanks — and YouTube Shopping features, ahead of full ad revenue. YouTube’s February 2027 changes page confirms these fan funding requirements are <em>not</em> changing. So far, the claim checks out. The problem is the sentence nobody adds.</p>
<h2>The sentence nobody adds: “in eligible countries”</h2>
<p>The expanded tier is a <strong>country rollout</strong>, not a global rule. YouTube publishes the list of countries where it is available on the expanded-YPP help page, and the page adds the line that decides everything for our readers: if you are not in one of the listed countries, “there are no changes to the YouTube Partner Program for you.” We read that list in full on 4 December 2026. India is on it. <strong>Pakistan is not.</strong> That is the entire fact check. Pakistan is on the <em>other</em> list — the countries where the standard Partner Program is available — so Pakistani creators can monetize fully. But the early door at 500 subscribers does not exist for a channel based in Pakistan, and no dashboard screenshot from Mumbai changes that. Our earlier post, <a href="/posts/pakistan-creators-no-500-subscriber-tier/">Pakistan Creators: There Is No 500-Subscriber Tier</a>, walks through what that means strategically; this post is the myth itself, taken apart.</p>
<h2>What a Pakistani channel actually faces</h2>
<ul>
<li><strong>One gate, not two.</strong> Your first YouTube income of any kind — ads, Premium, fan funding, Shopping — arrives at full YPP: 1,000 subscribers plus 4,000 qualified watch hours in 12 months or 10 million qualified Shorts views in 90 days, followed by a policy review.</li>
<li><strong>The gate is about to move.</strong> From 1 February 2027, new applicants need 8,000 hours or 20 million Shorts views instead. A Pakistani creator at 700 subscribers in December 2026 is not “300 away from earning” — they are racing a doubling deadline for the only door their country has. That is a materially different plan, and it is the plan the myth prevents people from making.</li>
<li><strong>Fan funding follows full partnership.</strong> Memberships and Supers are not an on-ramp here; they are part of the destination.</li>
</ul>
<h2>What the myth costs the people who believe it</h2>
<p><strong>Wrong targets.</strong> A creator who believes income starts at 500 subscribers builds a celebration, a content plan and sometimes spending around a milestone that pays nothing. The disappointment that follows is routinely misread as “YouTube doesn’t pay Pakistanis” — which is also false, and which pushes people off a platform where the real gate was within reach.</p>
<p><strong>Wrong pacing.</strong> December 2026 is the last full month under the current entry bar. Hours spent coasting towards a fictional 500-subscriber payday are hours not spent pushing watch time before <a href="/posts/ypp-bar-doubles-february-2027/">the bar doubles</a>. The myth is not just incorrect this month; it is expensive this month specifically.</p>
<p><strong>Scam surface.</strong> Every durable myth grows a market of fixes. For this one it is “country-change services”, VPN-and-fake-address setups, and offers to “unlock” the tier for a fee. YouTube’s eligibility follows where you actually are, and a channel caught faking its location risks the account itself — the worst possible trade for a feature that pays in Super Thanks. There is no setting, service or trick that legitimately moves a Pakistani channel onto a country list it is not on.</p>
<h2>What to do with the truth</h2>
<p><strong>Aim at the real gate, while it is at its lowest.</strong> One thousand subscribers and 4,000 hours, applied for in January 2027, beats the same channel applying in February under doubled thresholds. If you are close, the calendar is the strategy.</p>
<p><strong>Build the income that ignores country lists.</strong> Brand deals, UGC for local businesses, affiliate links, services to your audience — none of these check which YPP tier your country has, and in Pakistan’s RPM reality they frequently out-earn AdSense long after it switches on. Price them properly with <a href="https://pricemydeal.pages.dev/?ref=creator-money-wire" target="_blank" rel="noopener">PriceMyDeal</a> rather than taking the first DM offer.</p>
<p><strong>Keep one bookmark.</strong> Country lists change in waves, and the expanded tier has grown before. The only page that will tell you the day Pakistan joins it is YouTube’s expanded-YPP help page — and the day it does, this Wire will report it, dated, like everything else here. Until then: if a post tells you 500 subscribers unlocks earning, ask it one question — <em>in which country?</em></p>
<h2>The Wire desk verdict</h2>
<p><strong>Claim: misleading.</strong> The 500-subscriber tier exists; the requirements quoted for it are accurate; and for a creator in Pakistan it does not exist at all. Two of those three sentences travel together in every group post. Insist on the third.</p>
"""),
]

POST = {p["slug"]: p for p in POSTS}

# ---------------------------------------------------------------- templates
# --- 11 Dec 2026 review: SEO titles (<=60) + description range guard ---
SEO_TITLES_11DEC = {'/': 'Creator Money Wire — YouTube Pay & Policy Changes', '/about/': 'About Creator Money Wire — Sources and Rules', '/ypp-change-log/': 'YPP Change Log — Dated YouTube Policy Changes', '/ypp-checker/': 'YPP Eligibility Checker: Now vs 1 Feb 2027', '/posts/accept-new-ypp-terms-by-31-january-2027/': 'Accept New YPP Terms by 31 January 2027', '/posts/adsense-pakistan-payment-thresholds-and-holds/': 'AdSense Pakistan: Thresholds, Holds, Timeline', '/posts/inauthentic-content-july-2025-what-gets-rejected/': 'Inauthentic Content (July 2025): What Is Rejected', '/posts/miss-the-31-january-2027-terms-deadline/': 'Miss the 31 Jan 2027 YPP Terms Deadline?', '/posts/pakistan-creators-no-500-subscriber-tier/': 'Pakistan Creators: No 500-Subscriber YPP Tier', '/posts/shorts-creator-pool-how-the-45-percent-splits/': 'Shorts Creator Pool: How the 45% Splits', '/posts/the-3-uploads-in-90-days-rule-explained/': 'The 3 Uploads in 90 Days YPP Rule Explained', '/posts/the-500-subscriber-myth-pakistan-fact-check/': '500 Subscribers Myth in Pakistan: Fact Check', '/posts/under-10m-shorts-views-2027-plan/': 'Under 10M Shorts Views? Your 2027 Plan', '/posts/ypp-bar-doubles-february-2027/': '1 Feb 2027: The YPP Bar Doubles, Explained'}
SEO_DESCS_11DEC = {}
SEO_PAD_11DEC = " Sourced from YouTube's own help pages, with the checked-on date printed here."
def _seo_fix_11dec(title, desc, path):
    title = SEO_TITLES_11DEC.get(path, title)
    desc = SEO_DESCS_11DEC.get(path, desc)
    desc = desc.strip()
    if desc.endswith("..."):  # pre-truncated excerpt: drop partial last word, pad loop completes it
        desc = desc[:-3].rsplit(" ", 1)[0].rstrip(" ,;:\u2014-") + "."
    desc = desc.replace("...", ".")
    _dangle = {"a","an","the","and","or","to","of","for","with","from","in","on","at","by","is","was","are","were","be","it","its","your","you"}
    while desc.rstrip(".").rsplit(" ",1)[-1].lower() in _dangle or desc.rstrip(".").endswith(("’s","'s")):
        desc = desc.rstrip(".").rsplit(" ",1)[0].rstrip(" ,;:\u2014-") + "."
    if len(desc) > 160:
        cut = desc[:158]
        desc = cut[:cut.rfind(" ")].rstrip(" ,;:") + "."
    desc = desc.rstrip(".") + "."
    for _extra in (SEO_PAD_11DEC, " Checked and dated on the page.",
                   " Sources are linked on the page.", " Updated by the Wire desk.",
                   " Dated and sourced.", " Dated."):
        if len(desc) >= 140:
            break
        if len(desc) + len(_extra) <= 160:  # never truncate a pad mid-sentence
            desc = desc + _extra
    return title, desc

# --- 11 Dec 2026 SEO/query pass: BreadcrumbList schema (matches visible Home crumb) ---
def _crumb_schema(path, title):
    if path == "/":
        return ""
    name = title.split(" | ")[0].split(" \u2014 ")[0].strip()
    if path.startswith("/category/"):
        slug = path.strip("/").split("/")[-1]
        name = {"uae": "UAE"}.get(slug, slug.replace("-", " ").title())
    data = {"@context": "https://schema.org", "@type": "BreadcrumbList",
            "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "Home", "item": BASE + "/"},
                {"@type": "ListItem", "position": 2, "name": name, "item": BASE + path}]}
    return '<script type="application/ld+json">' + json.dumps(data) + '</script>\n'

def head(title, desc, path, extra="", og_type="website", noindex=False):
    title, desc = _seo_fix_11dec(title, desc, path)
    if path == "/saved/": noindex = True  # personal list, no search value
    robots = "noindex, follow" if noindex else "index, follow"
    canon = "" if noindex else f'<link rel="canonical" href="{BASE}{path}">'
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="robots" content="{robots}">
<meta name="google-site-verification" content="4cG-Xgdo_r61ClE7yeh8MrbAPYSqcxFUXi9z2Y-alfo">
<meta name="msvalidate.01" content="1E87C6B7FD19545AFC1FB12AB9DDC39A">
<script async src="https://www.googletagmanager.com/gtag/js?id=G-PFV7QQ3KM8"></script>
<script>
window.dataLayer = window.dataLayer || [];
function gtag(){{dataLayer.push(arguments);}}
gtag('js', new Date());
gtag('config', 'G-PFV7QQ3KM8');
</script>
{canon}
<meta property="og:site_name" content="Creator Money Wire">
<meta property="og:type" content="{og_type}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{BASE}{path}">
<meta property="og:image" content="{BASE}/og-image.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Creator Money Wire">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{title}">
<meta name="twitter:description" content="{desc}">
<meta name="twitter:image" content="{BASE}/og-image.png">
<meta name="theme-color" content="{ACCENT}">
<link rel="icon" href="/favicon.ico" sizes="48x48">
<link rel="icon" type="image/png" sizes="48x48" href="/favicon-48.png">
<link rel="icon" type="image/png" sizes="192x192" href="/icon-192.png">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@400;500;700&family=Nunito:wght@700;800;900&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/css/style.css?v=rounded18">
{_crumb_schema(path, title) if not noindex else ""}<script type="application/ld+json">{{"@context":"https://schema.org","@type":"WebSite","name":"Creator Money Wire","url":"https://creator-money-wire.pages.dev/","publisher":{{"@type":"Organization","name":"Creator Money Wire","logo":{{"@type":"ImageObject","url":"https://creator-money-wire.pages.dev/logo.png"}}}}}}</script>\n{extra}</head>
"""

def header(current):
    links = "".join(
        f'<a href="{u}"{" aria-current=\"page\"" if u == current else ""}>{t}</a>' for u, t in NAV)
    return f"""<body>
<header class="site-header">
  <div class="wrap header-in">
    <a class="logo" href="/"><span class="logo-mark">{LOGO}</span>Creator Money Wire</a>
    <nav class="main-nav" aria-label="Main">{links}</nav>
  </div>
</header>
"""

def tools_section():
    cards = "".join(
        f'<a class="sister-card" style="--sc:{c}" href="{u}">'
        f'<span class="sister-mark">{m}</span><span class="sister-body"><strong>{n}</strong>'
        f'<span>{d}</span></span><span class="sister-go">Open →</span></a>'
        for n, m, c, u, d in TOOLS)
    return f"""<section class="sisters wrap">
  <h2>Related sites</h2>
  <div class="sister-grid">{cards}</div>
</section>
"""

# ---------------------------------------------------------------- fleet directory
# "All our websites" — the complete live fleet (WebMint hub list, 5 Dec 2026).
# The site itself is excluded from its own directory (matched on BASE).
DIRECTORY = [
    ("Study & Scholarships", [
        ("ScholarPath", "https://web.scholarpath.workers.dev", "Scholarships for Pakistani students"),
        ("Scholarship Deadline Wire", "https://scholarship-deadline-wire.pages.dev", "Verified scholarship deadlines, dated"),
        ("Meritwala", "https://meritwala.pages.dev", "MDCAT merit calculator"),
        ("GradeHisab", "https://gradehisab.pages.dev", "GPA & CGPA calculator"),
        ("Typing Test Hub", "https://typingtesthub.pages.dev", "Typing speed test & courses"),
        ("FundsProof", "https://fundsproof.pages.dev", "Proof-of-funds calculator for visas"),
    ]),
    ("Travel & Visas", [
        ("ETA Atlas", "https://eta-atlas.pages.dev", "ETA, ESTA & ETIAS checker"),
        ("Arrival Atlas", "https://arrival-atlas.pages.dev", "Digital arrival forms guide"),
        ("Travel Rules Wire", "https://travel-rules-wire.pages.dev", "Travel rules, dated changes"),
        ("Descent Atlas", "https://citizenship-atlas.pages.dev", "Citizenship by descent checker"),
        ("Work-Abroad Finder", "https://work-abroad-finder.pages.dev", "Work abroad by passport & age"),
        ("UAE Fines Hub", "https://uae-fines-hub.pages.dev", "UAE fines & overstay costs"),
        ("Gulf Settlement Wire", "https://gulf-settlement-wire.pages.dev", "Gulf gratuity & settlement rights"),
        ("PaperChain", "https://paperchain.pages.dev", "Apostille & attestation chain builder"),
        ("CanIPackIt", "https://canipackit.pages.dev", "Food & customs packing checker"),
        ("Family Rights Atlas", "https://family-rights-atlas.pages.dev", "Spouse & dependant rights abroad"),
        ("CertRoute", "https://certroute.pages.dev", "Vaccine certificate checker"),
    ]),
    ("Creator Tools", [
        ("CreatorFlow", "https://creatorsflow-ai.pages.dev", "Free tools for YouTubers"),
        ("SubtitleFlow", "https://subtitleflow-ai.pages.dev", "Subtitle tools & converters"),
        ("Creator Money Wire", "https://creator-money-wire.pages.dev", "YouTube pay & policy news"),
        ("YT Earnings", "https://yt-earnings.pages.dev", "YouTube money calculator"),
        ("PriceMyDeal", "https://pricemydeal.pages.dev", "Brand-deal price calculator"),
        ("CutMint", "https://cutmint.pages.dev", "Auto video editor in your browser"),
        ("SoundMint", "https://soundmint-b7t.pages.dev", "Beat maker & voice studio"),
        ("ToonMint", "https://toonmint.pages.dev", "Cartoon & animation maker"),
        ("PhotoMint", "https://photomint.pages.dev", "Photo editor & ID photos"),
        ("GuestMint", "https://guestmint.pages.dev", "Record podcast guests remotely"),
        ("ClipMint", "https://clipmint-580.pages.dev", "Shorts clipping & captions service"),
    ]),
    ("Money & Pakistan Tools", [
        ("PakCalc", "https://pakcalc.pages.dev", "Pakistan income tax calculator"),
        ("BijliHisab", "https://bijlihisab.pages.dev", "Electricity bill calculator"),
        ("PhoneHisab", "https://phonehisab.pages.dev", "Mobile PTA tax calculator"),
    ]),
    ("Everyday Tools", [
        ("Data File Workbench", "https://datafileworkbench.pages.dev", "Convert & clean data files"),
        ("PDF Tools Hub", "https://pdftoolshub.pages.dev", "PDF tools in your browser"),
        ("Image Tools Hub", "https://imagetoolshub-38j.pages.dev", "Image tools in your browser"),
        ("Text Tools Hub", "https://texttoolshub.pages.dev", "Word counter & text tools"),
        ("DraftMint", "https://draftmint.pages.dev", "Writing tools & word finder"),
        ("Datemint", "https://datemint.pages.dev", "Age & date calculators"),
        ("Qraftly", "https://qraftly.pages.dev", "QR code maker"),
        ("PehchanPhoto", "https://pehchanphoto.pages.dev", "ID photo maker"),
    ]),
    ("Fun & Entertainment", [
        ("Playpocket", "https://playpocket.pages.dev", "200 free browser games"),
        ("Dreamland", "https://dreamlandhd.pages.dev", "Free legal movies & anime"),
        ("Dreamland Audio", "https://dreamland-audio.pages.dev", "Free audiobooks read aloud"),
        ("AniMint", "https://animint.pages.dev", "Anime charts, seasons & manga"),
        ("Anime Watch-Order Wire", "https://anime-watch-order-wire.pages.dev", "Anime watch orders & filler skips"),
        ("Whirlpop", "https://whirlpop.pages.dev", "Spin wheel & name picker"),
        ("PartyMint", "https://partymint.pages.dev", "Multiplayer party games on phones"),
    ]),
    ("Hub", [
        ("WebMint", "https://webmintpk.pages.dev", "All our sites in one hub"),
    ]),
]

def directory_section():
    groups = ""
    for cluster, sites in DIRECTORY:
        items = "".join(
            f'<li><a href="{u}">{n}</a> \u2014 {d}</li>'
            for n, u, d in sites if u != BASE)
        if items:
            groups += f'<div class="dir-group"><h3>{cluster}</h3><ul class="dir-list">{items}</ul></div>'
    return f"""<section class="fleet-directory wrap" id="all-our-websites">
  <h2>All our websites</h2>
  <p class="dir-intro">One small fleet of free sites \u2014 study, travel, creator and everyday tools, plus games and legal entertainment. Every site is free to use.</p>
  <div class="dir-grid">{groups}</div>
</section>
"""


CLOSING_BAND = """<section class="closing-band"><div class="wrap">
  <p class="eyebrow on-deep">Creator Money Wire</p>
  <h2>What YouTube actually pays. And what just changed.</h2>
  <p>Every number on this Wire traces to an official YouTube source, named on the page, and every post carries the date its facts were checked. Check your own channel against the current rules before the next change lands.</p>
  <a class="closing-cta" href="/ypp-checker/">Run the eligibility checker</a>
  <p class="fine">YouTube\u2019s rules change often \u2014 always confirm on the official help pages linked in each post\u2019s source box. Not financial advice.</p>
</div></section>
"""

def footer():
    return f"""<div class="ad-slot" data-slot="native"></div>
<div class="ad-slot" data-slot="page-bottom"></div>
{tools_section()}
""" + '<div class="ad-slot leader-slot" data-slot="page-top"></div>\n' + CLOSING_BAND + f"""
<footer class="site-footer">
  <div class="wrap foot-in">
    <p><strong>Creator Money Wire</strong> — what YouTube actually pays, and what just changed. Written by the Wire desk from YouTube’s own help and announcement pages. No fake earnings claims, no borrowed screenshots: every number here traces to an official source, named on the page.</p>
    <p class="foot-links"><a href="/">Home</a> · <a href="/category/policy-changes/">Policy Changes</a> · <a href="/category/earnings-maths/">Earnings Maths</a> · <a href="/category/getting-paid/">Getting Paid</a> · <a href="/ypp-checker/">Eligibility Checker</a> · <a href="/ypp-change-log/">Change Log</a> · <a href="/about/">About</a> · <a href="/privacy/">Privacy</a> · <a href="/#all-our-websites">All our websites</a></p>
    <p class="foot-note">Facts checked on {CHECKED}. YouTube’s rules change often — always confirm on the official help pages linked in each post’s source box. Not financial advice.</p>
  </div>
</footer>
<script src="/assets/js/main.js" defer></script>
<script src="/assets/js/ads.js?v=20261216b7" defer></script>
<script src="/assets/js/saved.js" defer></script>
</body>
</html>
"""

def blog_schema():
    data = {"@context": "https://schema.org", "@type": "Blog",
            "name": "Creator Money Wire",
            "description": "What YouTube actually pays and what just changed — dated policy-change and RPM-reality reporting for small creators.",
            "url": BASE + "/",
            "publisher": {"@type": "Organization", "name": "Creator Money Wire", "url": BASE + "/"}}
    return f'<script type="application/ld+json">{json.dumps(data)}</script>\n'

def website_schema():
    data = {"@context": "https://schema.org", "@type": "WebSite",
            "name": "Creator Money Wire",
            "description": "What YouTube actually pays and what just changed \u2014 dated policy-change and RPM-reality reporting for small creators.",
            "url": BASE + "/",
            "publisher": {"@type": "Organization", "name": "Creator Money Wire", "url": BASE + "/"}}
    return f'<script type="application/ld+json">{json.dumps(data)}</script>\n'

def article_schema(p):
    data = {"@context": "https://schema.org", "@type": "Article", "image": BASE + "/og-image.png", "inLanguage": "en",
            "headline": p["title"], "description": p["dek"],
            "datePublished": p.get("date", PUBDATE), "dateModified": p.get("date", PUBDATE),
            "author": {"@type": "Organization", "name": "Creator Money Wire — the Wire desk", "url": BASE + "/about/"},
            "publisher": {"@type": "Organization", "name": "Creator Money Wire", "url": BASE + "/"},
            "mainEntityOfPage": BASE + f'/posts/{p["slug"]}/',
            "articleSection": CATEGORIES[p["category"]]}
    return f'<script type="application/ld+json">{json.dumps(data)}</script>\n'

def save_button(p):
    title = p["title"].replace(chr(34), "&quot;")
    return (f'<button type="button" class="save-btn" data-save-slug="{p["slug"]}" '
            f'data-save-title="{title}" data-save-url="/posts/{p["slug"]}/" '
            f'data-save-category="{CATEGORIES[p["category"]]}" aria-pressed="false">Save</button>')

def post_card(p):
    return (f'<div class="post-card" data-search="{(p["title"] + " " + p["dek"]).lower().replace(chr(34), "&quot;")}">'
            f'<a class="post-link" href="/posts/{p["slug"]}/">'
            f'<span class="post-cat">{CATEGORIES[p["category"]]}</span>'
            f'<span class="post-title">{p["title"]}</span>'
            f'<span class="post-dek">{p["dek"]}</span>'
            f'<span class="post-meta">{p.get("date_human", PUBDATE_HUMAN)} · Checked {CHECKED}</span></a>'
            f'{save_button(p)}</div>')

def cards_with_ad(posts):
    """Post cards with one in-content ad slot placed after the first 3 cards."""
    cards = [post_card(p) for p in posts]
    if len(cards) > 3:
        cards.insert(3, '<div class="ad-slot" data-slot="in-content"></div>')
    return "".join(cards)

def inject_incontent(body):
    """Insert the in-content ad slot after roughly the 2nd content block (paragraph)."""
    parts = body.split("</p>", 2)
    if len(parts) < 3:
        return body
    return parts[0] + "</p>" + parts[1] + '</p><div class="ad-slot" data-slot="in-content"></div>' + parts[2]

def _linkify_sources(s):
    import re as _re
    s = _re.sub(r"support\.google\.com/(youtube|adsense)/(answer|thread)/(\d+)",
                r'<a href="https://support.google.com/\1/\2/\3" target="_blank" rel="noopener">support.google.com/\1/\2/\3</a>', s)
    s = _re.sub(r"\(answer/(\d+)\)",
                r'(<a href="https://support.google.com/youtube/answer/\1" target="_blank" rel="noopener">answer/\1</a>)', s)
    return s

def source_box(p):
    return (f'<aside class="source-box"><h2>Sources</h2><p>{_linkify_sources(p["source"])}</p>'             f'<p class="checked-line">Checked on {CHECKED} by the Wire desk. If YouTube has updated a page since, the official page wins — tell us and we will correct the post.</p></aside>')

# ---------------------------------------------------------------- pages
def page_home():
    cards = cards_with_ad(POSTS)
    title = "Creator Money Wire — What YouTube Actually Pays, and What Just Changed"
    desc = "Dated YouTube policy changes and honest earnings maths for small creators: the 2027 YPP doubling, the 10M Shorts floor, the Creator Pool split — sourced from YouTube’s own pages."
    if len(desc) > 160: desc = desc[:157] + "..."
    body = f"""{header("/")}
<main>
<section class="hero">
  <div class="wrap">
    <p class="hero-kicker">The Wire desk · Policy changes &amp; earnings maths · No fake earnings claims, ever</p>
    <h1>What YouTube actually pays. <span class="hl">And what just changed.</span></h1>
    <p class="lede">YouTube is rewriting the money rules for small creators — a doubled entry bar, a rolling Shorts earnings floor, new terms with a hard deadline. Creator Money Wire reads YouTube’s official help and announcement pages so you don’t have to, dates everything, and shows its sources. Written for creators in Pakistan, India and the global South, where the RPM maths is hardest and the rumours are loudest.</p>
    <p class="hero-free">{len(POSTS)} in-depth posts · free to read · no sign-up</p>
  </div>
  <div class="wrap countdown" aria-label="Deadline countdown">
    <p class="cd-label">Days left to accept the new YPP terms — deadline 31 January 2027</p>
    <p class="cd-numbers"><span id="cd-days">—</span> days · <span id="cd-hours">—</span> hrs · <span id="cd-mins">—</span> min · <span id="cd-secs">—</span> sec</p>
    <p class="cd-note">Existing partners: accept in YouTube Studio or earnings from the affected features pause on 1 February 2027. <a href="/posts/accept-new-ypp-terms-by-31-january-2027/">Step by step →</a></p>
  </div>
</section>
<section class="wrap">
  <p class="eyebrow">Latest posts</p>
  <h2>Latest from the Wire</h2>
  <label class="search-label">Search posts
    <input type="search" id="post-search" placeholder="Try “Shorts”, “Pakistan”, “terms”…" autocomplete="off"></label>
  <div class="post-grid" id="post-grid">{cards}</div>
  <p class="muted" id="search-empty" hidden>No post matches that search yet. Try a shorter word.</p>
</section>
<section class="band-tint"><div class="wrap">
  <p class="eyebrow">Key dates</p>
  <h2>The three deadlines that run 2027</h2>
  <div class="steps-grid">
    <div class="step"><span class="step-n">31 Jan</span><h3>Accept the new terms</h3><p>Every existing partner reviews and accepts the updated YPP modules in YouTube Studio — or earnings from the affected features pause. <a href="/posts/accept-new-ypp-terms-by-31-january-2027/">The clicks →</a></p></div>
    <div class="step"><span class="step-n">1 Feb</span><h3>The bar doubles</h3><p>New applicants need 1,000 subscribers plus 8,000 watch hours or 20 million Shorts views. Existing partners keep their status. <a href="/posts/ypp-bar-doubles-february-2027/">The explainer →</a></p></div>
    <div class="step"><span class="step-n">90 days</span><h3>The Shorts floor rolls</h3><p>Shorts pay from the Creator Pool only in months where you hold 10 million qualified Shorts views across the last 90 days. <a href="/posts/under-10m-shorts-views-2027-plan/">The plan →</a></p></div>
  </div>
</div></section>
<section class="wrap">
  <p class="eyebrow">Tools</p>
  <h2>Check yourself against the rules</h2>
  <div class="steps-grid">
    <div class="step"><span class="step-n">Tool</span><h3>Am I still eligible?</h3><p>Enter your subscribers, watch hours and Shorts views and see your verdict under today’s YPP rules <em>and</em> under the 1 February 2027 rules — including the Shorts earnings floor for existing partners. <a href="/ypp-checker/">Run the checker →</a></p></div>
    <div class="step"><span class="step-n">Log</span><h3>Every change, dated</h3><p>The YPP change log: every verified policy change that touches creator money, on one timeline — from the July 2025 inauthentic-content rename to the February 2027 bar. <a href="/ypp-change-log/">Read the change log →</a></p></div>
    <div class="step"><span class="step-n">Maths</span><h3>Do views before monetization get paid?</h3><p>No back-pay, ever — run your own view count through the checker and see what the same views earn after you join. <a href="/do-views-before-monetization-get-paid/">Run the numbers →</a></p></div>
  </div>
</section>
<section class="wrap">
  <p class="eyebrow">How it works</p>
  <h2>How the Wire works</h2>
  <ul class="notes">
    <li><strong>Official sources only.</strong> Every post ends with a source box naming the YouTube help or announcement page behind its facts.</li>
    <li><strong>Dated, always.</strong> Every post carries the date its facts were checked. Policy moves; our pages say when they last looked.</li>
    <li><strong>No earnings theatre.</strong> No dashboard screenshots, no “I made $X” claims, no invented RPM rate cards. Where YouTube publishes no number, we say so.</li>
    <li><strong>One beat, covered fully.</strong> The Wire currently covers YouTube money only — other platforms’ pay rules are not covered yet.</li>
  </ul>
</section>
{qa10_home()}</main>
{directory_section()}
{footer()}
"""
    extra = blog_schema() + website_schema() + _faq_schema(HOME_FAQ) + '<script src="/assets/js/home.js" defer></script>\n'
    return head(title, desc, "/", extra) + body

def page_post(p):
    _same = [o for o in POSTS if o["slug"] != p["slug"] and o["category"] == p["category"]]
    _rest = [o for o in POSTS if o["slug"] != p["slug"] and o["category"] != p["category"]]
    _i = [o["slug"] for o in POSTS].index(p["slug"])
    _fill = (_rest[_i % len(_rest):] + _rest) if _rest else []
    others = "".join(post_card(o) for o in (_same + _fill)[:3])
    title = f'{p["title"]} | Creator Money Wire'
    desc = p["dek"]
    if len(desc) > 160: desc = desc[:157] + "..."
    body = f"""{header("")}
<main>
<article class="wrap post">
  <p class="crumb"><a href="/">Home</a> / <a href="/category/{p['category']}/">{CATEGORIES[p['category']]}</a></p>
  <h1>{p["title"]}</h1>
  <p class="lede">{p["dek"]}</p>
  <p class="post-meta">By the Wire desk · Published {p.get("date_human", PUBDATE_HUMAN)} · Checked on {CHECKED}</p>
  <p class="post-actions">{save_button(p)}</p>
  <div class="post-body">{inject_incontent(p["body"])}</div>
  {source_box(p)}
</article>
<section class="wrap">
  <h2>More from the Wire</h2>
  <div class="post-grid">{others}</div>
</section>
</main>
{footer()}
"""
    return head(title, desc, f'/posts/{p["slug"]}/', article_schema(p), og_type="article") + body

def page_category(slug):
    name = CATEGORIES[slug]
    posts = [p for p in POSTS if p["category"] == slug]
    cards = cards_with_ad(posts)
    descs = {
        "policy-changes": "Every dated YouTube policy change that touches creator money — announced, quoted from the official page, and checked on a stated date.",
        "earnings-maths": "How the money is actually divided: pools, splits, floors and the arithmetic behind the numbers in your dashboard.",
        "getting-paid": "The practical side of getting paid — eligibility by country, thresholds, and the income routes that do not wait for AdSense.",
    }
    title = f"{name} — Creator Money Wire"
    desc = descs[slug]
    body = f"""{header(f"/category/{slug}/")}
<main>
<section class="wrap page-head">
  <p class="crumb"><a href="/">Home</a> / {name}</p>
  <h1>{name}</h1>
  <p class="lede">{descs[slug]}</p>
</section>
<section class="wrap">
  <div class="post-grid">{cards}</div>
</section>
</main>
{footer()}
"""
    return head(title, desc, f"/category/{slug}/", blog_schema()) + body

FAQS = [
    ("What do I need to join the YouTube Partner Program for ad revenue right now?",
     "Until 31 January 2027: 1,000 subscribers plus either 4,000 qualified public watch hours in the last 12 months or 10 million qualified Shorts views in the last 90 days, followed by a policy review."),
    ("What changes on 1 February 2027?",
     "For new applicants, the viewing thresholds double: 1,000 subscribers plus either 8,000 qualified watch hours in the last 365 days or 20 million qualified Shorts views in the last 90 days. The subscriber requirement does not change."),
    ("I am already a partner. Do I have to re-qualify under the new thresholds?",
     "No. YouTube states that creators already earning ad and Premium revenue keep their place. Existing partners do not re-qualify against 8,000 hours or 20 million Shorts views — but they must accept the updated terms in YouTube Studio by 31 January 2027."),
    ("What is the Shorts earnings floor from February 2027?",
     "From 1 February 2027, a channel earns from the Shorts Creator Pool and Shorts Premium revenue only in months where it holds at least 10 million qualified Shorts views in the last 90 days. Falling under the floor pauses Shorts pool earnings; it does not remove you from YPP and does not touch long-form revenue."),
    ("Can a creator in Pakistan join YPP at 500 subscribers?",
     "No. The 500-subscriber expanded tier (fan funding and Shopping) is a country rollout, and Pakistan is not on YouTube’s published list of countries where it is available, as checked on 5 December 2026. A Pakistani channel’s first door is full YPP."),
    ("What happens if I miss the 31 January 2027 terms deadline?",
     "You are not removed from YPP and your status is unaffected. Earnings from the features covered by any terms module you have not accepted pause from 1 February 2027 and restart when you accept in YouTube Studio. The paused period is not back-paid."),
]

def faq_schema():
    data = {"@context": "https://schema.org", "@type": "FAQPage",
            "mainEntity": [{"@type": "Question", "name": q,
                            "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQS]}
    return f'<script type="application/ld+json">{json.dumps(data)}</script>\n'

def faq_block():
    items = "".join(f'<div class="faq-item"><h3>{q}</h3><p>{a}</p></div>' for q, a in FAQS)
    return f'<section class="wrap"><h2>Eligibility questions, answered from the official pages</h2>{items}</section>'

def page_checker():
    title = "Am I Still Eligible? — YPP Checker (Current Rules vs 1 February 2027) | Creator Money Wire"
    desc = "Enter your subscribers, watch hours and Shorts views: see your YPP verdict under today’s rules and under the 1 February 2027 rules. Runs in your browser."
    if len(desc) > 160: desc = desc[:157] + "..."
    body = f"""{header("/ypp-checker/")}
<main>
<section class="wrap page-head">
  <p class="crumb"><a href="/">Home</a> / Eligibility Checker</p>
  <h1>Am I still eligible?</h1>
  <p class="lede">Enter your channel’s numbers once and get two verdicts: where you stand under the YPP rules in force today, and where you will stand on <strong>1 February 2027</strong>, when the entry bar doubles for new applicants and the Shorts earnings floor starts. Everything runs in your browser — no numbers are stored or sent anywhere.</p>
</section>
<section class="wrap">
  <form class="checker" id="ypp-form">
    <label>Your status
      <select id="ck-status">
        <option value="none">Not in YPP yet</option>
        <option value="partner">Already a partner (ad &amp; Premium revenue)</option>
      </select></label>
    <label>Subscribers
      <input type="number" id="ck-subs" min="0" step="1" value="0"></label>
    <label>Qualified public watch hours (last 12 months)
      <input type="number" id="ck-hours" min="0" step="1" value="0"></label>
    <label>Qualified Shorts views (last 90 days)
      <input type="number" id="ck-shorts" min="0" step="1" value="0"></label>
    <label>Valid public uploads (last 90 days) — for the 500-subscriber tier check
      <input type="number" id="ck-uploads" min="0" step="1" value="0"></label>
    <button type="submit" class="ck-btn">Check my eligibility</button>
  </form>
  <div id="ck-results" aria-live="polite"></div>
  <p class="muted">Thresholds from YouTube Help — “Changes to the YouTube Partner Program” (answer/12843009) and “Overview of the expanded YouTube Partner Program” (answer/13429240), checked on {CHECKED}. Meeting the numbers earns a policy review, not a guarantee of acceptance. The 500-subscriber tier exists only in countries on YouTube’s published list — Pakistan is not on it.</p>
</section>
{faq_block()}
</main>
{footer()}
"""
    extra = faq_schema() + '<script src="/assets/js/checker.js" defer></script>\n'
    return head(title, desc, "/ypp-checker/", extra) + body

CHANGELOG = [
    ("15 July 2025", "“Repetitious content” becomes “inauthentic content”",
     "YouTube renames its long-standing repetitious-content guideline to “inauthentic content” and clarifies that it covers mass-produced or repetitive content. YouTube states it is a clarification, not a new policy, and that reused-content rules do not change.",
     "/posts/inauthentic-content-july-2025-what-gets-rejected/"),
    ("10 August 2026", "YouTube announces the February 2027 changes",
     "YouTube announces that from 1 February 2027 the YPP entry bar for ad and Premium revenue doubles for new applicants, a rolling Shorts earnings floor begins, the channel activity test is updated, and every partner must accept updated terms by 31 January 2027.",
     "/posts/ypp-bar-doubles-february-2027/"),
    ("31 January 2027", "Deadline: accept the updated YPP terms — upcoming",
     "Every existing partner must review and accept the updated monetization modules in YouTube Studio by this date. Missing it pauses earnings from the affected features from 1 February; status in YPP is not affected and there is no back-pay for the gap.",
     "/posts/miss-the-31-january-2027-terms-deadline/"),
    ("1 February 2027", "The new bar takes effect — upcoming",
     "New applicants need 1,000 subscribers plus 8,000 qualified watch hours in 365 days or 20 million qualified Shorts views in 90 days. Existing partners keep their status. Shorts Creator Pool and Shorts Premium earnings require 10 million qualified Shorts views in the last 90 days, every month. Targeted Shorts ads (advertiser targets five or fewer channels) pay a direct 45% share.",
     "/posts/under-10m-shorts-views-2027-plan/"),
]

def page_changelog():
    title = "YPP Change Log — Every Verified YouTube Policy Change, Dated | Creator Money Wire"
    desc = "A dated timeline of every verified YouTube Partner Program change that touches creator money: Jul 2025 rename, Aug 2026 announcement, Jan–Feb 2027 deadlines."
    if len(desc) > 160: desc = desc[:157] + "..."
    entries = "".join(
        f'<div class="tl-item"><span class="tl-date">{d}</span><div class="tl-body"><h3>{t}</h3><p>{x}</p><p><a href="{u}">The Wire post →</a></p></div></div>'
        for d, t, x, u in CHANGELOG)
    body = f"""{header("/ypp-change-log/")}
<main>
<section class="wrap page-head">
  <p class="crumb"><a href="/">Home</a> / Change Log</p>
  <h1>The YPP change log</h1>
  <p class="lede">Every verified change to the YouTube Partner Program that touches creator money, in date order — announced, in force, and still to come. Each entry links to the Wire post that works through it, and every fact traces to the official YouTube page named in that post’s source box. Entries marked “upcoming” are announced changes with a future effective date.</p>
</section>
<section class="wrap">
  <div class="timeline">{entries}</div>
  <aside class="source-box"><h2>Sources</h2><p>YouTube Help — “Changes to the YouTube Partner Program” (support.google.com/youtube/answer/12843009), YouTube’s announcement of 10 August 2026, YouTube Help — Shorts monetization policies (answer/12504220), and TeamYouTube’s July 2025 policy post. Facts checked on {CHECKED}.</p><p class="checked-line">When YouTube announces the next change, it lands here with its date — that is the whole point of a wire.</p></aside>
</section>
</main>
{footer()}
"""
    return head(title, desc, "/ypp-change-log/", blog_schema()) + body

def page_about():
    title = "About Creator Money Wire — The Wire Desk, Its Sources, Its Rules"
    desc = "Creator Money Wire is a dated, sourced blog about YouTube money: policy changes and earnings maths for small creators. No fake earnings claims, ever."
    body = f"""{header("/about/")}
<main>
<section class="wrap page-head">
  <h1>About Creator Money Wire</h1>
</section>
<section class="wrap">
  <p>Creator Money Wire exists because YouTube money runs on two things small creators struggle to get at the same time: <strong>what the rules actually say</strong>, and <strong>when they changed</strong>. Announcement videos blur the first; rumour blurs the second. This site does one job: it reads YouTube’s official help and announcement pages, reports what they say about pay, thresholds and policy, and stamps every post with the date its facts were checked.</p>
  <p>The Wire is written by <strong>the Wire desk</strong> — an editorial desk, not a personality. There are no author personas here, no guru, no “six-figure creator” byline, because the value is in the sourcing, not in a story about us.</p>
  <h2>The honesty rules</h2>
  <ul class="notes">
    <li><strong>No fake earnings claims.</strong> We publish no income screenshots, no “this channel made $X” stories we cannot verify, and no RPM figures presented as rates. Where YouTube publishes the mechanics, we explain the mechanics.</li>
    <li><strong>Official sources, named.</strong> Every post ends with a source box linking the YouTube help or announcement pages behind it.</li>
    <li><strong>Dated checks.</strong> Every post carries a “checked on” line. When a rule changes, the post is updated and the date moves — visibly.</li>
    <li><strong>Corrections over pride.</strong> If an official page contradicts something we published, the official page wins and the post is corrected.</li>
  </ul>
  <h2>Who it is for</h2>
  <p>Small creators — especially in Pakistan, India and the global South — for whom the gap between an announcement headline and the actual help-page text can cost months of work. If a post here saves you one month of climbing towards a threshold that moved, the Wire has done its job.</p>
  <p>Creator Money Wire is part of a small fleet of free creator tools, alongside <a href="https://yt-earnings.pages.dev" target="_blank" rel="noopener">YT Earnings</a> and <a href="https://pricemydeal.pages.dev" target="_blank" rel="noopener">PriceMyDeal</a>. It is not affiliated with YouTube or Google.</p>
</section>
</main>
{footer()}
"""
    return head(title, desc, "/about/") + body

def page_saved():
    title = "Saved Articles — Creator Money Wire"
    desc = "Articles you saved on Creator Money Wire, kept in this browser on this device only. No account, nothing sent anywhere."
    body = f"""{header("/saved/")}
<main>
<section class="wrap page-head">
  <p class="crumb"><a href="/">Home</a> / Saved</p>
  <h1>Saved articles</h1>
  <p class="lede">Everything you have bookmarked with the Save button. Your list lives only in this browser, on this device — there is no account and nothing is sent anywhere, so it will not follow you to another phone or computer.</p>
</section>
<section class="wrap">
  <div class="post-grid" id="saved-list"></div>
  <noscript><p class="muted">Saved articles need JavaScript — the list is stored in your browser and rendered on this device.</p></noscript>
</section>
</main>
{footer()}
"""
    return head(title, desc, "/saved/") + body

def page_privacy():
    title = "Privacy — Creator Money Wire"
    desc = "Creator Money Wire collects no personal data: no accounts, no comments, no newsletter forms. The search and countdown run in your browser."
    body = f"""{header("/privacy/")}
<main>
<section class="wrap page-head">
  <h1>Privacy</h1>
</section>
<section class="wrap">
  <h2>The short version</h2>
  <p>Creator Money Wire is a static blog. It has no accounts, no comments, no sign-up forms and no contact forms. The post search and the deadline countdown run entirely in your browser — what you type in the search box is never stored or sent anywhere. Articles you save with the Save button are stored only in this browser, on this device, and are never sent anywhere either.</p>
  <h2>What we do not collect</h2>
  <ul class="notes">
    <li>No names, email addresses or channel details — the site never asks for them.</li>
    <li>This site shows ads served by Adsterra; ad partners may use cookies to show and measure ads.</li>
  </ul>
  <h2>Links out</h2>
  <p>Posts link to YouTube’s official help pages and to free tools in our fleet. When you follow a link, that site’s own privacy policy applies.</p>
</section>
</main>
{footer()}
"""
    return head(title, desc, "/privacy/") + body

def page_404():
    title = "Page not found — Creator Money Wire"
    desc = "That page does not exist. Start again from the Creator Money Wire home page."
    body = f"""{header("")}
<main>
<section class="wrap page-head">
  <h1>That story was spiked</h1>
  <p class="lede">The page you asked for does not exist. Start again from the <a href="/">latest posts</a>, or browse <a href="/category/policy-changes/">Policy Changes</a>, <a href="/category/earnings-maths/">Earnings Maths</a> and <a href="/category/getting-paid/">Getting Paid</a>.</p>
</section>
</main>
{footer()}
"""
    return head(title, desc, "/404.html", noindex=True) + body

FAVICON = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="14" fill="#8E24AA"/><circle cx="32" cy="32" r="22" fill="#ffffff"/><path d="M28.5 21.5 L45.5 32 L28.5 42.5 Z" fill="#8E24AA" stroke="#8E24AA" stroke-width="3" stroke-linejoin="round"/></svg>
"""

LOGO_SVG = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><defs><linearGradient id="g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3ea843"/><stop offset="1" stop-color="#1c4d1f"/></linearGradient></defs><rect width="512" height="512" rx="123" fill="url(#g)"/><ellipse cx="115" cy="-50" rx="270" ry="230" fill="#ffffff" opacity="0.14"/><text x="256" y="300" font-family="Arial,Helvetica,sans-serif" font-size="287" font-weight="700" fill="#ffffff" text-anchor="middle">C</text><circle cx="389" cy="389" r="87" fill="#ffffff"/><circle cx="389" cy="389" r="34" fill="#2e7d32"/></svg>'

# ---------------------------------------------------------------- main

# --- 17 Dec 2026 fleet-push slot 30/71: question pages integrated into generator ---
QA10_STYLE = ("<style>.qa10{max-width:860px;margin:2.5rem auto;padding:1.4rem 1.2rem;"
 "border:1px solid rgba(127,127,127,.35);border-radius:16px;box-sizing:border-box}"
 ".qa10 *{box-sizing:border-box}.qa10 h2{margin-top:0}.qa10 h3{margin:1.1rem 0 .3rem}"
 ".qa10 p,.qa10 li{line-height:1.65}.qa10 .tbl{overflow-x:auto}"
 ".qa10 table{border-collapse:collapse;width:100%}"
 ".qa10 th,.qa10 td{border:1px solid rgba(127,127,127,.35);padding:.5rem;text-align:left}"
 ".qa10 .links{display:flex;flex-wrap:wrap;gap:.6rem;margin-top:1rem}"
 ".qa10 .links a{border:1px solid currentColor;border-radius:999px;padding:.35rem .8rem;text-decoration:none}"
 ".qa10 .trust{font-weight:600;margin-top:1rem}"
 ".bp-calc label{display:block;margin:.8rem 0 .3rem;font-weight:600}"
 ".bp-calc input,.bp-calc select{width:100%;max-width:420px;padding:.6rem;font-size:1rem;box-sizing:border-box}"
 ".bp-out{font-size:1.15rem;margin:1rem 0}.bp-zero{font-size:2rem;font-weight:700}</style>\n")

def _faq_schema(pairs):
    data={"@context":"https://schema.org","@type":"FAQPage","mainEntity":[
        {"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in pairs]}
    return '<script type="application/ld+json">'+json.dumps(data)+'</script>\n'

HOME_FAQ=[("How much does YouTube pay per 1,000 views?",
  "There is no fixed rate. Earnings equal views divided by 1,000, multiplied by your channel RPM, which varies by country, niche, season and format."),
 ("How much do YouTube Shorts pay per million views?",
  "Shorts revenue is pooled and creators keep 45% of their allocated share, so per-view pay is much lower than long-form and varies month to month. Published estimates put most niches at about $70 to $200 per million Shorts views."),
 ("How many subscribers and watch hours do I need to make money on YouTube?",
  "Currently 1,000 subscribers plus 4,000 watch hours or 10 million Shorts views; the bar doubles for new applicants from 1 February 2027. Our checker applies both rule sets."),
 ("Do views before monetisation get paid later?",
  "No. Views earned before you join the YouTube Partner Program are not paid retroactively. Revenue sharing starts when you are accepted.")]

def qa10_home():
    return (QA10_STYLE+'<section class="qa10" aria-label="Answer in 10 seconds"><h2>Answer in 10 seconds</h2>'
     '<h3>How much does YouTube pay per 1,000 views?</h3><p>'+HOME_FAQ[0][1]+'</p>'
     '<h3>How much do YouTube Shorts pay per million views?</h3><p>'+HOME_FAQ[1][1]+'</p>'
     '<h3>How many subscribers and watch hours do I need to make money on YouTube?</h3><p>'+HOME_FAQ[2][1]+'</p>'
     '<h3>Do views before monetisation get paid later?</h3><p>'+HOME_FAQ[3][1]+'</p>'
     '<div class="links"><a href="/how-much-does-youtube-pay-per-1000-views/">YouTube pay per 1,000 views — honest maths</a>'
     '<a href="/do-views-before-monetization-get-paid/">Do views before monetization get paid?</a>'
     '<a href="/ypp-checker/">YPP eligibility checker</a><a href="/ypp-change-log/">YPP change log</a>'
     '<a href="/category/earnings-maths/">Earnings Maths</a></div>'
     '<p class="trust">Free to read · No sign-up · Every number dated and sourced</p></section>\n')

RPM_BODY = '<p><a href="/">Home</a> &rsaquo; How much does YouTube pay per 1,000 views?</p><h1>How much does YouTube pay per 1,000 views?</h1><p>There is no rate card. YouTube does not pay a fixed amount per 1,000 views, and any site quoting one number for everyone is guessing. What creators actually earn is RPM — revenue per 1,000 views — and it moves with audience country, niche, season, video length and ad demand.</p><h2>The formula</h2><p><strong>Earnings ≈ (views ÷ 1,000) × your RPM.</strong> RPM is shown in YouTube Studio after you are monetised; before that, nobody — including us — can know yours. Arithmetic only, to show scale: at an RPM of $1, 100,000 views earn about $100; at $5, about $500; at $20, about $2,000. Those are illustrations of the formula, not promised rates.</p><h2>Why two channels earn wildly different amounts</h2><ul><li><strong>Audience country</strong> — advertisers pay more to reach some markets than others.</li><li><strong>Niche</strong> — finance and business ads bid higher than entertainment.</li><li><strong>Season</strong> — advertiser budgets peak late in the year.</li><li><strong>Format</strong> — long videos can carry more ads; Shorts revenue is pooled.</li></ul><h2>Shorts pay differently</h2><p>Shorts ad revenue goes into a Creator Pool; creators keep 45% of the pool share allocated by engaged views. That is why Shorts RPM is far lower per view than long-form, and why “per million Shorts views” answers online vary so much. Check whether you qualify at all with our <a href="/do-views-before-monetization-get-paid/">Do views before monetization get paid?</a><a href="/ypp-checker/">YPP eligibility checker</a>, including the rules changing on 1 February 2027.</p><h2>What published studies measured (estimates, not a rate card)</h2>\n<p>YouTube publishes no per-view rate. The most careful public dataset we found is AIR Media-Tech\'s: verified RPM from 300 partner channels (May 2025 to May 2026) put the <strong>median long-form RPM at about $2.30 per 1,000 views</strong> — roughly <strong>$2,300 per million long-form views</strong> for the median channel in that sample, with niche medians from about $330 (Kids &amp; Teens) to about $10,220 (Education &amp; Science) per million. Its Shorts study of 274 channels (updated September 2026) put most niches at <strong>$0.07 to $0.20 per 1,000 Shorts views</strong> — about <strong>$70 to $200 per million Shorts views</strong>. These are third-party estimates from one network\'s clients, not YouTube rates and not a promise: half the channels measured did worse than the median, and audience country moves the number a lot. Checked 17 December 2026.</p>\n<h2>Questions, answered</h2><h3>How much does YouTube pay per 1,000 views?</h3><p>There is no fixed rate. Earnings equal views divided by 1,000, multiplied by your channel RPM, which varies by country, niche, season and format.</p><h3>How much do YouTube Shorts pay per million views?</h3><p>Shorts revenue is pooled and creators keep 45% of their allocated share, so per-view pay is much lower than long-form and varies month to month. No single per-million figure is honest.</p><h3>How many subscribers and watch hours do I need to make money on YouTube?</h3><p>Currently 1,000 subscribers plus 4,000 watch hours or 10 million Shorts views; the bar doubles for new applicants from 1 February 2027. Our checker applies both rule sets.</p><h3>Do views before monetisation get paid later?</h3><p>No. Views earned before you join the YouTube Partner Program are not paid retroactively.</p><div class="links"><a href="/do-views-before-monetization-get-paid/">Do views before monetization get paid?</a><a href="/ypp-checker/">YPP eligibility checker</a><a href="/ypp-change-log/">YPP change log</a><a href="/category/earnings-maths/">Browse the Wire</a></div>'

def page_rpm():
    title="How Much Does YouTube Pay per 1,000 Views? The Honest Maths"
    desc="There is no fixed YouTube rate per 1,000 views. RPM varies by country, niche, season and format — here is the formula and labelled examples."
    art={"@context":"https://schema.org","@type":"Article","headline":"How much does YouTube pay per 1,000 views?",
         "description":desc,"datePublished":"2026-12-12","dateModified":"2026-12-17",
         "author":{"@type":"Organization","name":"Creator Money Wire — the Wire desk","url":BASE+"/about/"},
         "publisher":{"@type":"Organization","name":"Creator Money Wire","url":BASE+"/"},
         "mainEntityOfPage":BASE+"/how-much-does-youtube-pay-per-1000-views/"}
    extra=QA10_STYLE+'<script type="application/ld+json">'+json.dumps(art)+'</script>\n'+_faq_schema(HOME_FAQ)
    body=header("")+'<main><article class="wrap post qa10">'+inject_incontent(RPM_BODY)+'</article></main>\n'+footer()
    return head(title,desc,"/how-much-does-youtube-pay-per-1000-views/",extra,og_type="article")+body

BACKPAY_FAQ=[("Do views before monetization get paid later?",
  "No. YouTube does not back-pay views from before you joined the YouTube Partner Program. Revenue sharing starts on acceptance; earlier views earn $0."),
 ("Do old videos earn money after I join the Partner Program?",
  "Yes — new views on old videos earn once the video is monetised and your channel is in the program. Only the views that happened before acceptance are unpaid."),
 ("Why did ads show on my video before I was monetized?",
  "YouTube can run ads on videos from channels outside the Partner Program without sharing that revenue. Seeing an ad does not mean money is being held for you."),
 ("Do pre-monetization views count toward eligibility?",
  "Yes. Qualified watch hours and Shorts views count toward the entry thresholds even though they do not pay. That is the one job those views do.")]

def page_backpay():
    title="Do Views Before Monetization Get Paid? No Back-Pay, Explained"
    desc="No — YouTube never back-pays views from before you joined the Partner Program. See what your pre-monetization views are worth ($0) and what the same views earn after."
    app={"@context":"https://schema.org","@type":"WebApplication","name":"Views Before Monetization Checker",
         "url":BASE+"/do-views-before-monetization-get-paid/","applicationCategory":"FinanceApplication",
         "operatingSystem":"Any","offers":{"@type":"Offer","price":"0","priceCurrency":"USD"}}
    extra=QA10_STYLE+'<script type="application/ld+json">'+json.dumps(app)+'</script>\n'+_faq_schema(BACKPAY_FAQ)
    faq="".join("<h3>"+q+"</h3><p>"+a+"</p>" for q,a in BACKPAY_FAQ)
    body=header("")+"""<main><article class="wrap post qa10">
<p class="crumb"><a href="/">Home</a> › Do views before monetization get paid?</p>
<h1>Do views before monetization get paid?</h1>
<p><strong>Short answer: no.</strong> Views your videos earned before you joined the YouTube Partner Program are never paid retroactively — not when you are accepted, not later, not on request. Revenue sharing starts on the day you are accepted and accept the monetization modules. Everything before that line pays exactly $0, however viral it was.</p>
<h2>Check your own numbers</h2>
<div class="bp-calc">
<label for="bp-views">Views before monetization</label>
<input id="bp-views" type="number" min="0" step="1000" value="1000000">
<label for="bp-format">Format</label>
<select id="bp-format"><option value="long">Long-form videos</option><option value="shorts">Shorts</option></select>
<label for="bp-rpm">Assumed RPM after monetization (US$ per 1,000 views, estimate)</label>
<input id="bp-rpm" type="number" min="0" step="0.01" value="2.30">
<p class="bp-out">Back-pay for those views: <span class="bp-zero">$0</span></p>
<p class="bp-out" id="bp-after" aria-live="polite"></p>
<p class="bp-out" id="bp-hundred" aria-live="polite"></p>
<button type="button" id="bp-copy">Copy my result</button>
<p id="bp-copied" aria-live="polite"></p>
</div>
<p>The default RPMs are labelled estimates, not YouTube rates: about $2.30 is the median long-form RPM in AIR Media-Tech's 300-channel study (May 2025–May 2026); Shorts default to $0.07, the low end of its $0.07–$0.20 range for most niches. Your real RPM depends on audience country, niche and season — see <a href="/how-much-does-youtube-pay-per-1000-views/">how much YouTube pays per 1,000 views</a>. The calculator runs on your device; nothing is sent anywhere.</p>
<div class="ad-slot" data-slot="in-content"></div>
<h2>The same views, before vs after (estimates)</h2>
<div class="tbl"><table>
<tr><th>Views</th><th>Before monetization</th><th>After, long-form at $2.30 RPM</th><th>After, Shorts at $0.07–$0.20 RPM</th></tr>
<tr><td>100,000</td><td>$0</td><td>about $230</td><td>about $7–$20</td></tr>
<tr><td>1,000,000</td><td>$0</td><td>about $2,300</td><td>about $70–$200</td></tr>
<tr><td>10,000,000</td><td>$0</td><td>about $23,000</td><td>about $700–$2,000</td></tr>
</table></div>
<h2>Why there is no back-pay</h2>
<p>Partner Program pay is a share of revenue from ads and Premium viewing <em>while you are a partner</em>. Before acceptance there is no revenue-share agreement covering your channel, so there is nothing to settle later. YouTube may still show ads on non-partner videos — that money is not held in an account with your name on it, and joining does not release it.</p>
<h2>What pre-monetization views do count for</h2>
<p>They count toward getting in: qualified public watch hours (4,000 in 12 months today) or qualified Shorts views (10 million in 90 days today), alongside 1,000 subscribers. From 1 February 2027 new applicants need double — 8,000 hours or 20 million Shorts views — so views banked now are worth more as eligibility than they will ever be as back-pay. Check where you stand with the <a href="/ypp-checker/">YPP eligibility checker</a>, and read <a href="/posts/ypp-bar-doubles-february-2027/">what doubles on 1 February 2027</a>.</p>
<h2>Old videos after you join</h2>
<p>Your back catalogue is not dead money. Once accepted, switch monetization on for eligible old videos: every <em>new</em> view from then on earns at your RPM. A video that did a million views before you joined and a thousand after pays only on the thousand — which is why evergreen videos, not one viral spike, are what pay small creators.</p>
<h2>Questions, answered</h2>
""" + faq + """<div class="links"><a href="/ypp-checker/">YPP eligibility checker</a><a href="/how-much-does-youtube-pay-per-1000-views/">YouTube pay per 1,000 views</a><a href="/ypp-change-log/">YPP change log</a></div>
<aside class="source-box"><h2>Sources</h2><p>YouTube Help — “Changes to the YouTube Partner Program” (support.google.com/youtube/answer/12843009) and “YouTube Shorts monetization policies” (answer/12504220), read 4 December 2026; RPM estimate ranges from AIR Media-Tech's published channel studies as reported December 2026, labelled estimates above. Checked 17 December 2026. If YouTube has updated a page since, the official page wins.</p></aside>
</article></main>
<script>
function calcBackpay(views,rpm){views=Math.max(0,+views||0);rpm=Math.max(0,+rpm||0);
 return {backpay:0,after:views/1000*rpm,toHundred:rpm>0?Math.ceil(100/rpm*1000):null};}
(function(){var v=document.getElementById('bp-views'),f=document.getElementById('bp-format'),
r=document.getElementById('bp-rpm'),a=document.getElementById('bp-after'),h=document.getElementById('bp-hundred');
function money(x){return '$'+x.toLocaleString('en-US',{maximumFractionDigits:2});}
function run(){var res=calcBackpay(v.value,r.value);
 a.textContent='The same '+ (+v.value||0).toLocaleString('en-US') +' views after monetization: about '+money(res.after)+' (estimate at your RPM).';
 h.textContent=res.toHundred?('Views needed to earn your first $100 at that RPM: about '+res.toHundred.toLocaleString('en-US')+'.'):'Enter an RPM above 0 to see the $100 line.';}
f.addEventListener('change',function(){r.value=f.value==='shorts'?'0.07':'2.30';run();});
[v,r].forEach(function(el){el.addEventListener('input',run);});run();
document.getElementById('bp-copy').addEventListener('click',function(){
 var res=calcBackpay(v.value,r.value);
 var txt='Views before monetization: '+(+v.value||0).toLocaleString('en-US')+' — back-pay $0. Same views after monetization at $'+r.value+' RPM: about '+money(res.after)+' (estimate). https://creator-money-wire.pages.dev/do-views-before-monetization-get-paid/';
 if(navigator.clipboard){navigator.clipboard.writeText(txt).then(function(){document.getElementById('bp-copied').textContent='Copied.';});}
});})();
</script>
""" + footer()
    return head(title,desc,"/do-views-before-monetization-get-paid/",extra,og_type="article")+body

def write(path, content):
    full = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8") as f:
        f.write(content)
    return path

def main():
    urls = []
    def emit(path, html, url):
        write(path, html); urls.append(url)
    emit("index.html", page_home(), "/")
    for p in POSTS:
        emit(f'posts/{p["slug"]}/index.html', page_post(p), f'/posts/{p["slug"]}/')
    for slug in CATEGORIES:
        emit(f"category/{slug}/index.html", page_category(slug), f"/category/{slug}/")
    emit("ypp-checker/index.html", page_checker(), "/ypp-checker/")
    emit("how-much-does-youtube-pay-per-1000-views/index.html", page_rpm(), "/how-much-does-youtube-pay-per-1000-views/")
    emit("do-views-before-monetization-get-paid/index.html", page_backpay(), "/do-views-before-monetization-get-paid/")
    emit("ypp-change-log/index.html", page_changelog(), "/ypp-change-log/")
    emit("saved/index.html", page_saved(), "/saved/")
    emit("about/index.html", page_about(), "/about/")
    emit("privacy/index.html", page_privacy(), "/privacy/")
    write("404.html", page_404())
    write("favicon.svg", FAVICON)
    write("logo.svg", LOGO_SVG)
    index = [{"slug": p["slug"], "title": p["title"], "dek": p["dek"],
              "category": CATEGORIES[p["category"]], "url": f'/posts/{p["slug"]}/',
              "date": p.get("date", PUBDATE)} for p in POSTS]
    write("posts-index.json", json.dumps(index, indent=2) + "\n")
    items = "".join(f'  <url><loc>{BASE}{u}</loc><lastmod>{"2026-12-17" if u in ("/","/how-much-does-youtube-pay-per-1000-views/","/do-views-before-monetization-get-paid/") else "2026-12-11"}</lastmod></url>\n' for u in urls if u != "/saved/")
    write("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + items + "</urlset>\n")
    write("robots.txt", f"User-agent: *\nAllow: /\n\nSitemap: {BASE}/sitemap.xml\n")
    write(INDEXNOW_KEY + ".txt", INDEXNOW_KEY)
    print(f"Built {len(urls)} pages + 404")

if __name__ == "__main__":
    main()
