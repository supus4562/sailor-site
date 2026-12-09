"""Builds the Sailor website: the home page, the Sailor and roadmap pages, every docs page, and the shared
header and footer on the privacy, terms and 404 pages.

Run it from anywhere:  python3 build.py
Plain Python 3, no packages. It writes static .html files next to this script.
"""
import os
import re

SITE = os.path.dirname(os.path.abspath(__file__))
ADD = "https://discord.com/oauth2/authorize?client_id=1397093516198412308&amp;permissions=84993&amp;scope=bot%20applications.commands"

PAGES = [
 ("docs", "Overview", "Everything Sailor does, in one place."),
 ("getting-started", "Getting started", "Set up in about two minutes."),
 ("your-ad", "Your ad", "What to write, what gets removed, how your link works."),
 ("customize", "Customize", "Colours, highlights, button text and more."),
 ("matching", "Matching and filters", "Topics, region, language, time zone and vibe."),
 ("ranking", "How ads are ranked", "How Sailor picks which ad you see."),
 ("frequency", "Frequency and tidy channel", "How often ads arrive and what Tidy channel does."),
 ("stats", "Stats, graphs and weekly updates", "See how your ad is doing."),
 ("invites", "Invite leaderboard", "Who brought in the most people."),
 ("boosts", "Bump and partner of the week", "Free ways to get seen more."),
 ("tools", "Tools, giveaways and welcome", "Server info, polls, reminders, activity, giveaways and welcome cards."),
 ("commands", "Commands", "Every command, your server's prefix, and /help."),
 ("safety", "Rules and safety", "NSFW, blocks, review and what Sailor never does."),
 ("hosting", "Run your own Sailor", "Self-hosting notes."),
]

BODY = {}

BODY["docs"] = """
<p class="lead">Sailor is a Discord bot that swaps your server's ad with matching servers, keeps your invite link alive, and draws graphs of how it's going. It works in <b>channels only, never DMs</b>.</p>
<div class="grid grid-2 doc-cards">
  <a class="card" href="getting-started.html"><h3>Getting started</h3><p>Add Sailor, pick a channel, write an ad, join the network.</p></a>
  <a class="card" href="your-ad.html"><h3>Your ad</h3><p>What to write, what Sailor removes, and your self-renewing link.</p></a>
  <a class="card" href="customize.html"><h3>Customize</h3><p>Colour, highlights, button text, thumbnail and member count.</p></a>
  <a class="card" href="matching.html"><h3>Matching and filters</h3><p>Topics, region, language, time zone and vibe.</p></a>
  <a class="card" href="ranking.html"><h3>How ads are ranked</h3><p>A plain-language look at how Sailor picks an ad for you.</p></a>
  <a class="card" href="frequency.html"><h3>Frequency and tidy channel</h3><p>Every 2 to 48 hours, one ad at a time, and what <i>Tidy channel: on</i> means.</p></a>
  <a class="card" href="stats.html"><h3>Stats and graphs</h3><p>Reach, trends, the ranking board and weekly updates.</p></a>
  <a class="card" href="invites.html"><h3>Invite leaderboard</h3><p>Top inviters, including the vanity link.</p></a>
  <a class="card" href="boosts.html"><h3>Bump and partner of the week</h3><p>Free ways to get your ad seen more. Nobody can pay for them.</p></a>
  <a class="card" href="tools.html"><h3>Tools, giveaways and welcome</h3><p>Server info, polls, reminders, message activity, giveaways with requirements, and welcome cards.</p></a>
  <a class="card" href="commands.html"><h3>Commands</h3><p>Slash and prefix side by side, your own prefix, and how <code>/help</code> works.</p></a>
  <a class="card" href="safety.html"><h3>Rules and safety</h3><p>NSFW tagging, blocks, review and what Sailor never reads.</p></a>
</div>
<h2>The idea in four lines</h2>
<ol>
  <li>You write one ad for your server. Sailor makes your invite link and adds a <b>Join</b> button.</li>
  <li>Each server chooses one channel where partner ads appear.</li>
  <li>Sailor matches servers by size, interests, region, language and vibe, and posts other servers' ads in your channel while showing yours elsewhere.</li>
  <li>You see how it's going with graphs and a weekly update. Nobody can buy more visibility.</li>
</ol>
"""

BODY["getting-started"] = """
<p class="lead">About two minutes, start to finish. You need the <b>Manage Server</b> permission (or Administrator, which includes it).</p>
<h2>Before you start</h2>
<p>In the channel where partner ads should appear, give Sailor these permissions: <b>View Channel, Send Messages, Embed Links, Read Message History and Create Invite</b>. If Sailor can't post three times in a row, your server leaves the network and is told why.</p>
<p>The partner channel has to be <b>public</b>: everyone in your server must be able to see it and read its history. Sailor won't accept a private channel, and pauses your server if the channel is hidden later. See <a href="safety.html#fair-play">fair play</a>.</p>
<h2>Steps</h2>
<p><b>Add Sailor</b> with the button above, then run <code>/partner panel</code> (or <code>;partner</code>). Until your server has joined, the panel walks you through setup one step at a time. Each step has <b>◂ Back</b> and <b>Next ▸</b> buttons and shows how far you are, like <b>Step 2 of 4</b>.</p>
<ol>
  <li><b>Pick a channel.</b> Choose where other servers' ads will appear, and how often a new one arrives. <b>Next ▸</b> unlocks once a channel is picked.</li>
  <li><b>About your server.</b> Optional. Topics, region, time zone and vibe help Sailor find servers like yours. They only make a match more likely and never block anyone, so skip anything that doesn't fit.</li>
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
  <li>Sailor posts other servers' ads in your channel, and yours in theirs. See <a href="frequency.html">frequency</a> for how often.</li>
  <li>Check <code>/partner stats</code> any time to see your reach.</li>
</ul>
"""

BODY["your-ad"] = """
<p class="lead">One ad per server. Sailor does the link and the button, so you only write words.</p>
<h2>What goes in it</h2>
<ul>
  <li><b>Title</b> (up to 80 characters) and <b>description</b> (20 to 800 characters).</li>
  <li><b>Banner</b> (optional): a direct image link shown big at the bottom.</li>
  <li><b>Area</b> (optional): free text like <code>Texas</code> or <code>UK</code>. Servers in the same area are shown to each other more often.</li>
</ul>
<h2>Don't paste your invite link</h2>
<p>Sailor creates a permanent link for your server and adds a <b>Join</b> button for you. If the link ever expires or gets deleted, Sailor makes a new one by itself and your ad keeps running. <code>/partner link</code> shows it (and lets you make a fresh one).</p>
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
<p>Topics are a preference, not a wall. If no server shares a topic with you, Sailor ignores topics and picks from every other allowed server, closest size first. Your promises always hold, even then: blocks, the 7-day rule, vibe, NSFW matching and any "only match with" switch you turned on.</p>
<h2>Vibe</h2>
<p>Servers pick how rough their chat is. A non-toxic server never gets a fully toxic one. This is about keeping ads suitable, not judging anyone.</p>
"""

BODY["ranking"] = """
<p class="lead">Think of Sailor as a matchmaker. Every so often it chooses one server's ad for your partner channel. It isn't blind and it isn't a strict leaderboard.</p>
<ol>
  <li><b>First, who is off the table.</b> Servers you've blocked (or that blocked you), servers whose ad was in your channel in the last 7 days, and servers whose NSFW tag doesn't match yours. It also keeps the vibe sensible, and sticks to any "only match with" option you switched on.</li>
  <li><b>Then, servers about your size.</b> Within 50 members first, then within 150. If nobody is that close, Sailor widens the search instead of giving up.</li>
  <li><b>Next, who you have the most in common with.</b> Shared topics, the same region, the same language, a similar time zone, the same area, or a chat about as busy as yours each nudge the odds. None are required.</li>
  <li><b>Giving gets you seen.</b> If your server has shown many other ads but yours hasn't been shown much, Sailor tips the odds your way, up to about five times, until it evens out.</li>
  <li><b>Last, a weighted dice roll.</b> Better matches get bigger slices, so great matches win often but not every time. That keeps your channel fresh.</li>
</ol>
<div class="callout"><b>If nobody matches,</b> your channel is never left empty. Sailor picks from everyone still allowed, closest in size first.</div>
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
<p>With Tidy channel <b>on</b> (the default), your partner channel shows <b>one partner ad at a time</b>. When the next ad arrives, Sailor removes the previous one. That keeps the channel clean and stops ads piling up.</p>
<p>With Tidy channel <b>off</b>, old ads stay in the channel until you delete them yourself.</p>
<div class="callout">Sailor only ever deletes <b>its own</b> ad messages. It never touches anyone else's messages.</div>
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
<p>Sailor makes a link just for your partner ads, and that link only ever appears in partner ads. Every few hours Sailor reads how many times it was used, so new uses are people who joined from your ads. This needs the <b>Manage Server</b> permission (Discord only shows invite use counts to it). The panel's <b>Results</b> shows the total too.</p>
<img class="shot" src="assets/img/chart-stats.png" alt="Example stats graph">
<h2>/partner top</h2>
<p>The <b>network ranking</b>: the ten live servers whose ads reached the most different servers in the last 7 days, with your own position highlighted in gold (and added at the bottom if you're outside the top ten). Ties go to the server whose ad was shown more times, then to the one that helped show other servers' ads more.</p>
<h2>Weekly update</h2>
<p>Every week Sailor posts a short update with the same graph in your partner channel.</p>
<h2>How activity is measured</h2>
<p>Sailor <b>counts</b> messages per server per day. It never reads, stores or logs what anyone writes, and it ignores bots and DMs. It keeps the last 30 days of daily totals and uses the 7-day average. It also records how many members are online when it checks your link. This needs only the standard (non-privileged) Server Messages event.</p>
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

BODY["commands"] = """
<p class="lead">Every command works two ways: as a slash command (<code>/partner stats</code>) and with the text prefix (<code>;partner stats</code>). The prefix is <code>;</code> unless your server changed it. This page uses <code>;</code>.</p>
<div class="table-scroll"><table class="cmds">
<thead><tr><th>Slash</th><th>Prefix</th><th>What it does</th></tr></thead>
<tbody>
<tr class="group-row"><td colspan="3">Set up</td></tr>
<tr><td>/partner panel</td><td>;partner</td><td>Open your settings panel (Manage Server)</td></tr>
<tr><td>/partner guide</td><td>;partner guide</td><td>How the network works, step by step</td></tr>
<tr><td>/partner link</td><td>;partner link</td><td>See your partner link, or make a fresh one</td></tr>
<tr><td>/partner bump</td><td>;partner bump</td><td>Double your ad's odds for 6 hours (free, every 12 hours)</td></tr>
<tr class="group-row"><td colspan="3">Your results</td></tr>
<tr><td>/partner stats</td><td>;partner stats</td><td>Reach and a graph</td></tr>
<tr><td>/partner top</td><td>;partner top</td><td>The network ranking board</td></tr>
<tr class="group-row"><td colspan="3">Control</td></tr>
<tr><td>/partner block</td><td>;partner block</td><td>Never show a server's ads here, and never show yours there</td></tr>
<tr><td>/partner unblock</td><td>;partner unblock</td><td>Allow a blocked server again</td></tr>
<tr><td>/partner leave</td><td>;partner leave</td><td>Leave the network and delete your ad</td></tr>
<tr class="group-row"><td colspan="3">Invites</td></tr>
<tr><td>/invites</td><td>;invites</td><td>Leaderboard, or add a member to see one person</td></tr>
<tr class="group-row"><td colspan="3">Tools</td></tr>
<tr><td>/serverinfo</td><td>;serverinfo</td><td>Facts about this server</td></tr>
<tr><td>/userinfo</td><td>;userinfo @someone</td><td>Facts about a member (or you)</td></tr>
<tr><td>/avatar</td><td>;avatar @someone</td><td>Someone's avatar in full size, with download links</td></tr>
<tr><td>/poll</td><td>;poll "question" "a | b | c"</td><td>A Discord poll with 2 to 10 answers, open 1 to 168 hours</td></tr>
<tr><td>/remind me</td><td>;remind 10m drink water</td><td>A reminder in this channel. Also <code>/remind list</code> and <code>/remind cancel</code></td></tr>
<tr><td>/activity show</td><td>;activity @someone</td><td>Messages for the whole server (top chatters, graph) or one member</td></tr>
<tr><td>/activity tracking</td><td>;activity tracking off</td><td>Turn message counting on or off (Manage Server)</td></tr>
<tr class="group-row"><td colspan="3">Giveaways</td></tr>
<tr><td>/giveaway start</td><td>;gw Nitro duration: 1d messages: 50</td><td>Start a giveaway, with optional requirements (Manage Server)</td></tr>
<tr><td>/giveaway edit</td><td>;gw edit 12 ends_in: 2h winners: 3</td><td>Change a running giveaway's prize, time, winners or requirements</td></tr>
<tr><td>/giveaway end</td><td>;gw end 12</td><td>End it now and pick the winners</td></tr>
<tr><td>/giveaway reroll</td><td>;gw reroll 12</td><td>Pick new winners for an ended giveaway</td></tr>
<tr><td>/giveaway cancel</td><td>;gw cancel 12</td><td>Cancel without picking anyone</td></tr>
<tr><td>/giveaway list</td><td>;gw list</td><td>Giveaways running in this server</td></tr>
<tr class="group-row"><td colspan="3">Welcome</td></tr>
<tr><td>/welcome set</td><td>;welcome set #channel</td><td>Turn on welcome cards in a channel (Manage Server)</td></tr>
<tr><td>/welcome show</td><td>;welcome</td><td>See your welcome settings</td></tr>
<tr><td>/welcome test</td><td>;welcome test</td><td>Send a sample welcome for yourself</td></tr>
<tr><td>/welcome off</td><td>;welcome off</td><td>Turn welcome messages off</td></tr>
<tr class="group-row"><td colspan="3">Settings</td></tr>
<tr><td>/prefix show</td><td>;prefix</td><td>See this server's prefix</td></tr>
<tr><td>/prefix set</td><td>;prefix set !</td><td>Change the prefix for this server, 1 to 5 characters with no spaces (Manage Server)</td></tr>
<tr><td>/prefix reset</td><td>;prefix reset</td><td>Go back to the default <code>;</code> (Manage Server)</td></tr>
<tr class="group-row"><td colspan="3">Sailor</td></tr>
<tr><td>/help</td><td>;help</td><td>Everything Sailor can do, one topic per page. <code>;help giveaway</code> opens a topic, <code>;help partner stats</code> explains one command</td></tr>
<tr><td>/ping</td><td>;ping</td><td>Check latency</td></tr>
<tr><td>/about</td><td>;about</td><td>About Sailor</td></tr>
<tr><td>/invite</td><td>;invite</td><td>Add Sailor to your own server</td></tr>
<tr><td>/privacy</td><td>;privacy</td><td>What Sailor stores</td></tr>
</tbody></table></div>
<h2>Your own prefix</h2>
<p>Each server can pick its own prefix. Someone with <b>Manage Server</b> runs <code>;prefix set !</code>, and from then on that server types <code>!help</code>, <code>!gw list</code> and so on. The old <code>;</code> stops working there, and other servers aren't affected. <code>!prefix reset</code> goes back to <code>;</code>.</p>
<ul>
  <li>A prefix is 1 to 5 characters with no spaces, like <code>!</code>, <code>?</code> or <code>s.</code>. It can't start with <code>/</code>, <code>@</code>, <code>#</code> or <code>&lt;</code>, because those clash with Discord itself.</li>
  <li>Slash commands and mentioning the bot (<code>@Sailor help</code>) always work, whatever the prefix.</li>
  <li>Forgot it? Mention <code>@Sailor</code> with nothing else and it replies with this server's prefix.</li>
</ul>
<h2>Using /help</h2>
<p><code>/help</code> opens one topic at a time instead of one long list. Turn pages with <b>◂ Back</b> and <b>Next ▸</b>, or jump to a topic with the menu. The first page explains how to type commands, then each topic gets its own page:</p>
<ol>
  <li>Start here</li><li>Partners: how it works</li><li>Partners: commands</li><li>How matches are picked</li>
  <li>Graphs and stats</li><li>Safety and NSFW</li><li>Giveaways: how they work</li><li>Giveaways: commands</li>
  <li>Invites and activity</li><li>Welcome messages</li><li>Tools</li><li>Settings and Sailor</li>
</ol>
<p>Each command shows what it does, an example you can copy (with your server's prefix), and who can use it. In the examples, <code>&lt;prize&gt;</code> means you have to fill it in and <code>[user]</code> means you can leave it out. Don't type the brackets.</p>
<ul>
  <li><code>;help giveaway</code> or <code>;help partner</code> opens that topic's page.</li>
  <li><code>;help partner stats</code> explains one command: its slash and prefix forms, an example, and other names for it.</li>
  <li>Typing <code>;partner</code> on its own opens the settings panel.</li>
  <li>Prefix commands rely on Discord's Message Content setting being enabled for the bot.</li>
  <li><code>/help</code> only shows owner commands to the bot owner.</li>
</ul>
"""

BODY["boosts"] = """
<p class="lead">Two free ways to get your ad seen more. They're the same for everyone, and nobody can pay for them.</p>
<h2>Bump</h2>
<p>Run <code>/partner bump</code> (or press <b>Bump ✦</b> on the panel) once every <b>12 hours</b>. For the next <b>6 hours</b> your ad is <b>twice as likely</b> to be picked. Your server has to be live in the network first.</p>
<div class="callout">A bump changes the odds, not the rules. Blocks, the 7-day no-repeat rule, NSFW and vibe still apply.</div>
<h2>Partner of the week</h2>
<p>Every week Sailor picks the server whose ad reached the most different servers in the last 7 days (the top of <code>/partner top</code>). For the next week its ad:</p>
<ul>
  <li>shows a <b>👑 partner of the week</b> badge</li>
  <li>is <b>1.5&times;</b> as likely to be picked</li>
</ul>
<p>The winner gets a message in its partner channel.</p>
"""

BODY["tools"] = """
<p class="lead">Handy commands for any server. Like everything else, they work with <code>/</code> and the <code>;</code> prefix.</p>
<h2>Server and member info</h2>
<ul>
  <li><code>/serverinfo</code> shows the owner, creation date, members, channels, roles, boosts and vanity link.</li>
  <li><code>/userinfo</code> shows when someone created their account and joined, plus their roles.</li>
  <li><code>/avatar</code> shows anyone's avatar in full size, with PNG, WEBP and GIF download links.</li>
</ul>
<h2>Polls</h2>
<p><code>/poll</code> starts a real Discord poll. Write 2 to 10 answers separated by <code>|</code> or commas, and choose how long it stays open (1 to 168 hours). Turn on <i>multiple</i> to let people pick more than one answer.</p>
<p>With the prefix, put the question and the answers in quotes: <code>;poll "Pizza or pasta?" "pizza | pasta"</code>.</p>
<h2>Reminders</h2>
<p><code>/remind me</code> with a time like <code>10m</code>, <code>2h</code>, <code>1d</code> or <code>1h30m</code>. Sailor reminds you <b>in the same channel</b> and pings only you. <code>/remind list</code> shows yours, and <code>/remind cancel</code> removes one. You can have up to 25 at a time, up to a year ahead.</p>
<h2>Message activity</h2>
<p><code>/activity</code> shows the whole server: messages today and over the last 7 or 30 days (with the change from the period before), how many members chatted, the top 10 chatters and a graph of messages per day.</p>
<p><code>/activity @someone</code> shows one member: today, 7 and 30 days, their rank, their share of all messages, their trend, their busiest day and a graph.</p>
<p>Sailor counts <b>how many</b> messages each member sends per day, never what they say. Counts are kept for 90 days, and counting starts when Sailor joins. A manager can run <code>/activity tracking off</code> to stop counting and delete the stored counts.</p>
<h2>Giveaways</h2>
<p><code>/giveaway start</code> posts a giveaway with an <b>Enter 🎉</b> button. Pick the prize, how long it runs (1 minute to 30 days), how many winners (up to 20) and the channel. Winners are picked at random when it ends, and Sailor pings them.</p>
<p>You can add any of these requirements. Someone who doesn't meet them sees exactly what's missing, like <i>messages: 12/50</i>.</p>
<ul>
  <li><b>role</b>: they need a certain role</li>
  <li><b>messages</b>: messages sent in your server <i>after the giveaway starts</i>. Only one message every 3 seconds counts, so spamming doesn't help</li>
  <li><b>invites</b>: people they invited, the same number <code>/invites</code> shows (Sailor needs <b>Manage Server</b>)</li>
  <li><b>account_age</b>: their Discord account is at least this many days old</li>
  <li><b>server_age</b>: they've been in your server at least this many days</li>
</ul>
<p><b>Changing a running giveaway:</b> <code>/giveaway edit 12</code> changes the prize, the end time (<code>ends_in: 2h</code> means 2 hours from now), the number of winners, any requirement (0 removes it, <code>remove_role: true</code> removes the role) or the booster bonus. The message updates right away. People who already entered stay in, and a new booster bonus applies to new entries.</p>
<p><b>Booster bonus:</b> set <code>booster_bonus</code> (0 to 10) and people who boost your server get that many extra entries. With 3, a booster has 4 entries instead of 1, so they're 4 times as likely to win. Nobody can win twice.</p>
<p>With the prefix, write the prize first, then the options: <code>;gw Nitro Classic duration: 2d winners: 2 invites: 3</code>. The giveaway's number is shown under it. Use it with <code>/giveaway edit</code>, <code>/giveaway end</code>, <code>/giveaway reroll</code> (new winners, for up to 30 days) and <code>/giveaway cancel</code>. People who leave the server can't win. Starting a giveaway needs <b>Manage Server</b>, and a server can run 10 at once.</p>
<h2>Welcome messages</h2>
<p><code>/welcome set</code> picks a channel, and Sailor posts a lavender welcome card there for every new member, with their avatar and member number. You can write your own message with placeholders:</p>
<ul>
  <li><code>{user}</code> mentions them, <code>{name}</code> is their name</li>
  <li><code>{server}</code> is your server's name, <code>{count}</code> is the member count</li>
</ul>
<p>Add an optional banner or GIF link. <code>/welcome test</code> sends a sample, and <code>/welcome off</code> turns it off. You need <b>Manage Server</b> to change these.</p>
"""

BODY["safety"] = """
<p class="lead">What Sailor will and won't do, so you can trust it in your channel.</p>
<h2>Channels only, never DMs</h2>
<p>Sailor never contacts anyone by direct message. Everything happens in the channel you chose.</p>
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
  <li>If Sailor can't post in a server's channel three times in a row, that server leaves the network and is told why.</li>
  <li>If a link is dead when its turn comes, Sailor replaces it and posts the ad anyway.</li>
</ul>
<h2 id="fair-play">Fair play</h2>
<p>Partnering only works if every server shows the ads it receives. These rules keep it fair, and you accept them when you join.</p>
<ul>
  <li><b>Your partner channel stays public.</b> Everyone must be able to see it and read its history. Hiding or deleting it pauses your server at once.</li>
  <li><b>Ads stay up for their turn.</b> An ad stays until the next one replaces it, and never has to stay longer than a day. If you don't want an ad, press <b>Report</b> instead of deleting it. Deleting an ad you reported is fine.</li>
  <li><b>Strikes.</b> Deleting an ad early, or leaving (or deleting the channel) within a day of receiving an ad, gives a strike. Sailor tells you in your partner channel. <b>3 strikes in 30 days pause your server for 7 days.</b></li>
  <li><b>No hopping in and out.</b> After leaving, or removing Sailor, you wait a day before joining again, or a week if you left 3 times in 30 days.</li>
  <li><b>Ads are checked.</b> Scams (free Nitro, prizes to claim, crypto giveaways), selling members or boosts, invite rewards and join-for-join are blocked before an ad goes live. Adult content is only allowed for servers tagged NSFW.</li>
  <li><b>Give as much as you get.</b> A server whose ad is shown much more often than it shows others' ads is picked less often. Servers that show more are picked more.</li>
  <li><b>If Sailor can't post to you,</b> your ad stops being shown elsewhere until it can.</li>
</ul>
<p><code>/partner stats</code> shows how many ads were deleted early and how many strikes your server has.</p>
<h2>What Sailor never does</h2>
<ul>
  <li>It never reads, stores or logs message content. Activity is counted, nothing more.</li>
  <li>It never needs privileged intents for the partner network.</li>
  <li>It never sells data, and nobody can pay for more visibility.</li>
  <li>It only deletes its own messages.</li>
</ul>
<p>Read the full <a href="privacy.html">privacy policy</a> and <a href="terms.html">terms</a>.</p>
"""

BODY["hosting"] = """
<p class="lead">Sailor is open for you to run yourself. This page covers the basics.</p>
<h2>What it needs</h2>
<ul>
  <li>Python 3.12 and the packages in <code>requirements.txt</code>.</li>
  <li>A Discord bot token (kept in a <code>.env</code> file or a secret, never in the code).</li>
  <li>A place for the SQLite database file to live between restarts.</li>
  <li><b>One copy only.</b> The database is SQLite, so run a single instance. Two copies would answer every command twice.</li>
</ul>
<h2>Settings</h2>
<div class="table-scroll"><table class="cmds">
<thead><tr><th>Setting</th><th>Meaning</th></tr></thead>
<tbody>
<tr><td>DISCORD_TOKEN</td><td>Your bot's token</td></tr>
<tr><td>OWNER_IDS</td><td>Your Discord ID. Only you can use the review buttons and owner commands</td></tr>
<tr><td>PARTNER_REVIEW_CHANNEL_ID</td><td>Where new and edited ads are sent for review</td></tr>
<tr><td>PARTNER_MIN_MEMBERS</td><td>Smallest server allowed in (default 0)</td></tr>
<tr><td>PREFIX</td><td>Text prefix, default <code>;</code></td></tr>
<tr><td>MESSAGE_CONTENT_INTENT</td><td>Turn on so prefix commands work</td></tr>
<tr><td>DB_PATH</td><td>Where the database file is stored</td></tr>
</tbody></table></div>
<h2>Hosting options</h2>
<p>Sailor runs happily on a small always-on machine: a home server, a VPS, or a container platform such as Fly.io with a small volume for the database. It uses very little memory.</p>
"""


# =====================================================================================================================
# Shared pieces
# =====================================================================================================================
SUPPORT = "https://discord.gg/6nhC9VEpPJ"
URL = "https://usesailor.vercel.app"

ICONS = {
    "moon": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M20.6 13.4A8.6 8.6 0 0 1 10.6 3.4a8.6 8.6 0 1 0 10 10z"/></svg>',
    "sailor": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M17 2l4 4-4 4"/><path d="M3 11V9a3 3 0 0 1 3-3h15"/><path d="M7 22l-4-4 4-4"/><path d="M21 13v2a3 3 0 0 1-3 3H3"/></svg>',
    "general": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3.5" y="3.5" width="7" height="7" rx="1.5"/><rect x="13.5" y="3.5" width="7" height="7" rx="1.5"/><rect x="3.5" y="13.5" width="7" height="7" rx="1.5"/><rect x="13.5" y="13.5" width="7" height="7" rx="1.5"/></svg>',
    "security": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 21.5s7.5-3.6 7.5-9.5V5.4L12 2.5 4.5 5.4V12c0 5.9 7.5 9.5 7.5 9.5z"/><path d="M8.8 12l2.2 2.2 4.2-4.4"/></svg>',
    "socials": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M18 8.5a6 6 0 0 0-12 0c0 6.5-2.5 8.5-2.5 8.5h17S18 15 18 8.5"/><path d="M13.7 20.5a2 2 0 0 1-3.4 0"/></svg>',
    "radio": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="2"/><path d="M16.2 7.8a6 6 0 0 1 0 8.4M7.8 16.2a6 6 0 0 1 0-8.4M19 5a10 10 0 0 1 0 14M5 19A10 10 0 0 1 5 5"/></svg>',
}

# (slug, name, job, live?, one line, what it does)
BOTS = [
    ("sailor", "Sailor", "Partnerships", True,
     "Swaps your server's ad with servers that match yours, keeps your invite link alive, and shows what it brings in.",
     ["Matched ad swaps by size, topic, region and language", "An invite link that renews itself",
      "Stats, graphs and a weekly update", "Invite leaderboard"]),
    ("general", "Sailor General", "Everyday tools", False,
     "The commands every server reaches for, in one bot.",
     ["Giveaways with requirements and booster bonus entries", "Message activity and leaderboards",
      "Welcome cards", "Polls, reminders, server and user info"]),
    ("security", "Sailor Security", "Protection", False,
     "Keeps raids, rogue staff and scam links out of your server.",
     ["Anti-raid for sudden waves of joins", "Anti-nuke for mass deletes and bans",
      "Scam and phishing link filter", "Verification and an audit log"]),
    ("socials", "Sailor Socials", "Alerts", False,
     "Posts in your server when you go live or publish something new.",
     ["YouTube uploads and Twitch streams", "Reddit, Bluesky and any RSS feed", "Your own message and role ping"]),
    ("radio", "Sailor Radio", "Music", False,
     "Round-the-clock radio for your voice channels.",
     ["24/7 internet radio stations", "SoundCloud and direct audio links", "Queue, skip, volume and loop"]),
]


def icon(name):
    return ICONS[name]


def status(live):
    return '<span class="status live">Available</span>' if live else '<span class="status">Coming soon</span>'


def avatar(slug, small=False):
    if slug == "sailor":                                  # the bot's official Discord avatar
        return '<img class="avatar avatar-img" src="assets/img/sailor-avatar-128.webp" width="40" height="40" alt="">'
    return f'<span class="avatar t-{slug}">{icon(slug)}</span>'


def head(title, desc, path=""):
    return f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{title}</title>
  <meta name="description" content="{desc}">
  <meta name="theme-color" content="#0e0d13">
  <meta property="og:type" content="website">
  <meta property="og:title" content="{title}">
  <meta property="og:description" content="{desc}">
  <meta property="og:image" content="{URL}/assets/img/og.png">
  <meta property="og:url" content="{URL}/{path}">
  <meta name="twitter:card" content="summary_large_image">
  <link rel="icon" href="assets/img/favicon.svg" type="image/svg+xml">
  <link rel="apple-touch-icon" href="assets/brand/sailor-leagues-logo-256.png">
  <link rel="stylesheet" href="assets/css/style.css">
</head>
<body>"""


NAV = [("index.html#bots", "Bots", "home"), ("sailor.html", "Sailor", "sailor"), ("roadmap.html", "Roadmap", "roadmap"),
       ("docs.html", "Docs", "docs"), (SUPPORT, "Support", "")]


def header(current=""):
    items = "\n".join(
        f'          <li><a href="{href}"{" aria-current=\"page\"" if key and key == current and key != "home" else ""}>{label}</a></li>'
        for href, label, key in NAV)
    return f"""
  <a class="skip" href="#main">Skip to content</a>
  <header class="site">
    <div class="wrap nav">
      <a class="brand" href="index.html" aria-label="Sailor Leagues home"><img src="assets/img/seal-96.webp" width="36" height="36" alt=""> <span>Sailor <em>Leagues</em></span></a>
      <button class="menu-btn" aria-expanded="false" aria-controls="nav-list">Menu</button>
      <nav aria-label="Main">
        <ul id="nav-list">
{items}
          <li><a class="btn btn-primary btn-sm" href="{ADD}">Add Sailor</a></li>
        </ul>
      </nav>
    </div>
  </header>"""


def footer():
    bots = "\n".join(
        f'          <li><a href="{"sailor.html" if live else "roadmap.html#" + slug}">{name}</a>{"" if live else "<span class=\"soon\">soon</span>"}</li>'
        for slug, name, _, live, _, _ in BOTS)
    return f"""
  <footer class="site">
    <div class="wrap">
      <div class="foot-cols">
        <div class="foot-brand">
          <a class="brand" href="index.html"><img src="assets/img/seal-96.webp" width="56" height="56" alt=""> <span>Sailor <em>Leagues</em></span></a>
          <p>A league of Discord bots, each with one job, for growing and running a community.</p>
        </div>
        <div><h4>Bots</h4><ul>
{bots}
        </ul></div>
        <div><h4>Resources</h4><ul>
          <li><a href="docs.html">Docs</a></li>
          <li><a href="commands.html">Commands</a></li>
          <li><a href="roadmap.html">Roadmap</a></li>
          <li><a href="{SUPPORT}">Support server</a></li>
        </ul></div>
        <div><h4>Legal</h4><ul>
          <li><a href="privacy.html">Privacy</a></li>
          <li><a href="terms.html">Terms</a></li>
        </ul></div>
      </div>
      <div class="foot-base"><span>© <span id="year">2026</span> Sailor Leagues</span><span>Not affiliated with Discord.</span></div>
      <p class="credits">Art: Sailor's avatar and banner (the banner is based on Vincent van Gogh's <i>The Starry Night</i>, public domain). Moon engraving: public domain (CC0) via <a href="https://www.rawpixel.com/image/6510485/psd-sticker-vintage-public-domain">rawpixel</a>.</p>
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
# The scrolling strip under the home hero
# =====================================================================================================================
TICKER = " ✦ ".join(["Sailor Leagues", "Sailor · Partnerships", "General · Everyday tools", "Security · Protection",
                       "Socials · Alerts", "Radio · Music"] * 2) + " ✦"


# =====================================================================================================================
# Home: the family of bots
# =====================================================================================================================
def bot_card(slug, name, job, live, line, points):
    wide = " wide" if slug in ("sailor", "general") else ""
    link = '<a class="more" href="sailor.html">Explore Sailor &rarr;</a>' if live else f'<a class="more" href="roadmap.html#{slug}">See the plan &rarr;</a>'
    lis = "".join(f"<li>{p}</li>" for p in points)
    return f"""        <article class="card bot t-{slug}{wide}" id="bot-{slug}">
          <div class="bot-top">{avatar(slug)}{status(live)}</div>
          <h3>{name}</h3>
          <p class="what">{line}</p>
          <ul>{lis}</ul>
          {link}
        </article>"""


def home():
    cards = "\n".join(bot_card(*b) for b in BOTS)
    return head("Sailor Leagues · a league of Discord bots",
                "Sailor runs automated partnerships for Discord servers today. Sailor General, Security, Socials and Radio are coming soon.") + header("home") + f"""
  <main id="main">
    <section class="hero home-hero">
      <div class="wrap hero-grid">
        <div>
          <span class="label">Sailor Leagues · Discord bots</span>
          <h1>A league of Discord bots, <span class="mark">each with one job.</span></h1>
          <p class="lead">Sailor Leagues began with Sailor, an automated partner network. Four more bots are on the way for everyday tools, security, social alerts and radio. Add only the ones your server needs.</p>
          <div class="cta">
            <a class="btn btn-primary" href="{ADD}">Add Sailor to Discord</a>
            <a class="btn btn-ghost" href="roadmap.html">See what's coming</a>
          </div>
          <ul class="facts"><li>Free to use</li><li>Slash commands and <code>;</code> prefix</li><li>Never DMs your members</li></ul>
        </div>
        <div class="art-frame">
          <img class="kana" src="assets/img/katakana.png" width="160" height="1076" alt="セーラーリーグス (Sailor Leagues in Japanese)">
          <figure class="poster">
            <img src="assets/img/sailor-avatar.webp" width="512" height="512" alt="Sailor's avatar: a girl in cyan, hands on her cheeks, on a red halftone background">
            <span class="spark s1"></span><span class="spark s2"></span><span class="spark s3"></span>
          </figure>
          <div class="ticket"><span class="status live">1 available</span><span class="status">4 coming soon</span></div>
        </div>
      </div>
    </section>
    <div class="ticker" aria-hidden="true"><div>{TICKER}</div></div>

    <section id="bots">
      <div class="wrap">
        <div class="section-head">
          <span class="tag">The bots</span>
          <h2>One job each. Add the ones you need.</h2>
          <p>Every bot is its own Discord app with its own permissions. They share one design and one way of working, so once you know one, you know them all.</p>
        </div>
        <div class="bots">
{cards}
        </div>
      </div>
    </section>

    <section id="why">
      <div class="wrap">
        <div class="section-head">
          <span class="tag">Why separate bots</span>
          <h2>Smaller bots are easier to trust.</h2>
        </div>
        <div class="principles">
          <div><span class="n">01</span><h3>Only the permissions it needs</h3><p>A partnership bot has no reason to ban members. Keeping jobs apart keeps each bot's permission list short and easy to check before you add it.</p></div>
          <div><span class="n">02</span><h3>A problem stays contained</h3><p>Each bot runs on its own. If one restarts or has an issue, the others keep working.</p></div>
          <div><span class="n">03</span><h3>Learn it once</h3><p>The same panels, the same <code>/help</code>, and every command works as a slash command or with the <code>;</code> prefix.</p></div>
        </div>
      </div>
    </section>

    <section id="sailor">
      <div class="wrap hero-grid">
        <div>
          <span class="tag label">Available now</span>
          <h2>Sailor: partnerships on autopilot.</h2>
          <p class="lead">Write one ad and pick one channel. Sailor finds servers like yours, trades ads with them, keeps your invite link working and shows you the results.</p>
          <div class="cta"><a class="btn btn-ghost" href="sailor.html">How Sailor works</a><a class="btn btn-ghost" href="getting-started.html">Set it up in two minutes</a></div>
        </div>
        {PROFILE}
      </div>
    </section>

    <section id="faq">
      <div class="wrap faq">
        <div class="section-head"><span class="tag">Questions</span><h2>Common questions</h2></div>
        <details><summary>Is it free?</summary><p>Yes. Sailor is free, and nobody can pay for a better spot in the partner network.</p></details>
        <details><summary>Do I need every bot?</summary><p>No. Each bot works on its own. Add Security without Radio, or only Sailor, whatever your server needs.</p></details>
        <details><summary>When will the new bots be ready?</summary><p>Each one launches when it's built and tested, not on a fixed date. Launches are announced first in the <a href="{SUPPORT}">support server</a>.</p></details>
        <details><summary>Where do giveaways, polls and welcome cards go?</summary><p>They work in Sailor today. Once Sailor General launches, the everyday tools will live there and Sailor will focus on partnerships. Any change will be announced in the support server before it happens.</p></details>
        <details><summary>Will Sailor Radio play YouTube?</summary><p>No. It will play internet radio stations, SoundCloud and direct audio links: sources it's allowed to stream.</p></details>
        <details><summary>Who makes Sailor Leagues?</summary><p>An independent project, not affiliated with Discord. Ideas and questions are welcome in the <a href="{SUPPORT}">support server</a>.</p></details>
      </div>
    </section>

    {FINAL}
  </main>""" + footer()


PROFILE = """<div class="profile" aria-label="Sailor's Discord profile">
          <div class="profile-banner"></div>
          <img class="profile-avatar" src="assets/img/sailor-avatar-128.webp" width="96" height="96" alt="Sailor's avatar">
          <div class="profile-body">
            <div class="pname">Sailor <span class="badge">APP</span></div>
            <div class="ptag">Sailor#0462 · Partnerships</div>
            <div class="psec">About me</div>
            <p>Automated partnerships for your server. Matched ads, a link that never dies, and graphs of how it's going. ☾</p>
            <div class="psec">Try</div>
            <div class="pchips"><code>/partner panel</code><code>/partner stats</code><code>/giveaway start</code></div>
          </div>
        </div>"""

AD_MOCK = """<div class="dc" aria-label="Example partner ad posted by Sailor">
          <div class="meta"><span class="botname">Sailor</span><span class="badge">APP</span><span class="time">Today at 21:04</span></div>
          <div class="embed">
            <div class="who"><img src="assets/img/sailor_moon.png" alt="">Moon Club</div>
            <div class="etitle">Cozy nights, big movie energy</div>
            <p class="edesc">A friendly community for gamers who love late-night voice chats, movie nights and zero drama.</p>
            <div class="field"><b>About</b>gaming, chill · English · non-toxic</div>
            <div class="foot">partner ad · ~320 members · via Sailor</div>
          </div>
          <div class="btns"><span class="b primary">Join</span><span class="b">Report</span></div>
        </div>"""

FINAL = f"""<section class="final starry">
      <div class="wrap">
        <div class="card">
          <img class="seal" src="assets/img/seal-512.webp" width="140" height="140" alt="The Sailor Leagues seal: a woman seated in a crescent moon, ringed by SAILOR LEAGUES and セーラーリーグス">
          <div class="final-text"><h2>Start with Sailor.</h2><p>Add it, open <code>/partner panel</code>, write your ad. Follow the support server to hear when the next bots launch.</p></div>
          <div class="cta"><a class="btn btn-primary" href="{ADD}">Add Sailor to Discord</a><a class="btn btn-ghost" href="{SUPPORT}">Join the support server</a></div>
        </div>
      </div>
    </section>"""


# =====================================================================================================================
# Sailor: the partnerships bot
# =====================================================================================================================
def sailor_page():
    features = [
        ("Matching that makes sense", "Servers are matched by size, topics, region, time zone, language and vibe, so your ad lands in front of people who'd actually join."),
        ("A link that keeps working", "Sailor creates your invite, adds the Join button, checks it regularly and replaces it if it breaks. You never paste a link."),
        ("Results you can see", "Daily reach, joins from your ads, a ranking board and a weekly update with a graph, posted in your channel."),
        ("One ad at a time", "When a new partner ad arrives, the previous one is removed, so your partner channel never turns into a wall of ads."),
        ("Your ad, your style", "Choose a colour, highlights, button text, thumbnail and banner, and preview it before anyone sees it."),
        ("Fair by design", "Every server starts equal. Bumps and partner of the week are free, and nobody can pay for reach."),
    ]
    feat = "\n".join(f'          <article class="card feature"><h3>{t}</h3><p>{d}</p></article>' for t, d in features)
    return head("Sailor · automated partnerships for Discord",
                "Sailor swaps your server's ad with matching servers, keeps your invite link alive and shows what it brings in.",
                "sailor.html") + header("sailor") + f"""
  <main id="main">
    <section class="hero home-hero">
      <div class="wrap hero-grid">
        <div>
          <span class="label">Sailor Leagues · Sailor · Partnerships</span>
          <h1>Partnerships on autopilot.</h1>
          <p class="lead">Sailor trades your server's ad with servers like yours, keeps your invite link alive, and shows you who it brought in. Setup takes about two minutes.</p>
          <div class="cta">
            <a class="btn btn-primary" href="{ADD}">Add Sailor to Discord</a>
            <a class="btn btn-ghost" href="getting-started.html">Read the setup guide</a>
          </div>
        </div>
        <div class="mockstack">
          {AD_MOCK}
        </div>
      </div>
    </section>

    <section id="features">
      <div class="wrap">
        <div class="section-head"><span class="tag">What it does</span><h2>What a partnership manager does, without the busywork.</h2>
          <p>You write one ad and pick one channel. Sailor handles the matching, links, posting and reporting.</p></div>
        <div class="grid grid-3">
{feat}
        </div>
      </div>
    </section>

    <section id="how">
      <div class="wrap">
        <div class="section-head"><span class="tag">Setup</span><h2>Live in about two minutes.</h2>
          <p>The panel walks you through it one step at a time, with Back and Next.</p></div>
        <ol class="steps">
          <li class="card"><h3>Open the panel</h3><p>Run <code>/partner panel</code>. You need Manage Server.</p></li>
          <li class="card"><h3>Pick a channel</h3><p>Choose where partner ads appear. Then, if you like, tell Sailor your topics and region.</p></li>
          <li class="card"><h3>Write your ad</h3><p>A title, a description and an optional banner. Links and pings are removed for you.</p></li>
          <li class="card"><h3>Join the network</h3><p>The first partner ad arrives within a couple of minutes.</p></li>
        </ol>
      </div>
    </section>

    <section id="ranking">
      <div class="wrap grid grid-2" style="gap:48px;align-items:start">
        <div>
          <div class="section-head" style="margin-bottom:28px"><span class="tag">How ads are picked</span><h2>A matchmaker, not a lottery.</h2></div>
          <ol class="rank-list">
            <li><span class="n">01</span><div><h3>Rule out what doesn't fit</h3><p>Blocked servers, ads you saw in the last 7 days, NSFW mismatches and vibes too far apart.</p></div></li>
            <li><span class="n">02</span><div><h3>Prefer servers your size</h3><p>Close in member count first, widening only when nobody close is available.</p></div></li>
            <li><span class="n">03</span><div><h3>Favour what you share</h3><p>Topics, region, language, time zone and activity each raise the odds.</p></div></li>
            <li><span class="n">04</span><div><h3>Reward giving</h3><p>Servers that show more ads than they receive get a boost until it evens out.</p></div></li>
            <li><span class="n">05</span><div><h3>Pick by weighted chance</h3><p>Better matches win more often, but not every time, so your channel stays fresh.</p></div></li>
          </ol>
        </div>
        <div class="card example">
          <h3>An example</h3>
          <p>You run a 300-member gaming server: non-toxic, in Europe, English.</p>
          <p>A <b>320-member gaming server in Europe</b> is a strong match and gets a large share.</p>
          <p>A <b>280-member anime server</b> is allowed, with a smaller share.</p>
          <p>A <b>5,000-member server</b> only appears if nothing closer is available.</p>
          <p style="margin-bottom:0">If nothing matches at all, your channel isn't left empty: Sailor picks from everyone still allowed, closest in size first. <a href="ranking.html">Full details</a></p>
        </div>
      </div>
    </section>

    <section id="graphs">
      <div class="wrap">
        <div class="section-head"><span class="tag">Graphs</span><h2>See what's working.</h2><p>Sailor draws its own graphs and posts them in Discord. Sample data shown.</p></div>
        <div class="grid grid-2">
          <figure><img class="shot" src="assets/img/chart-stats.png" width="900" height="420" loading="lazy" alt="Bar chart of how many times an ad was shown each day over two weeks"><figcaption><code>/partner stats</code> · reach for every day, also in the weekly update.</figcaption></figure>
          <figure><img class="shot" src="assets/img/chart-ranking.png" width="900" height="348" loading="lazy" alt="Ranking board of five servers by reach"><figcaption><code>/partner top</code> · the network ranking board.</figcaption></figure>
        </div>
      </div>
    </section>

    <section id="more">
      <div class="wrap">
        <div class="section-head"><span class="tag">Also in Sailor today</span><h2>Everyday tools, for now.</h2>
          <p>These work in Sailor today and will move to <a href="roadmap.html#general">Sailor General</a> when it launches. Any change will be announced first.</p></div>
        <div class="grid grid-3">
          <article class="card feature"><h3>Giveaways</h3><p>Role, message, invite and account-age requirements, booster bonus entries, edit, reroll.</p></article>
          <article class="card feature"><h3>Activity</h3><p>Messages for the whole server or one member, top chatters and a daily graph.</p></article>
          <article class="card feature"><h3>Welcome cards</h3><p>A card with the new member's avatar and member number, in your words.</p></article>
          <article class="card feature"><h3>Invite leaderboard</h3><p>Who brought in the most people, including your vanity link.</p></article>
          <article class="card feature"><h3>Polls and reminders</h3><p>Native Discord polls, and reminders posted in the channel you set them in.</p></article>
          <article class="card feature"><h3>Server and user info</h3><p>Server facts, member details and full-size avatars.</p></article>
        </div>
        <p class="muted" style="margin-top:24px">Every command is listed on the <a href="commands.html">commands page</a>.</p>
      </div>
    </section>

    <section id="safety">
      <div class="wrap grid grid-2" style="gap:16px">
        <article class="card"><span class="tag label">For your community</span><h3>Safe in your channel</h3>
          <p class="muted" style="margin:0">Ads only appear in the channel you choose, never in DMs, and never ping anyone. Every ad has a Report button, NSFW servers only match each other, and you can block any server. Partner channels must be public, and servers that delete ads or hop in and out get strikes.</p></article>
        <article class="card"><span class="tag label">For your data</span><h3>Counts, not content</h3>
          <p class="muted" style="margin:0">Sailor never stores what people write. It keeps the settings you save and simple counts. Removing Sailor deletes everything about your server. <a href="privacy.html">Privacy policy</a></p></article>
      </div>
    </section>

    {FINAL}
  </main>""" + footer()


# =====================================================================================================================
# Roadmap
# =====================================================================================================================
PLANS = {
    "sailor": ("Live now. Everything on the <a href=\"sailor.html\">Sailor page</a> works today. Once Sailor General launches, Sailor will focus on partnerships.", [
        "<b>Partner network</b> with matched ad swaps", "<b>Self-renewing</b> invite links",
        "<b>Stats</b>, joins, ranking board and weekly updates", "<b>Bumps</b> and partner of the week"]),
    "general": ("The everyday commands, in one bot, so Sailor can focus on partnerships. Everything below already works in Sailor today and will carry over.", [
        "<b>Giveaways</b> with role, message, invite and account-age requirements", "<b>Booster bonus</b> entries, edit, reroll",
        "<b>Message activity</b> for members and the server", "<b>Welcome cards</b> with your own message",
        "<b>Polls</b> and <b>reminders</b>", "<b>Server info</b>, user info and avatars"]),
    "security": ("Protection that explains itself. It starts in alert-only mode, so you can see what it would have done before you let it act.", [
        "<b>Anti-raid</b>: spots a sudden wave of joins and locks things down", "<b>Anti-nuke</b>: stops an account mass-deleting channels or roles, or mass-banning",
        "<b>Scam link filter</b> for phishing and fake-Nitro links", "<b>Verification</b> before new members can see the server",
        "<b>New-account alerts</b> for likely alts", "<b>Audit log</b> of deleted and edited messages, bans and role changes"]),
    "socials": ("Let your members know the moment something new is out, in the channel you choose.", [
        "<b>YouTube</b> uploads", "<b>Twitch</b> go-live alerts", "<b>Reddit</b> and <b>Bluesky</b> posts",
        "<b>Any RSS feed</b>", "<b>Your own message</b> for each feed", "<b>Optional role ping</b>"]),
    "radio": ("Music in your voice channels, around the clock, from sources it's allowed to stream.", [
        "<b>24/7 internet radio</b> stations, from lo-fi to jazz", "<b>SoundCloud</b> tracks and <b>direct audio links</b>",
        "<b>Queue</b>, skip, pause, volume and loop", "<b>Now playing</b> card in your channel",
        "<b>Stays in voice</b> around the clock", "No YouTube playback"]),
}


def roadmap_page():
    rows = []
    for slug, name, job, live, _, _ in BOTS:
        text, points = PLANS[slug]
        lis = "".join(f"<li>{p}</li>" for p in points)
        rows.append(f"""        <article class="road t-{slug}" id="{slug}">
          <div class="road-id">{avatar(slug)}<div><h3>{name}</h3>{status(live)}</div></div>
          <div class="road-body"><p>{text}</p><ul>{lis}</ul></div>
        </article>""")
    rows = "\n".join(rows)
    return head("Roadmap · Sailor Leagues", "What's coming next: Sailor General, Sailor Security, Sailor Socials and Sailor Radio.",
                "roadmap.html") + header("roadmap") + f"""
  <main id="main">
    <section class="hero home-hero" style="padding-bottom:56px">
      <div class="wrap hero-grid">
        <div>
          <span class="label">Sailor Leagues · Roadmap</span>
          <h1>What's coming <span class="mark">next.</span></h1>
          <p class="lead">Four new bots are joining the league. Here's what each one is for and what it will do at launch. There are no dates: each launches when it's built and tested.</p>
        </div>
        <figure class="poster tilt"><img src="assets/img/moon-lady.webp" width="900" height="900" alt="A vintage engraving of a woman seated in a crescent moon, printed in red and indigo"></figure>
      </div>
    </section>
    <section class="first" style="padding-top:0">
      <div class="wrap">
        <div class="roadmap">
{rows}
        </div>
      </div>
    </section>
    <section>
      <div class="wrap grid grid-2" style="gap:16px">
        <article class="card"><h3>Hear about launches first</h3><p class="muted">New bots are announced in the support server before anywhere else, along with early access when it's ready.</p><a class="btn btn-ghost btn-sm" href="{SUPPORT}">Join the support server</a></article>
        <article class="card"><h3>Something missing?</h3><p class="muted">If there's a feature your server needs, suggest it in the support server. The roadmap is shaped by what servers ask for.</p><a class="btn btn-ghost btn-sm" href="{SUPPORT}">Suggest a feature</a></article>
      </div>
    </section>
  </main>""" + footer()


# =====================================================================================================================
# Docs pages
# =====================================================================================================================
def page(slug, title, desc, body):
    side = "\n".join(f'          <li><a href="{s}.html"{" class=\"on\"" if s == slug else ""}>{t}</a></li>' for s, t, _ in PAGES)
    idx = [s for s, _, _ in PAGES].index(slug)
    nav = ""
    if idx > 0:
        p = PAGES[idx - 1]
        nav += f'<a class="prev" href="{p[0]}.html">&larr; {p[1]}</a>'
    if idx < len(PAGES) - 1:
        n = PAGES[idx + 1]
        nav += f'<a class="next" href="{n[0]}.html">{n[1]} &rarr;</a>'
    return head(f"{title} · Sailor docs · Sailor Leagues", desc, f"{slug}.html") + header("docs") + f"""
  <main id="main">
    <div class="wrap docs-layout">
      <aside class="docs-side" aria-label="Documentation">
        <p class="docs-label">Sailor docs</p>
        <ul>
{side}
        </ul>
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
    title = re.search(r"<title>(.*?)</title>", html).group(1)
    desc = re.search(r'<meta name="description" content="(.*?)">', html).group(1)
    main = re.search(r"<main.*?</main>", html, re.S).group(0)
    main = main.replace('class="btn btn-primary" href="index.html">Back to Sailor', 'class="btn btn-primary" href="index.html">Back home')
    write(name, head(title, desc, name) + header() + "\n  " + main + footer())


if __name__ == "__main__":
    for slug, title, desc in PAGES:
        write(slug + ".html", page(slug, title, desc, BODY[slug]))
    write("index.html", home())
    write("sailor.html", sailor_page())
    write("roadmap.html", roadmap_page())
    for name in ("privacy.html", "terms.html", "404.html"):
        reframe(name)
    print("built", len(PAGES) + 6, "pages")
