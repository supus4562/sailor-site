"""Builds the Sailor website: the home page, a page for each live bot, the commands page (read from the bots' own
catalog in ../sailor-core), the roadmap, the Sailor Merchant docs, and the shared header and footer on the privacy,
terms and 404 pages.

Run it from anywhere:  python3 build.py
Plain Python 3, no packages. It writes static .html files next to this script.
"""
import os
import re

SITE = os.path.dirname(os.path.abspath(__file__))

PAGES = [
 ("docs", "Overview", "Everything Sailor Merchant does, in one place."),
 ("getting-started", "Getting started", "Set up in about two minutes."),
 ("your-ad", "Your ad", "What to write, what gets removed, how your link works."),
 ("customize", "Customize", "Colours, highlights, button text and more."),
 ("matching", "Matching and filters", "Topics, region, language, time zone and vibe."),
 ("ranking", "How ads are ranked", "How Sailor Merchant picks which ad you see."),
 ("frequency", "Frequency and tidy channel", "How often ads arrive and what Tidy channel does."),
 ("stats", "Stats, graphs and weekly updates", "See how your ad is doing."),
 ("invites", "Invite leaderboard", "Who brought in the most people."),
 ("boosts", "Bump and partner of the week", "Free ways to get seen more."),
 ("safety", "Rules and safety", "NSFW, blocks, review and what Sailor Merchant never does."),
]

BODY = {}

BODY["docs"] = """
<p class="lead">Sailor Merchant is the Sailor bot that swaps your server's ad with matching servers, keeps your invite link alive, and draws graphs of how it's going. It works in <b>channels only, never DMs</b>.</p>
<div class="grid grid-2 doc-cards">
  <a class="card" href="getting-started.html"><h3>Getting started</h3><p>Add Merchant, pick a channel, write an ad, join the network.</p></a>
  <a class="card" href="your-ad.html"><h3>Your ad</h3><p>What to write, what Merchant removes, and your self-renewing link.</p></a>
  <a class="card" href="customize.html"><h3>Customize</h3><p>Colour, highlights, button text, thumbnail and member count.</p></a>
  <a class="card" href="matching.html"><h3>Matching and filters</h3><p>Topics, region, language, time zone and vibe.</p></a>
  <a class="card" href="ranking.html"><h3>How ads are ranked</h3><p>A plain-language look at how Merchant picks an ad for you.</p></a>
  <a class="card" href="frequency.html"><h3>Frequency and tidy channel</h3><p>Every 2 to 48 hours, one ad at a time, and what <i>Tidy channel: on</i> means.</p></a>
  <a class="card" href="stats.html"><h3>Stats and graphs</h3><p>Reach, trends, the ranking board and weekly updates.</p></a>
  <a class="card" href="invites.html"><h3>Invite leaderboard</h3><p>Top inviters, including the vanity link.</p></a>
  <a class="card" href="boosts.html"><h3>Bump and partner of the week</h3><p>Free ways to get your ad seen more. Nobody can pay for them.</p></a>
  <a class="card" href="commands.html"><h3>Commands</h3><p>Every command of every Sailor bot, searchable, with examples.</p></a>
  <a class="card" href="safety.html"><h3>Rules and safety</h3><p>NSFW tagging, blocks, review and what Merchant never reads.</p></a>
</div>
<h2>The idea in four lines</h2>
<ol>
  <li>You write one ad for your server. Merchant makes your invite link and adds a <b>Join</b> button.</li>
  <li>Each server chooses one channel where partner ads appear.</li>
  <li>Merchant matches servers by size, interests, region, language and vibe, and posts other servers' ads in your channel while showing yours elsewhere.</li>
  <li>You see how it's going with graphs and a weekly update. Nobody can buy more visibility.</li>
</ol>
"""

BODY["getting-started"] = """
<p class="lead">About two minutes, start to finish. You need the <b>Manage Server</b> permission (or Administrator, which includes it).</p>
<h2>Before you start</h2>
<p>In the channel where partner ads should appear, give Merchant these permissions: <b>View Channel, Send Messages, Embed Links, Read Message History and Create Invite</b>. If Merchant can't post three times in a row, your server leaves the network and is told why.</p>
<p>The partner channel has to be <b>public</b>: everyone in your server must be able to see it and read its history. Merchant won't accept a private channel, and pauses your server if the channel is hidden later. See <a href="safety.html#fair-play">fair play</a>.</p>
<h2>Steps</h2>
<p><b>Add Sailor Merchant</b> from the <a href="merchant.html">Merchant page</a>, then run <code>/partner panel</code> (or <code>;partner</code>). Until your server has joined, the panel walks you through setup one step at a time. Each step has <b>◂ Back</b> and <b>Next ▸</b> buttons and shows how far you are, like <b>Step 2 of 4</b>.</p>
<ol>
  <li><b>Pick a channel.</b> Choose where other servers' ads will appear, and how often a new one arrives. <b>Next ▸</b> unlocks once a channel is picked.</li>
  <li><b>About your server.</b> Optional. Topics, region, time zone and vibe help Merchant find servers like yours. They only make a match more likely and never block anyone, so skip anything that doesn't fit.</li>
  <li><b>Write your ad.</b> Press <b>Write ad</b>: a title and a description. A banner image link and your area are optional. Press <b>Preview</b> to see it the way other servers will.</li>
  <li><b>Join.</b> Read the rules, then press <b>I accept · Join network</b>.</li>
</ol>
<p>If you stop halfway, <code>/partner panel</code> brings you back to the step you hadn't finished. Prefer to see everything at once? Press <b>Full panel</b>, and use <b>Step by step ▸</b> to go back to the steps. Once you've joined, <code>/partner panel</code> opens the full panel with every setting.</p>
<p>Want to read it first? <code>/partner guide</code> explains each step on its own page.</p>
<div class="callout"><b>If a button says "not yet":</b> it just means a step is missing. For example, you can't join before you've written an ad. The message tells you which step to do next.</div>
<h2>After you join</h2>
<ul>
  <li>Your ad is approved automatically and goes live straight away.</li>
  <li>Every new or edited ad is also posted to the bot owner's review channel, so they can look it over.</li>
  <li>Merchant posts other servers' ads in your channel, and yours in theirs. See <a href="frequency.html">frequency</a> for how often.</li>
  <li>Check <code>/partner stats</code> any time to see your reach.</li>
</ul>
"""

BODY["your-ad"] = """
<p class="lead">One ad per server. Merchant does the link and the button, so you only write words.</p>
<h2>What goes in it</h2>
<ul>
  <li><b>Title</b> (up to 80 characters) and <b>description</b> (20 to 800 characters).</li>
  <li><b>Banner</b> (optional): a direct image link shown big at the bottom.</li>
  <li><b>Area</b> (optional): free text like <code>Texas</code> or <code>UK</code>. Servers in the same area are shown to each other more often.</li>
</ul>
<h2>Don't paste your invite link</h2>
<p>Merchant creates a permanent link for your server and adds a <b>Join</b> button for you. If the link ever expires or gets deleted, Merchant makes a new one by itself and your ad keeps running. <code>/partner link</code> shows it (and lets you make a fresh one).</p>
<h2>What gets removed automatically</h2>
<p>Invites, web links, <code>@everyone</code>, <code>@here</code> and mentions are stripped from your text. Nothing is rejected; you just get a note saying what was removed. <b>Ads can never ping anyone.</b></p>
<h2>Approval and removal</h2>
<ul>
  <li>Ads are approved automatically and go live when you join.</li>
  <li>The bot owner reviews every new or edited ad in a review channel and can remove one that breaks the rules. The server is told when that happens.</li>
  <li>An ad that was removed, or that reports have paused, stays that way until the owner restores it.</li>
  <li>People can report an ad with the <b>Report</b> button under it.</li>
</ul>
"""

BODY["customize"] = """
<p class="lead">Make your ad look like your server. Open the panel and press <b>Customize</b>.</p>
<div class="table-scroll"><table class="cmds">
<thead><tr><th>Option</th><th>What it does</th></tr></thead>
<tbody>
<tr><td>Colour</td><td>8 presets (lavender, rose, mint, sky, gold, coral, peach, night) or any hex code like <code>#c4b2ec</code></td></tr>
<tr><td>Highlights</td><td>Up to 3 short lines shown as a bullet list under your description</td></tr>
<tr><td>Button text</td><td>Change "Join ✦" to anything up to 20 characters</td></tr>
<tr><td>Thumbnail</td><td>Your server icon (default), your own image link, or none</td></tr>
<tr><td>Members</td><td>Show or hide your member count</td></tr>
<tr><td>Banner</td><td>The big image at the bottom (set in <b>Edit ad</b>)</td></tr>
<tr><td>Area</td><td>Free text. Same-area servers are shown to each other more often</td></tr>
</tbody></table></div>
<p>Use <b>Preview</b> after every change to see the result before it goes anywhere.</p>
"""

BODY["matching"] = """
<p class="lead">Matching decides who sees your ad and whose ads you see. Set it in the panel under <b>Matching</b> and <b>Filters</b>.</p>
<div class="table-scroll"><table class="cmds">
<thead><tr><th>Setting</th><th>Options</th><th>How it's used</th></tr></thead>
<tbody>
<tr><td>Topics</td><td>gaming, anime, art, chill, music, tech, roleplay, learning, creators, writing, sports, fitness, memes, movies, local, support</td><td>A preference. Servers sharing a topic go first</td></tr>
<tr><td>Region</td><td>North America, South America, Europe, Africa, Middle East, South Asia, East Asia, Southeast Asia, Oceania, or global</td><td>Optional "same region only"</td></tr>
<tr><td>Time zone</td><td>UTC-10 to UTC+12, plus UTC+5:30</td><td>Optional "within 3 hours"</td></tr>
<tr><td>Language</td><td>20 languages</td><td>Optional "same language only"</td></tr>
<tr><td>Vibe</td><td>non-toxic, semi-toxic, fully toxic</td><td>Neighbours match; the two ends never do</td></tr>
</tbody></table></div>
<h2>How filters behave</h2>
<ul>
  <li>A filter applies when <b>either</b> server asked for it.</li>
  <li>A server that hasn't set a region or time zone is never blocked by those filters.</li>
  <li>The same advertiser isn't repeated in a server for 7 days.</li>
</ul>
<h2>When nobody shares your topics</h2>
<p>Topics are a preference, not a wall. If no server shares a topic with you, Merchant ignores topics and picks from every other allowed server, closest size first. Your promises always hold, even then: blocks, the 7-day rule, vibe, NSFW matching and any "only match with" switch you turned on.</p>
<h2>Vibe</h2>
<p>Servers pick how rough their chat is. A non-toxic server never gets a fully toxic one. This is about keeping ads suitable, not judging anyone.</p>
"""

BODY["ranking"] = """
<p class="lead">Think of Merchant as a matchmaker. Every so often it chooses one server's ad for your partner channel. It isn't blind and it isn't a strict leaderboard.</p>
<ol>
  <li><b>First, who is off the table.</b> Servers you've blocked (or that blocked you), servers whose ad was in your channel in the last 7 days, and servers whose NSFW tag doesn't match yours. It also keeps the vibe sensible, and sticks to any "only match with" option you switched on.</li>
  <li><b>Then, servers about your size.</b> Within 50 members first, then within 150. If nobody is that close, Merchant widens the search instead of giving up.</li>
  <li><b>Next, who you have the most in common with.</b> Shared topics, the same region, the same language, a similar time zone, the same area, or a chat about as busy as yours each nudge the odds. None are required.</li>
  <li><b>Giving gets you seen.</b> If your server has shown many other ads but yours hasn't been shown much, Merchant tips the odds your way, up to about five times, until it evens out.</li>
  <li><b>Last, a weighted dice roll.</b> Better matches get bigger slices, so great matches win often but not every time. That keeps your channel fresh.</li>
</ol>
<div class="callout"><b>If nobody matches,</b> your channel is never left empty. Merchant picks from everyone still allowed, closest in size first.</div>
<h2>An example</h2>
<p>You run a 300-member gaming server: non-toxic, in Europe, English. A 320-member gaming server in Europe is a great match, so it gets a big slice. A 280-member anime server is allowed but has less in common, so its slice is smaller. A 5,000-member server only shows up if nothing closer is available.</p>
<h2>Activity</h2>
<p>Among servers of a similar size, one with <b>similar activity</b> is favoured (up to 2x over a very different one). Servers whose activity isn't measured yet are never penalised.</p>
<h2>Bumps and partner of the week</h2>
<p>A <a href="boosts.html">bump</a> doubles your odds for 6 hours, and the partner of the week gets 1.5&times; odds for a week. Both are free and the same for everyone.</p>
<p><b>Everyone starts equal.</b> There are no paid plans. Nobody can buy more visibility.</p>
<img class="shot" src="assets/img/chart-ranking.png" alt="Example of the network ranking board graph">
"""

BODY["frequency"] = """
<p class="lead">How often ads arrive in your partner channel, and what <b>Tidy channel</b> does.</p>
<h2>Ad frequency</h2>
<p>On the panel, the second menu sets the <b>most</b> often a new partner ad is posted in your channel:</p>
<ul>
  <li>every <b>2 hours</b></li>
  <li>every <b>3 hours</b></li>
  <li>every <b>6 hours</b></li>
  <li>every <b>12 hours</b></li>
  <li>every <b>24 hours</b> (the default)</li>
  <li>every <b>48 hours</b></li>
</ul>
<p>It is "at most": a new ad arrives once that much time has passed <i>and</i> a suitable server is available. Shorter gaps mean more ads in your channel, and more exposure for your own ad in other servers too.</p>
<h2>What does "Tidy channel: on" mean?</h2>
<p>With Tidy channel <b>on</b> (the default), your partner channel shows <b>one partner ad at a time</b>. When the next ad arrives, Merchant removes the previous one. That keeps the channel clean and stops ads piling up.</p>
<p>With Tidy channel <b>off</b>, old ads stay in the channel until you delete them yourself.</p>
<div class="callout">Merchant only ever deletes <b>its own</b> ad messages. It never touches anyone else's messages.</div>
<p>Toggle it with the <b>Tidy channel</b> button on the first page of the panel. Its current setting is also shown next to <b>Ad frequency</b> on that page.</p>
<h2>Tip</h2>
<p>If your partner channel is quiet and you want lots of exposure, try every 2 or 3 hours with Tidy on. If it's a busy channel, 24 hours keeps things calm.</p>
"""

BODY["stats"] = """
<p class="lead">Graphs and numbers so you can see what's working.</p>
<h2>/partner stats</h2>
<p>Draws a graph with one bar per day for the last two weeks (today in gold) and shows:</p>
<ul>
  <li>how many different servers your ad reached, and how many times it was posted (all time, 30 days, this week)</li>
  <li>a 4-week trend and when it last ran</li>
  <li>your balance, like <code>0 shown here · 0 of yours shown</code></li>
  <li>your link and how many times it was renewed</li>
  <li><b>people who joined from your ads</b> (this week and since tracking began)</li>
</ul>
<h2>How joins are counted</h2>
<p>Merchant makes a link just for your partner ads, and that link only ever appears in partner ads. Every few hours Merchant reads how many times it was used, so new uses are people who joined from your ads. This needs the <b>Manage Server</b> permission (Discord only shows invite use counts to it). The panel's <b>Results</b> shows the total too.</p>
<img class="shot" src="assets/img/chart-stats.png" alt="Example stats graph">
<h2>/partner top</h2>
<p>The <b>network ranking</b>: the ten live servers whose ads reached the most different servers in the last 7 days, with your own position highlighted in gold (and added at the bottom if you're outside the top ten). Ties go to the server whose ad was shown more times, then to the one that helped show other servers' ads more.</p>
<h2>Weekly update</h2>
<p>Every week Merchant posts a short update with the same graph in your partner channel.</p>
<h2>How activity is measured</h2>
<p>Merchant <b>counts</b> messages per server per day. It never reads, stores or logs what anyone writes, and it ignores bots and DMs. It keeps the last 30 days of daily totals and uses the 7-day average. It also records how many members are online when it checks your link. This needs only the standard (non-privileged) Server Messages event.</p>
"""

BODY["invites"] = """
<p class="lead">A leaderboard of who brought in the most people, including the vanity link.</p>
<h2>/invites</h2>
<p>Shows the top inviters with a graph, how many links and people each has, and their share of all joins. The vanity link appears as its own row when your server has one. Links made by bots (tickets, welcome bots) are left out of the ranking.</p>
<img class="shot" src="assets/img/chart-invites.png" alt="Example invite leaderboard graph">
<h2>/invites @someone</h2>
<p>Shows one person: how many links they made, how many people joined through them, their rank, their best link, and unused links.</p>
<h2>Good to know</h2>
<ul>
  <li>It needs the <b>Manage Server</b> permission to read your invite list.</li>
  <li>It counts invite links that <b>still exist</b>. Deleted or expired links aren't counted.</li>
  <li>"Joined" is how many times a link was used, so people who left or rejoined are included.</li>
  <li>Results are cached for about 30 seconds, so asking repeatedly is fine.</li>
</ul>
"""

BODY["boosts"] = """
<p class="lead">Two free ways to get your ad seen more. They're the same for everyone, and nobody can pay for them.</p>
<h2>Bump</h2>
<p>Run <code>/partner bump</code> (or press <b>Bump ✦</b> on the panel) once every <b>12 hours</b>. For the next <b>6 hours</b> your ad is <b>twice as likely</b> to be picked. Your server has to be live in the network first.</p>
<div class="callout">A bump changes the odds, not the rules. Blocks, the 7-day no-repeat rule, NSFW and vibe still apply.</div>
<h2>Partner of the week</h2>
<p>Every week Merchant picks the server whose ad reached the most different servers in the last 7 days (the top of <code>/partner top</code>). For the next week its ad:</p>
<ul>
  <li>shows a <b>👑 partner of the week</b> badge</li>
  <li>is <b>1.5&times;</b> as likely to be picked</li>
</ul>
<p>The winner gets a message in its partner channel.</p>
"""

BODY["safety"] = """
<p class="lead">What Merchant will and won't do, so you can trust it in your channel.</p>
<h2>Channels only, never DMs</h2>
<p>Merchant never contacts anyone by direct message. Everything happens in the channel you chose.</p>
<h2>NSFW servers must tag themselves</h2>
<p>NSFW servers have to turn on the NSFW tag. NSFW servers only match with other NSFW servers, and the other way round. If Discord marks a server as age-restricted, the tag has to stay on. A server that hides being NSFW can be removed from the network.</p>
<h2>Blocks work both ways</h2>
<p><code>/partner block &lt;id or invite&gt;</code> stops their ads appearing in your channel and yours appearing in theirs.</p>
<h2>Review and reports</h2>
<ul>
  <li>Ads are approved automatically, but every new or edited ad is posted to the owner's review channel.</li>
  <li>The owner can remove an ad; the server is told why.</li>
  <li>Anyone can report an ad with the <b>Report</b> button.</li>
</ul>
<h2>Automatic safety nets</h2>
<ul>
  <li>Links, invites and pings are stripped from ads.</li>
  <li>If Merchant can't post in a server's channel three times in a row, that server leaves the network and is told why.</li>
  <li>If a link is dead when its turn comes, Merchant replaces it and posts the ad anyway.</li>
</ul>
<h2 id="fair-play">Fair play</h2>
<p>Partnering only works if every server shows the ads it receives. These rules keep it fair, and you accept them when you join.</p>
<ul>
  <li><b>Your partner channel stays public.</b> Everyone must be able to see it and read its history. Hiding or deleting it pauses your server at once.</li>
  <li><b>Ads stay up for their turn.</b> An ad stays until the next one replaces it, and never has to stay longer than a day. If you don't want an ad, press <b>Report</b> instead of deleting it. Deleting an ad you reported is fine.</li>
  <li><b>Strikes.</b> Deleting an ad early, or leaving (or deleting the channel) within a day of receiving an ad, gives a strike. Merchant tells you in your partner channel. <b>3 strikes in 30 days pause your server for 7 days.</b></li>
  <li><b>No hopping in and out.</b> After leaving, or removing Merchant, you wait a day before joining again, or a week if you left 3 times in 30 days.</li>
  <li><b>Ads are checked.</b> Scams (free Nitro, prizes to claim, crypto giveaways), selling members or boosts, invite rewards and join-for-join are blocked before an ad goes live. Adult content is only allowed for servers tagged NSFW.</li>
  <li><b>Give as much as you get.</b> A server whose ad is shown much more often than it shows others' ads is picked less often. Servers that show more are picked more.</li>
  <li><b>If Merchant can't post to you,</b> your ad stops being shown elsewhere until it can.</li>
</ul>
<p><code>/partner stats</code> shows how many ads were deleted early and how many strikes your server has.</p>
<h2>What Merchant never does</h2>
<ul>
  <li>It never reads, stores or logs message content. Activity is counted, nothing more.</li>
  <li>It never needs privileged intents for the partner network.</li>
  <li>It never sells data, and nobody can pay for more visibility.</li>
  <li>It only deletes its own messages.</li>
</ul>
<p>Read the full <a href="privacy.html">privacy policy</a> and <a href="terms.html">terms</a>.</p>
"""


# =====================================================================================================================
# Shared pieces
# =====================================================================================================================


# =====================================================================================================================
# Shared pieces
# =====================================================================================================================
SUPPORT = "https://discord.gg/6nhC9VEpPJ"
URL = "https://usesailor.vercel.app"
ADD_SAILOR = "https://discord.com/oauth2/authorize?client_id=1580092483399065692&amp;permissions=1375866055894&amp;scope=bot%20applications.commands"
ADD_MERCHANT = "https://discord.com/oauth2/authorize?client_id=1397093516198412308&amp;permissions=84993&amp;scope=bot%20applications.commands"

GLYPH = {
    "security": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 21.5s7.5-3.6 7.5-9.5V5.4L12 2.5 4.5 5.4V12c0 5.9 7.5 9.5 7.5 9.5z"/><path d="M8.8 12l2.2 2.2 4.2-4.4"/></svg>',
    "music": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M9 18V5l12-2v13"/><circle cx="6" cy="18" r="3"/><circle cx="18" cy="16" r="3"/></svg>',
}

# (slug, name, job, live, page, add link, line, what it does)
BOTS = [
    ("sailor", "Sailor", "Everyday utility", True, "sailor.html", ADD_SAILOR,
     "The calm, everyday bot: moderation, roles, logs, giveaways and the small things a server reaches for.",
     ["Moderation with warnings", "Button roles and a starboard", "Logs that say who did it", "Giveaways, polls, reminders"]),
    ("merchant", "Sailor Merchant", "Growth", True, "merchant.html", ADD_MERCHANT,
     "Grows your server: trades ads with servers like yours, keeps your invite link alive, and shows what it brings in.",
     ["A fair partner network", "Self-renewing invite links", "Invite leaderboard", "Chat activity graphs"]),
    ("security", "Sailor Security", "Protection", False, "roadmap.html#security", None,
     "Stops raids and nukes, then puts back what was deleted.",
     ["Anti-nuke that restores", "Paused invites during raids", "Scam and hacked-account checks", "A server check-up"]),
    ("music", "Sailor Music", "Music", False, "roadmap.html#music", None,
     "Music and radio for your voice channels.",
     ["24/7 internet radio", "SoundCloud and audio links", "Queue, skip, loop"]),
]


def pfp(slug, size=52):
    if slug in ("sailor", "merchant"):
        return f'<img src="assets/img/{slug}-pfp-128.webp" width="{size}" height="{size}" alt="">'
    return f'<span class="glyph">{GLYPH[slug]}</span>'


def status(live):
    return '<span class="status live">Live</span>' if live else '<span class="status">Coming later</span>'


def head(title, desc, path=""):
    return f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{title}</title>
  <meta name="description" content="{desc}">
  <meta name="theme-color" content="#0b0912">
  <meta property="og:type" content="website">
  <meta property="og:title" content="{title}">
  <meta property="og:description" content="{desc}">
  <meta property="og:image" content="{URL}/assets/img/og.png">
  <meta property="og:url" content="{URL}/{path}">
  <meta name="twitter:card" content="summary_large_image">
  <link rel="icon" href="assets/img/favicon.svg" type="image/svg+xml">
  <link rel="apple-touch-icon" href="assets/img/mark.svg">
  <link rel="stylesheet" href="assets/css/style.css">
</head>
<body>"""


NAV = [("index.html#family", "Bots", "home"), ("commands.html", "Commands", "commands"), ("docs.html", "Docs", "docs"),
       ("roadmap.html", "Roadmap", "roadmap"), (SUPPORT, "Support", "")]


def header(current=""):
    items = "\n".join(
        f'          <li><a href="{href}"{" aria-current=\"page\"" if key and key == current and key != "home" else ""}>{label}</a></li>'
        for href, label, key in NAV)
    return f"""
  <a class="skip" href="#main">Skip to content</a>
  <header class="site">
    <div class="nav">
      <a class="brand" href="index.html" aria-label="The Sailor bots, home"><img src="assets/img/mark.svg" width="30" height="30" alt=""> <span>Sailor <span class="muted">bots</span></span></a>
      <button class="menu-btn" aria-expanded="false" aria-controls="nav-list">Menu</button>
      <nav aria-label="Main">
        <ul id="nav-list">
{items}
          <li><a class="btn btn-primary btn-sm" href="index.html#family">Add a bot</a></li>
        </ul>
      </nav>
    </div>
  </header>"""


def footer():
    bots = "\n".join(
        f'          <li><a href="{page}">{name}</a>{"" if live else "<span class=\"soon\">later</span>"}</li>'
        for _, name, _, live, page, _, _, _ in BOTS)
    return f"""
  <footer class="site">
    <div class="wrap">
      <div class="foot-cols">
        <div class="foot-brand">
          <a class="brand" href="index.html"><img src="assets/img/mark.svg" width="36" height="36" alt=""> <span>Sailor <span class="muted">bots</span></span></a>
          <p>A small family of calm Discord bots. One prefix, one help, never two replies. Smooth sailing. ☾</p>
        </div>
        <div><h4>Bots</h4><ul>
{bots}
        </ul></div>
        <div><h4>Learn</h4><ul>
          <li><a href="commands.html">Commands</a></li>
          <li><a href="docs.html">Merchant docs</a></li>
          <li><a href="roadmap.html">Roadmap</a></li>
          <li><a href="{SUPPORT}">Support server</a></li>
        </ul></div>
        <div><h4>Legal</h4><ul>
          <li><a href="privacy.html">Privacy</a></li>
          <li><a href="terms.html">Terms</a></li>
        </ul></div>
      </div>
      <div class="foot-base"><span>© <span id="year">2026</span> the Sailor bots</span><span>Not affiliated with Discord.</span></div>
    </div>
  </footer>
  <script src="assets/js/main.js"></script>
</body>
</html>
"""


def write(name, html):
    with open(os.path.join(SITE, name), "w") as f:
        f.write(html)


# =====================================================================================================================
# Discord mocks: the features shown working, not described
# =====================================================================================================================
def msg(name, body, *, bot=False, time="Today at 21:04", av=None):
    """One Discord message. `av` is a bot slug (its avatar) or a user class like u1."""
    if av in ("sailor", "merchant"):
        face = f'<img class="pfp" src="assets/img/{av}-pfp-128.webp" width="38" height="38" alt="">'
    else:
        face = f'<span class="pfp {av or "u1"}">{name[0]}</span>'
    tag = '<span class="app">APP</span>' if bot else ""
    cls = ' class="lav"' if bot else ""
    return f"""<div class="msg">{face}<div><div class="who"><b{cls}>{name}</b>{tag}<time>{time}</time></div>{body}</div></div>"""


HERO_MOCK = '<div class="dc float" aria-label="Example: a button role panel and Sailor\'s private reply">' + msg("Sailor", """
  <div class="dc-card"><h4>Pick a colour</h4><div class="sub">one role from this panel at a time</div>
    <div class="btns"><span class="b">🌸 Pink</span><span class="b on">🌙 Lavender</span><span class="b">⭐ Moon</span><span class="b">🌊 Sea</span></div></div>""",
    bot=True, av="sailor") + """
  <div class="msg" style="margin-top:14px"><span></span><div><div class="dc-card good"><div>✓ you now have <span class="mention">@Lavender</span> instead of <span class="mention">@Pink</span></div></div>
    <div class="eph">Only you can see this</div></div></div>
</div>"""

T_LOGS = '<div class="dc bare">' + msg("Sailor", """<div class="dc-card bad"><h4>timed out</h4>
  <div><span class="mention">@Sam</span> for 10 minutes · by <span class="mention">@Alex</span></div><div class="sub">reason: spamming invites</div></div>
  <div class="dc-card good"><h4>joined</h4><div><span class="mention">@Mia</span> · member #1,204</div><div class="sub">account made 3 days ago ⚠</div></div>""",
    bot=True, av="sailor", time="21:12") + "</div>"

T_AR = '<div class="dc bare">' + msg("Mia", "where are the rules?", av="u2", time="21:15") + \
    msg("Sailor", 'Hi <span class="mention">@Mia</span>, the rules are in <span class="mention">#rules</span> ☾', bot=True, av="sailor", time="21:15") + "</div>"

T_STAR = '<div class="dc bare">' + msg("Sailor", """<div class="dc-card moon"><div class="sub">Sam in #photos</div>
  <div style="margin:4px 0 0">what a sunset tonight 🌅</div><div class="sub" style="margin-top:8px">⭐ 7</div>
  <div class="btns"><span class="b">Jump to message</span></div></div>""", bot=True, av="sailor", time="20:58") + "</div>"

T_POST = '<div class="dc bare">' + msg("Sailor", """<div class="sub" style="color:var(--dc-muted);font-size:.78rem">preview · this is how it will look in #announcements</div>
  <div class="dc-card pink"><h4>Movie night is back 🍿</h4><div>Friday 9 pm in the cinema voice channel. Bring snacks, vote for the film below.</div></div>
  <div class="btns"><span class="b green">Send</span><span class="b">Edit</span><span class="b">Cancel</span></div>
  <div class="eph">Only you can see this</div>""", bot=True, av="sailor", time="19:40") + "</div>"

T_GW = '<div class="dc bare">' + msg("Sailor", """<div class="dc-card"><h4>🎉 Nitro Classic</h4>
  <div>2 winners · ends <b>in 2 days</b></div><div class="sub">needs 50 messages · boosters get 3 entries</div>
  <div class="btns"><span class="b primary">Enter 🎉 · 48</span></div></div>""", bot=True, av="sailor", time="18:02") + "</div>"

T_MOD = '<div class="dc bare">' + msg("Alex", "<code>;warn @Sam no invite links please</code>", av="u1", time="21:20") + \
    msg("Sailor", """<div class="dc-card good">✓ warned <span class="mention">@Sam</span> · that's their 2nd warning</div>""",
        bot=True, av="sailor", time="21:20") + "</div>"

AD_MOCK = '<div class="dc" aria-label="Example partner ad posted by Sailor Merchant">' + msg("Sailor Merchant", """
  <div class="dc-card"><div class="sub">partner ad · ~320 members</div><h4 style="margin-top:4px">Moon Club · cozy nights, big movie energy</h4>
  <div>A friendly community for gamers who love late-night voice chats, movie nights and zero drama.</div>
  <div class="sub" style="margin-top:8px">gaming · chill · English · non-toxic</div>
  <div class="btns"><span class="b green">Join</span><span class="b">Report</span></div></div>""", bot=True, av="merchant") + "</div>"

FAMILY_MOCK = '<div class="dc" aria-label="Two Sailor bots in one server, and only one answers">' + \
    msg("Mia", "<code>;ping</code>", av="u2", time="21:30") + \
    msg("Sailor", """<div class="dc-card"><h4>☾ the Sailor bots here</h4>
  <div>Sailor · 41 ms · answering the basics</div><div>Sailor Merchant · 44 ms · partners and invites</div>
  <div class="sub" style="margin-top:6px">one prefix, one help, one reply</div></div>""", bot=True, av="sailor", time="21:30") + \
    '<div class="typing" style="margin:12px 0 0 50px">Sailor Merchant stays quiet ✓</div></div>'


HERO_STACK = '<div class="stack">' + HERO_MOCK.replace('class="dc float"', 'class="dc float"') + \
    '<div class="dc float late" aria-label="Example: a partner ad from Sailor Merchant">' + msg("Sailor Merchant", """
  <div class="dc-card"><div class="sub">partner ad · ~320 members</div><h4 style="margin-top:4px">Moon Club · cozy nights</h4>
  <div class="btns"><span class="b green">Join</span><span class="b">Report</span></div></div>""", bot=True, av="merchant", time="21:06") + "</div></div>"

AD_TILE = '<div class="dc bare">' + msg("Sailor Merchant", """<div class="dc-card"><div class="sub">partner ad · ~320 members</div>
  <h4 style="margin-top:4px">Moon Club · cozy nights, big movie energy</h4><div>Late-night voice chats, movie nights and zero drama.</div>
  <div class="btns"><span class="b green">Join</span><span class="b">Report</span></div></div>""", bot=True, av="merchant", time="21:04") + "</div>"

T_INV = '<div class="dc bare">' + msg("Sailor Merchant", """<div class="dc-card moon"><h4>invite leaderboard</h4>
  <div>1. <span class="mention">@Sam</span> · 48 joins</div><div>2. <span class="mention">@Mia</span> · 31 joins</div><div>3. vanity link · 27 joins</div>
  <div class="sub" style="margin-top:6px">this week · 106 new members</div></div>""", bot=True, av="merchant", time="20:30") + "</div>"


FINAL = f"""<section class="landfall">
      <div class="wrap">
        <div class="setting" aria-hidden="true"><span class="orb"></span><span class="line"></span><span class="reflect"></span></div>
        <h2>Smooth sailing.</h2>
        <p>Add the bots your server needs and type <code>;help</code>. That's the whole setup.</p>
        <div class="cta"><a class="btn btn-primary" href="{ADD_SAILOR}">Add Sailor</a><a class="btn btn-ghost" href="{ADD_MERCHANT}">Add Sailor Merchant</a><a class="btn btn-ghost" href="{SUPPORT}">Ask in the support server</a></div>
      </div>
    </section>"""


# =====================================================================================================================
# Home: a night voyage
# =====================================================================================================================
def mate(slug, name, job, live, page, add, line, points):
    if slug in ("sailor", "merchant"):
        face = f'<img src="assets/img/{slug}-pfp.webp" width="256" height="256" loading="lazy" alt="{name}\'s avatar">'
    else:
        face = GLYPH[slug]
    state = "Live" if live else "On the horizon"
    go = f'<a class="go" href="{page}">{"Meet " + name if live else "Read the plan"}</a>'
    return f"""        <article class="mate{'' if live else ' later'}" id="bot-{slug}">
          <div class="portrait">{face}</div><span class="state">{state}</span>
          <h3>{name}</h3>
          <span class="job">{job.lower()}</span>
          <p>{line}</p>
          {go}
        </article>"""


# (key, name, which bot, channel, one line, the mock)
FEATURES = [
    ("roles", "Button roles", "Sailor", "roles", "Members pick their own roles. One from a set, as many as they like, or add-only for verification.", HERO_MOCK.replace('class="dc float"', 'class="dc bare"')),
    ("logs", "Logs that name names", "Sailor", "mod-logs", "Bans, kicks, timeouts and role changes, each with who did it and why. Never what anyone wrote.", T_LOGS),
    ("partners", "Partner ads", "Sailor Merchant", "partners", "Trade ads with servers like yours, matched by size, topic and language, with fair-play rules for everyone.", AD_TILE),
    ("posts", "Posts", "Sailor", "announcements", "A short form and a private preview, then Send. For rules, events and announcements.", T_POST),
    ("replies", "Automatic replies", "Sailor", "general", "Answer the same question once and never again. Matches whole words, so it doesn't fire by accident.", T_AR),
    ("stars", "A starboard", "Sailor", "starboard", "The messages people loved, kept in one channel with a link back.", T_STAR),
    ("invites", "Who brought whom", "Sailor Merchant", "invites", "An invite leaderboard that counts your vanity link too, and graphs of chat activity.", T_INV),
    ("giveaways", "Giveaways", "Sailor", "giveaways", "Entry requirements, extra entries for boosters, edits and rerolls.", T_GW),
    ("mod", "Moderation", "Sailor", "general", "Ban, kick, timeout, purge, lock and warnings, with errors that say exactly what's missing.", T_MOD),
]


def home():
    crew = "\n".join(mate(*b) for b in BOTS)
    items = "\n".join(
        f"""            <li><button role="tab" data-k="{k}" data-ch="{ch}" aria-selected="{'true' if i == 0 else 'false'}" tabindex="{0 if i == 0 else -1}" aria-controls="pane-{k}">
              <span class="fname">{n}</span><span class="fbot">{b}</span><span class="fdesc">{d}</span></button></li>"""
        for i, (k, n, b, ch, d, _) in enumerate(FEATURES))
    panes = "\n".join(
        f"""              <div class="pane{' on' if i == 0 else ''}" id="pane-{k}" data-k="{k}" role="tabpanel">{mock}</div>"""
        for i, (k, _, _, _, _, mock) in enumerate(FEATURES))
    return head("The Sailor bots · calm Discord bots, one job each",
                "A small family of calm Discord bots: Sailor for everyday moderation and tools, Sailor Merchant for growth, with Security and Music on the way. One prefix, one help, never two replies.") + header("home") + f"""
  <main id="main">
    <section class="voyage" aria-label="Introduction">
      <canvas id="sea" aria-hidden="true"></canvas>
      <div class="wrap">
        <h1><span>Smooth</span><span>sailing.</span></h1>
        <p class="lead">A small crew of calm Discord bots, each with one job. Add the ones your server needs. They share a prefix and a help menu, and they never talk over each other.</p>
        <div class="cta">
          <a class="btn btn-primary" href="#crew">Meet the crew</a>
          <a class="btn btn-ghost" href="commands.html">See every command</a>
        </div>
      </div>
      <span class="scroll-hint" aria-hidden="true">scroll to set sail</span>
    </section>

    <section id="crew">
      <div class="wrap">
        <div class="section-head">
          <h2>The crew</h2>
          <p>None of them is the main one. Each has one job and asks only for the permissions that job needs, so you can add one, two, or all of them.</p>
        </div>
        <div class="crew">
{crew}
        </div>
      </div>
    </section>

    <section id="work">
      <div class="wrap work">
        <div>
          <div class="section-head" style="margin-bottom:32px">
            <h2>Watch them work</h2>
            <p>Pick something. This is how it looks in your server, down to the buttons.</p>
          </div>
          <ul class="features" role="tablist" aria-label="Features">
{items}
          </ul>
          <p class="muted" style="margin-top:22px">Plus sticky notes, welcome cards, polls, reminders, AFK and the server and member lookups. <a href="commands.html">All 83 commands</a></p>
        </div>
        <div class="window" aria-live="polite">
          <div class="frame">
            <div class="bar"><span class="hash">#</span><b id="win-channel">roles</b></div>
            <div class="panes">
{panes}
            </div>
          </div>
        </div>
      </div>
    </section>

    <section id="together">
      <div class="wrap split">
        <div>
          <h2>Two bots, one answer</h2>
          <p class="lead">Most servers run bots that clash. The Sailor bots know about each other, so adding another never doubles anything.</p>
          <ul class="quiet-list">
            <li><b>Shared commands answer once.</b> <code>;ping</code> or <code>;serverinfo</code> get one reply, and the <code>/</code> menu lists each command once.</li>
            <li><b>The prefix is shared.</b> Change it with any of them and the rest follow.</li>
            <li><b>Help is shared.</b> <code>;help</code> shows every Sailor bot you have, as if they were one.</li>
          </ul>
        </div>
        <div>{FAMILY_MOCK}</div>
      </div>
    </section>

    <section id="never">
      <div class="wrap">
        <div class="section-head"><h2>What they won't do</h2></div>
        <ul class="never">
          <li><s>Ask for Administrator</s><p>Each bot asks only for what its job needs, and you can read the list before you add it.</p></li>
          <li><s>Keep what people write</s><p>No message logs and no snipe. Logs say who did what, never the words.</p></li>
          <li><s>Message your members</s><p>Everything happens in your channels. Personal replies are visible only to the person who asked.</p></li>
          <li><s>Lock the basics behind a paywall</s><p>Everything here is free, and there's nothing to unlock.</p></li>
          <li><s>Sell reach</s><p>In Merchant's partner network nobody can pay to be shown more.</p></li>
        </ul>
      </div>
    </section>

    <section id="speed">
      <div class="wrap">
        <div class="section-head">
          <h2>Quick, and honest about it</h2>
          <p>The bots' own work takes under a millisecond. Nearly all the time you wait is the trip to Discord and back, so that's what gets measured: every command is timed from your message to the reply, and the slow ones are fixed each week.</p>
        </div>
        <div class="tide-line" aria-hidden="true">
          <svg viewBox="0 0 1000 90" preserveAspectRatio="none">
            <path d="M0 60 C 120 20, 260 20, 420 52 S 470 58, 480 45 S 520 40, 540 52 C 700 84, 860 30, 1000 44" fill="none" stroke="#8f84c4" stroke-width="1.5" stroke-dasharray="4 7"/>
            <circle cx="480" cy="45" r="7" fill="#ffe9a8"/><circle cx="480" cy="45" r="20" fill="rgba(255,233,168,.15)"/>
          </svg>
        </div>
        <div class="tide-legend"><span>your message travels to Discord, then to the bot</span><span><b>the bot's part: under 1 ms</b></span><span>the reply travels back to you</span></div>
      </div>
    </section>

    <section id="faq">
      <div class="wrap faq">
        <div class="section-head"><h2>Questions</h2></div>
        <details><summary>Is it free?</summary><p>Yes, all of it. There's no premium tier.</p></details>
        <details><summary>Which bot should I add?</summary><p>Whichever jobs your server needs. Sailor for everyday moderation and tools, Sailor Merchant to grow with partner ads and invite tracking, or both. They work alone or together.</p></details>
        <details><summary>Will two of them answer the same command?</summary><p>No. Exactly one answers each shared command, and the <code>/</code> menu lists it once. If that bot goes offline, another takes over within a few minutes.</p></details>
        <details><summary>What's the prefix?</summary><p><code>;</code> by default. Change it with <code>;prefix set</code> and every Sailor bot in your server uses the new one. Slash commands always work, and mentioning a bot always reaches that bot.</p></details>
        <details><summary>Why does logging need View Audit Log?</summary><p>That's how Sailor can say who banned, kicked or timed someone out, and why. Without it, logs still show joins and leaves.</p></details>
        <details><summary>Who makes them?</summary><p>An independent project, not affiliated with Discord. Ideas and questions are welcome in the <a href="{SUPPORT}">support server</a>.</p></details>
      </div>
    </section>

    {FINAL}
  </main>
  <script src="assets/js/sea.js"></script>""" + footer()


# =====================================================================================================================
# Sailor: the everyday bot
# =====================================================================================================================
def sailor_page():
    groups = [c for c in CATALOG.ALL if c.bot in ("general", "family") and not c.owner_only]
    blocks = "\n".join(
        f"""          <a class="card reveal" href="commands.html#{c.key}"><h3>{c.label}</h3><p>{c.blurb}. <span class="muted">{len(c.commands)} commands</span></p></a>"""
        for c in groups)
    return head("Sailor · the calm everyday Discord bot",
                "Moderation, button roles, logs, auto-responders, a starboard, giveaways and the small things, in one calm bot.",
                "sailor.html") + header("sailor") + f"""
  <main id="main">
    <section class="hero">
      <div class="wrap hero-grid">
        <div>
          <span class="eyebrow">the everyday one</span>
          <h1>Everything your server reaches for</h1>
          <p class="lead">Moderation, button roles, logs, auto-responders, a starboard, giveaways, welcome cards and the little helpers, in one calm bot that never gets in the way.</p>
          <div class="cta"><a class="btn btn-primary" href="{ADD_SAILOR}">Add Sailor to Discord</a><a class="btn btn-ghost" href="commands.html">Every command</a></div>
          <ul class="promises"><li>Type <code>;help</code> to start</li><li>Slash or <code>;</code>, your choice</li></ul>
        </div>
        <div class="hero-art">{HERO_MOCK}</div>
      </div>
    </section>
    <section style="padding-top:40px">
      <div class="wrap">
        <div class="section-head reveal"><h2>Grouped the way ;help shows it</h2></div>
        <div class="grid grid-3">
{blocks}
        </div>
      </div>
    </section>
    <section>
      <div class="wrap">
        <div class="section-head reveal"><h2>Three things worth doing first</h2></div>
        <ol class="steps" style="grid-template-columns:repeat(3,minmax(0,1fr))">
          <li class="card"><h3>Turn on logs</h3><p><code>;logs set #mod-logs</code>. Give Sailor <b>View Audit Log</b> so it can say who did what.</p></li>
          <li class="card"><h3>Make a role panel</h3><p><code>;buttonroles create #roles Pick a colour</code>, then add roles with <code>;buttonroles add</code>.</p></li>
          <li class="card"><h3>Greet new members</h3><p><code>;welcome set #welcome Welcome {{user}}!</code> and check it with <code>;welcome test</code>.</p></li>
        </ol>
      </div>
    </section>
    {FINAL}
  </main>""" + footer()


# =====================================================================================================================
# Sailor Merchant: growth
# =====================================================================================================================
def merchant_page():
    features = [
        ("Matching that makes sense", "Servers are matched by size, topics, region, time zone, language and vibe, so your ad lands in front of people who'd actually join."),
        ("A link that keeps working", "Merchant creates your invite, adds the Join button, checks it regularly and replaces it if it breaks. You never paste a link."),
        ("Results you can see", "Daily reach, joins from your ads, a ranking board and a weekly update with a graph, posted in your channel."),
        ("One ad at a time", "When a new partner ad arrives, the previous one is removed, so your partner channel never turns into a wall of ads."),
        ("Fair play, enforced", "Partner channels stay public, ads stay up for their turn, scams are blocked and servers that take without giving are shown less."),
        ("Invites and activity", "An invite leaderboard including your vanity link, and message activity graphs. It counts messages, never reads them."),
    ]
    feat = "\n".join(f'          <article class="card reveal"><h3>{t}</h3><p>{d}</p></article>' for t, d in features)
    return head("Sailor Merchant · grow your Discord server, fairly",
                "Sailor Merchant trades your server's ad with matching servers, keeps your invite link alive and shows what it brings in.",
                "merchant.html") + header("merchant") + f"""
  <main id="main">
    <section class="hero">
      <div class="wrap hero-grid">
        <div>
          <span class="eyebrow">the growth one</span>
          <h1>Partnerships on autopilot</h1>
          <p class="lead">Merchant trades your server's ad with servers like yours, keeps your invite link alive, and shows you who it brought in. Setup takes about two minutes.</p>
          <div class="cta"><a class="btn btn-primary" href="{ADD_MERCHANT}">Add Sailor Merchant</a><a class="btn btn-ghost" href="getting-started.html">Read the setup guide</a></div>
        </div>
        <div class="hero-art float">{AD_MOCK}</div>
      </div>
    </section>
    <section style="padding-top:40px">
      <div class="wrap">
        <div class="section-head reveal"><h2>A partnership manager without the busywork</h2></div>
        <div class="grid grid-3">
{feat}
        </div>
      </div>
    </section>
    <section>
      <div class="wrap">
        <div class="section-head reveal"><h2>Live in about two minutes</h2><p>The panel walks you through it one step at a time.</p></div>
        <ol class="steps">
          <li class="card"><h3>Open the panel</h3><p>Run <code>/partner panel</code>. You need Manage Server.</p></li>
          <li class="card"><h3>Pick a channel</h3><p>A public channel where partner ads appear, and how often.</p></li>
          <li class="card"><h3>Write your ad</h3><p>A title, a description and an optional banner. Links and pings are removed for you.</p></li>
          <li class="card"><h3>Join the network</h3><p>The first partner ad arrives within a couple of minutes.</p></li>
        </ol>
      </div>
    </section>
    <section>
      <div class="wrap">
        <div class="section-head reveal"><h2>See what's working</h2><p>Merchant draws its own graphs and posts them in Discord. Sample data shown.</p></div>
        <div class="grid grid-2">
          <figure class="reveal"><img class="shot" src="assets/img/chart-stats.png" width="900" height="420" loading="lazy" alt="Bar chart of how many times an ad was shown each day over two weeks"><figcaption><code>/partner stats</code> · reach for every day, also in the weekly update.</figcaption></figure>
          <figure class="reveal"><img class="shot" src="assets/img/chart-ranking.png" width="900" height="348" loading="lazy" alt="Ranking board of five servers by reach"><figcaption><code>/partner top</code> · the network ranking board.</figcaption></figure>
        </div>
        <p class="muted" style="margin-top:28px">Everything else is in the <a href="docs.html">Merchant docs</a>.</p>
      </div>
    </section>
    <section class="final">
      <div class="wrap"><div class="card reveal">
        <h2>Grow, fairly</h2>
        <p>Add Merchant, open <code>/partner panel</code>, write your ad.</p>
        <div class="cta"><a class="btn btn-primary" href="{ADD_MERCHANT}">Add Sailor Merchant</a><a class="btn btn-ghost" href="docs.html">Read the docs</a></div>
      </div></div>
    </section>
  </main>""" + footer()


# =====================================================================================================================
# Commands: read straight from the bots' own catalog, so the site can't drift from the bots
# =====================================================================================================================
def _load_catalog():
    import importlib.util
    path = os.path.join(SITE, "..", "sailor-core", "sailor_core", "catalog.py")
    spec = importlib.util.spec_from_file_location("sailor_catalog", path)
    module = importlib.util.module_from_spec(spec)
    import sys
    sys.modules[spec.name] = module                  # dataclasses look their module up while it loads
    spec.loader.exec_module(module)
    return module


CATALOG = _load_catalog()
OWNER_NAME = {"family": "every Sailor bot", "general": "Sailor", "merchant": "Sailor Merchant"}


def esc(text):
    return text.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def md(text):
    """The catalog's little bit of markdown: **bold** and `code`."""
    text = esc(text).replace("{p}", ";")
    text = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", text)
    return re.sub(r"`(.+?)`", r"<code>\1</code>", text)


def commands_page():
    cats = [c for c in CATALOG.ALL if not c.owner_only]
    total = sum(len(c.commands) for c in cats)
    blocks = []
    for c in cats:
        rows = "\n".join(
            f"""            <div class="cmd" data-s="{esc((cmd.name + ' ' + cmd.note + ' ' + c.label).lower())}"><span class="name">/{esc(cmd.name)}</span><span class="note">{md(cmd.note) or "&nbsp;"}<span class="ex">;{esc(cmd.example)}</span></span><span class="perm">{esc(cmd.who)}</span></div>"""
            for cmd in c.commands)
        blocks.append(f"""        <div class="cat" id="{c.key}" data-bot="{c.bot}">
          <div class="cat-head"><h2>{c.label}</h2><span class="by">{c.blurb} · {OWNER_NAME[c.bot]}</span></div>
          <div class="cmd-list">
{rows}
          </div>
        </div>""")
    blocks = "\n".join(blocks)
    return head("Commands · Sailor", f"All {total} commands of the Sailor bots, with examples and who can use them.", "commands.html") + header("commands") + f"""
  <main id="main">
    <section class="hero" style="padding-bottom:40px">
      <div class="wrap">
        <span class="eyebrow">{total} commands, four jobs</span>
        <h1>Every command, with an example</h1>
        <p class="lead">Each one works as a slash command and with the <code>;</code> prefix, as in the grey example under it. In Discord, <code>;help</code> shows the same list, and <code>;help ban</code> explains one.</p>
      </div>
    </section>
    <section style="padding-top:0">
      <div class="wrap">
        <div class="cmd-tools">
          <input id="cmd-search" type="search" placeholder="Search commands…" aria-label="Search commands" autocomplete="off">
          <button class="filter" data-f="all" aria-pressed="true">All</button>
          <button class="filter" data-f="general" aria-pressed="false">Sailor</button>
          <button class="filter" data-f="merchant" aria-pressed="false">Merchant</button>
          <button class="filter" data-f="family" aria-pressed="false">Every bot</button>
        </div>
        <p class="empty" id="cmd-empty">No command matches that. Try a shorter word.</p>
{blocks}
      </div>
    </section>
  </main>""" + footer()


# =====================================================================================================================
# Roadmap
# =====================================================================================================================
PLANS = {
    "sailor": ("Live. Recently added: button roles, logs, auto-responders, a starboard, sticky notes and the post builder.", [
        "<b>Next</b>: a case system for moderation, with notes and temporary bans", "<b>Next</b>: reaction-free verification panels"]),
    "merchant": ("Live. The partner network, invite leaderboard and activity graphs all work today.", [
        "<b>Next</b>: clearer weekly updates", "<b>Next</b>: more ways to describe your server for better matches"]),
    "security": ("Most security bots punish after the damage is done. Sailor Security will prevent what it can, and undo what it can't.", [
        "<b>Anti-nuke that restores</b>: rebuilds deleted channels and roles with their permissions",
        "<b>Raids stopped at the door</b> with Discord's own paused invites",
        "<b>Discord AutoMod rules</b>, set up and managed for you", "<b>Hacked-account and scam-link</b> detection",
        "<b>Practice mode</b> for the first week, so nothing is punished by mistake", "<b>A security check-up</b> that scores your server and fixes it with one button"]),
    "music": ("Music in your voice channels, from sources it's allowed to stream.", [
        "<b>24/7 internet radio</b>", "<b>SoundCloud</b> and direct audio links", "<b>Queue</b>, skip, pause, volume and loop", "No YouTube playback"]),
}


def roadmap_page():
    rows = []
    for slug, name, job, live, *_ in BOTS:
        text, points = PLANS[slug]
        lis = "".join(f"<li>{p}</li>" for p in points)
        rows.append(f"""        <article class="road reveal" id="{slug}">
          <div class="road-id"><span class="bot">{pfp(slug, 48)}</span><div><h3>{name}</h3>{status(live)}</div></div>
          <div><p>{text}</p><ul>{lis}</ul></div>
        </article>""")
    rows = "\n".join(rows)
    return head("Roadmap · Sailor", "What's next for Sailor, Sailor Merchant, Sailor Security and Sailor Music.", "roadmap.html") + header("roadmap") + f"""
  <main id="main">
    <section class="hero" style="padding-bottom:40px">
      <div class="wrap">
        <span class="eyebrow">the road ahead</span>
        <h1>What's next</h1>
        <p class="lead">No dates: each bot launches when it's built and tested. Launches are announced first in the <a href="{SUPPORT}">support server</a>.</p>
      </div>
    </section>
    <section style="padding-top:0">
      <div class="wrap">
{rows}
      </div>
    </section>
  </main>""" + footer()


# =====================================================================================================================
# Docs pages (Sailor Merchant)
# =====================================================================================================================
def page(slug, title, desc, body):
    side = "\n".join(f'          <li><a href="{s}.html"{" class=\"on\"" if s == slug else ""}>{t}</a></li>' for s, t, _ in PAGES)
    idx = [s for s, _, _ in PAGES].index(slug)
    nav = ""
    if idx > 0:
        p = PAGES[idx - 1]
        nav += f'<a class="prev" href="{p[0]}.html">{p[1]}</a>'
    if idx < len(PAGES) - 1:
        n = PAGES[idx + 1]
        nav += f'<a class="next" href="{n[0]}.html">{n[1]}</a>'
    return head(f"{title} · Sailor Merchant docs", desc, f"{slug}.html") + header("docs") + f"""
  <main id="main" style="padding-top:20px">
    <div class="wrap docs-layout">
      <aside class="docs-side" aria-label="Documentation">
        <p class="docs-label">Sailor Merchant docs</p>
        <ul>
{side}
        </ul>
        <p class="docs-label" style="margin-top:24px">Everything else</p>
        <ul><li><a href="commands.html">Every command</a></li><li><a href="sailor.html">Sailor</a></li></ul>
      </aside>
      <article class="doc">
        <h1>{title}</h1>
{body}
        <div class="doc-nav">{nav}</div>
      </article>
    </div>
  </main>""" + footer()


def reframe(name):
    """Give a hand-written page (privacy, terms, 404) the shared header and footer, keeping its own content."""
    path = os.path.join(SITE, name)
    html = open(path).read()
    title = re.search(r"<title>(.*?)</title>", html).group(1).replace("Sailor Leagues", "Sailor")
    desc = re.search(r'<meta name="description" content="(.*?)">', html).group(1)
    main = re.search(r"<main.*?</main>", html, re.S).group(0)
    write(name, head(title, desc, name) + header() + "\n  " + main + footer())


def moved(name, to, title):
    """A page that moved: a tiny page that sends visitors on."""
    write(name, f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><title>{title} · Sailor</title>
<meta http-equiv="refresh" content="0; url={to}"><link rel="canonical" href="{URL}/{to}"></head>
<body><p>This page moved to <a href="{to}">{to}</a>.</p></body></html>
""")


if __name__ == "__main__":
    for slug, title, desc in PAGES:
        write(slug + ".html", page(slug, title, desc, BODY[slug]))
    write("index.html", home())
    write("sailor.html", sailor_page())
    write("merchant.html", merchant_page())
    write("commands.html", commands_page())
    write("roadmap.html", roadmap_page())
    moved("tools.html", "sailor.html", "Tools")
    moved("hosting.html", "docs.html", "Hosting")
    for name in ("privacy.html", "terms.html", "404.html"):
        reframe(name)
    print("built", len(PAGES) + 10, "pages")
