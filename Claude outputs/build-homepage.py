#!/usr/bin/env python3
"""Builds index.html for wjc83.ca: one plain listing of everything, sized by tier."""
from html import escape
from urllib.parse import quote

M = "/archive/writing/magic/"
VID = "https://media.wjc83.ca/"

def q(folder, name):
    return folder + quote(name)

def kb(n):
    if n is None:
        return ""
    if n >= 1_000_000:
        return f"{n/1_000_000:.1f} MB"
    return f"{max(1, round(n/1000))} KB"

# Row: dict(t=title html, d=date, ty=type, sz=bytes, href, tier, cap=caption html, alt=[(label, href)], note=muted suffix)
def R(t, d="", ty="", sz=None, href=None, tier=3, cap="", alt=None, note=""):
    return dict(t=t, d=d, ty=ty, sz=sz, href=href, tier=tier, cap=cap, alt=alt or [], note=note)

folders = []

folders.append(("Projects", "", [
    R("<cite>IJPAUC?</cite> Is <cite>Jurassic Park</cite> (1993) an Unconscious Confession?", "2025-07-01", "Site", None,
      "https://www.ijpauc.net/", 1,
      "In 1982, two illegally hired child &ldquo;extras&rdquo; were killed in a stunt accident directed by John Landis on the set of <cite>Twilight Zone: The Movie</cite>, a Steven Spielberg production."),
    R("<cite>YIJPAUC?</cite> Why <cite>IJPAUC?</cite>", "2026-10-11", "Site", None,
      "https://why.ijpauc.net/", 1,
      "Suppose that Steven Spielberg&rsquo;s mid-career magnum opus, <cite>Jurassic Park</cite> (1993), reflects the filmmaker&rsquo;s guilty feelings about his involvement in the illegal hiring of two children killed on a &ldquo;Steven Spielberg Production&rdquo; in 1982. Even if true, why would this discovery matter, all these years later, in today&rsquo;s far more cynical times?"),
    R("VVIP", "2025", "Site", None, "https://www.vvipmedia.net/", 1, "Vancouver-based music and video project."),
]))

A = "/archive/writing/academic/"
folders.append(("Academic", "Scholarly work (2013&ndash;2017): philosophy, thesis materials, seminar papers.", [
    R("On the Implications for Aristotle&rsquo;s <cite>Poetics</cite> of the Possible Correspondence Between the Hamartia of <cite>Poetics</cite> 13 and the Hamartema of <cite>Nicomachean Ethics</cite> V.8",
      "2016-12-17", "PDF", 621916, A+"2016-12-17-thesis.pdf", 2,
      "Hamartia as culpable mistake: integrating the <cite>Poetics</cite> into Aristotle&rsquo;s moral psychology."),
    R("On the Variable Perception of Time in Proclus and Aristotle", "2017-05-29", "PDF", 186572, A+"2017-05-29-plato-and-the-platonic-tradition.pdf", 3,
      "Does Aristotle, no less than Proclus, furnish an account of rarified time?"),
    R("On the Discursive Intellect&rsquo;s Use of Phantasms in Aquinas&rsquo;s Theory of Cognition", "2016-01-11", "PDF", 92535, A+"2016-01-11-aquinas-in-context.pdf", 3,
      "A (necessarily) confused first look."),
    R("Accounting for the Reflective Shift in Aquinas&rsquo;s Theory of Cognition", "2015-08-31", "PDF", 78342, A+"2015-08-31-themes-in-medieval-philosophy.pdf", 3,
      "New Research (Scarpelli-Cory): In Aquinas, reflection is <i>not</i> commensurate with the natural numbers."),
    R("On the Role and Significance of Δύναμις / Ἐνέργεια κατὰ κίνησιν in Aristotle&rsquo;s Sublunar Natural Ontology", "2015-08-26", "PDF", 92328, A+"2015-08-26-themes-in-metaphysics.pdf", 3,
      "Why does Aristotle, contra the Megarians, insist on the irreducibility of the Δύναμις/Ἐνέργεια κατὰ κίνησιν distinction?"),
    R("On Phantasia&rsquo;s Tactual Aspect", "2015-01-03", "PDF", 77563, A+"2015-01-03-themes-in-ancient-philosophy.pdf", 3,
      "Aristotle on sense memory."),
    R("Strauss&rsquo; Interpretation of Xenophon&rsquo;s <cite>Hiero</cite> and its Implications for the Organization of the UHS", "2013-06-05", "PDF", 137982, A+"2013-06-05-strauss-UHS.pdf", 3,
      "Unpacking Strauss&rsquo; critique of the &lsquo;Universal Homogeneous State&rsquo; &ldquo;perhaps... fated to come.&rdquo;"),
]))

C = "/archive/writing/criticism/"
folders.append(("Criticism", "Film &amp; culture criticism; reviews, essays, and reflections.", [
    R("Big Ick Energy &mdash; on Showtime&rsquo;s <cite>The Curse</cite> (S01E01)", "2023-05-01", "PDF", 1249245, C+"2023-05-01-big-ick-energy.pdf", 3,
      "In today&rsquo;s cynical world, what even constitutes poor taste?",
      [("v1", C+quote("2022-11-23-bad-vibe-city(v1).pdf")), ("v1.1", C+quote("2022-11-23-bad-vibe-city(v1.1).pdf")),
       ("v1.2", C+quote("2022-11-24-bad-vibe-city(1.2.1).pdf")), ("v1.4", C+quote("2022-12-01-bad-vibe-city(1.4.3).pdf"))]),
    R("Review: <cite>Colossal Cave Adventure VR</cite>", "2023-03-09", "PDF", 73632, C+"2023-03-09-colossal-cave-review.pdf", 3,
      "Ken &amp; Roberta Williams&rsquo;s VR remake of <cite>Colossal Cave Adventure</cite> (1977), the first ever computer-based text-adventure game."),
    R("Extinction: Amazon and the End of the American Entrepreneur", "2020-02-11", "PDF", 4433052, C+"2020-02-11-extinction.pdf", 4,
      "How Amazon Marketplace empowers China while squeezing out American ingenuity.",
      [("Medium", "https://jacksoncunningham.medium.com/extinction-amazon-and-the-end-of-the-american-entrepreneur-8c2645f38976")], "editor"),
    R("Digital Exile: How I Got Banned For Life From AirBnB", "2018-07-18", "HTML", 2231179, C+"2018-07-18-digital-exile.html", 3,
      "On big tech and draconian justice.",
      [("PDF", C+"2018-07-18-digital-exile.pdf"), ("Medium", "https://jacksoncunningham.medium.com/digital-exile-how-i-got-banned-for-life-from-airbnb-615434c6eeba")], "editor"),
]))

T = M+"tcgplayer/"
folders.append(("Magic: The Gathering / TCGplayer", "Reflections on competitive Magic and the end of the Pro Tour.", [
    R("The End of the <cite>Magic: The Gathering</cite> Pro Tour", "2020-03-18", "PDF", 1205611, q(T, "The End of the Magic_ The Gathering Pro Tour _ TCGplayer.pdf"), 3,
      "The numbers, the history, the significance&mdash;it&rsquo;s all finally been scrambled.",
      [("Original", "https://www.tcgplayer.com/content/article/The-End-of-the-Magic-The-Gathering-Pro-Tour/ca36d9c5-0a18-48a8-9f08-cc80e2889314/")]),
    R("Lands and Spells &mdash; GP Vancouver 2019 &mdash; Modern Masters Limited (3rd Place)", "2019-12-27", "PDF", 2412295, q(T, "Lands and Spells _ TCGplayer.pdf"), 3,
      "Long live the Pro Tour.",
      [("Original", "https://www.tcgplayer.com/content/article/Lands-and-Spells/1ffc0dff-c878-42e3-94f8-be1647f32f04/")]),
]))

S = M+"starcitygames/"
def scg(t, d, tier, html=None, pdf=None, hs=None, ps=None):
    href, ty, sz, alt = None, "", None, []
    if html:
        href, ty, sz = q(S, html), "HTML", hs
        if pdf: alt = [("PDF", q(S, pdf))]
    else:
        href, ty, sz = q(S, pdf), "PDF", ps
    return R(t, d, ty, sz, href, tier, "", alt)

UL = None
folders.append(("Magic: The Gathering / Star City Games", "Columns, tournament writing, and HTML/PDF mirrors.", [
    scg("God Of Magic: An Interview With Richard Garfield", "", 2, pdf="God Of Magic_ An Interview With Richard Garfield - Star City Games.pdf", ps=5605504),
    scg("Jeff Cunningham&rsquo;s &ldquo;Untold Legends of the Million Dollar Magic: The Gathering Pro Tour&rdquo;", "2005-09-16", 2, "Jeff Cunningham’s “Untold Legends of the Million Dollar Magic_ The Gathering Pro Tour” - Star City Games.html",
        "Jeff Cunningham's _Untold Legends Of The Million Dollar Magic The Gathering Pro Tour_ - Star City Games.pdf", 91216),
    scg("Jeff Cunningham&rsquo;s &ldquo;Untold Legends Of The Million Dollar Magic The Gathering&trade; Pro Tour&rdquo; Vol. 2", "2005-09-23", 2, "Jeff Cunningham's _Untold Legends Of The Million Dollar Magic The Gathering™ Pro Tour_ Vol. 2 - Star City Games.html",
        "Jeff Cunningham's _Untold Legends Of The Million Dollar Magic The Gathering™ Pro Tour_ Vol. 2 - Star City Games.pdf", 105267),
    scg("An Announcement Regarding Untold Legends Of The Million Dollar Magic: The Gathering Pro Tour", "2005-10-21", 2, "An Announcement Regarding Untold Legends Of The Million Dollar Magic_ The Gathering Pro Tour - Star City Games.html",
        "An Announcement Regarding Untold Legends Of The Million Dollar Magic_ The Gathering Pro Tour - Star City Games.pdf", 80099),
    scg("Get Big or Die Trying: The 2006 Magic Invitational (Part 1)", "2006-06-07", 2, "Get Big or Die Trying_ The 2006 Magic Invitational (Part 1) - Star City Games.html",
        "Get Big or Die Trying_ The 2006 Magic Invitational (Part 1) - Star City Games.pdf", 98225),
    scg("Get Big or Die Trying: The 2006 Magic Invitational (Part 2)", "2006-06", 2, "Get Big or Die Trying_ The 2006 Magic Invitational (Part 2) - Star City Games.html",
        "Get Big or Die Trying_ The 2006 Magic Invitational (Part 2) - Star City Games.pdf", 113431),
    scg("Get Big or Die Trying: The 2006 Magic Invitational (Part 3)", "2006-06-13", 2, "Get Big or Die Trying_ The 2006 Magic Invitational (Part 3) - Star City Games.html",
        "Get Big or Die Trying_ The 2006 Magic Invitational (Part 3) - Star City Games.pdf", 97331),
    scg("Jeff Cunningham&rsquo;s Coldsnap Review, Part 1: White", "2006-07-17", 3, "Jeff Cunningham's Coldsnap Review, Part 1_ White - Star City Games.html",
        "Jeff Cunningham's Coldsnap Review, Part 1_ White - Star City Games.pdf", 92828),
    scg("Jeff Cunningham&rsquo;s Coldsnap Review, Part 2: Red and Artifacts", "2006-07", 3, "Jeff Cunningham's Coldsnap Review, Part 2_ Red and Artifacts - Star City Games.html",
        "Jeff Cunningham's Coldsnap Review, Part 2_ Red and Artifacts - Star City Games.pdf", 90260),
    scg("Jeff Cunningham&rsquo;s Coldsnap Review, Part 3: Green and Lands", "2006-07", 3, "Jeff Cunningham's Coldsnap Review, Part 3_ Green and Lands - Star City Games.html",
        "Jeff Cunningham's Coldsnap Review, Part 3_ Green and Lands - Star City Games.pdf", 93171),
    scg("Jeff Cunningham&rsquo;s Coldsnap Review, Part 4: Black and Gold", "2006-07", 3, "Jeff Cunningham's Coldsnap Review, Part 4_ Black and Gold - Star City Games.html",
        "Jeff Cunningham's Coldsnap Review, Part 4_ Black and Gold - Star City Games.pdf", 97719),
    scg("Jeff Cunningham&rsquo;s Coldsnap Review, Part 5: Blue and Wrap-Up", "2006-07-21", 3, "Jeff Cunningham's Coldsnap Review, Part 5_ Blue and Wrap-Up - Star City Games.html",
        "Jeff Cunningham's Coldsnap Review, Part 5_ Blue and Wrap-Up - Star City Games.pdf", 96925),
    scg("Ghost Report From Pro Tour Magic 2015", "2014", 3, pdf="Ghost Report From Pro Tour Magic 2015 - Star City Games.pdf", ps=311735),
    scg("In Defense of Elegance: Reconsidering the Modern Banned List", "2013-10-10", 3, "In Defense of Elegance_ Reconsidering the Modern Banned List - Star City Games.html",
        "In Defense of Elegance_ Reconsidering the Modern Banned List - Star City Games.pdf", 105369),
    scg("Feature Article - Bant Aggro in Extended", "2009-04-08", 3, "Feature Article - Bant Aggro in Extended - Star City Games.html",
        "Feature Article - Bant Aggro in Extended - Star City Games.pdf", 101755),
    scg("Cunningham&rsquo;s Response to &ldquo;Who Stole The CMU-Togit Kobe Decks?&rdquo;", "2004-02-17", 3, "Cunningham's Response to _Who Stole The CMU-Togit Kobe Decks__ - Star City Games.html",
        "Cunningham's Response to _Who Stole The CMU-Togit Kobe Decks__ - Star City Games.pdf", 80950),
    scg("Because Somebody Had To: PT Barcelona Report (31st)", "2001-06-15", 3, "Because Somebody Had To_ PT Barcelona Report (31st) - Star City Games.html",
        "Because Somebody Had To_ PT Barcelona Report (31st) - Star City Games.pdf", 106186),
    scg("The Brave, The Bold, This Year&rsquo;s Invitational Ballot", "", 3, pdf="The Brave, The Bold, This Year’s Invitational Ballot - Star City Games.pdf", ps=815832),
    scg("From Zero To The Top Tier Of Modern", "", 3, pdf="From Zero To The Top Tier Of Modern - Star City Games.pdf", ps=2036220),
    scg("Another Look At The Recent Standard Bannings", "", 3, pdf="Another Look At The Recent Standard Bannings - Star City Games.pdf", ps=2030355),
    scg("The Grind: Part 1", "", 3, pdf="The Grind_ Part 1 - Star City Games.pdf", ps=799904),
    scg("The Grind: Part 2", "", 3, pdf="The Grind_ Part 2 - Star City Games.pdf", ps=371369),
]))

AC = M+"academy/"
academy = ["Your First Tournament", "Your First Sealed Deck", "What Are The Formats?", "What is the Metagame?", "Ten Beginner Mistakes",
    "Playing the Game", "In-Game Protocol", "Tactical Protocol: Your Own Turn", "Tactical Protocol: Your Opponent's Turn",
    "Tactical Protocol: Introduction to Information & Resources", "Card Evaluation", "Introduction to Combat", "Introduction to Bluffing",
    "Introduction to Efficiency", "Introduction to Inevitability", "Introduction to Innovation", "Introduction to Mana base",
    "Introduction to Mana Base, Part 2", "Seven Steps to a Better Mana Base", "Mana Base Walkthrough", "Managing Mana Screw",
    "Aggro, Combo, and Control", "Playing Against Aggro", "Playing Against Combo", "Playing Against Control", "Metagame Workshop",
    "Introducing Sideboards", "Getting Better at Sealed", "Sealed Deck Walkthrough", "Strategies and Techniques for Booster Draft", "Lessons Learned"]
def acfile(t):
    return t.replace("?", "_").replace(":", "_") + ".pdf"
folders.append(("Magic: The Gathering / Magic Academy", "Beginner strategy series for Wizards of the Coast.", [
    R(escape(t).replace("&#x27;", "&rsquo;"), "", "PDF", None, q(AC, acfile(t)), 3) for t in academy
]))

B = M+"brainburst/"
WB = "https://web.archive.org/web/"
folders.append(("Magic: The Gathering / Brainburst", "Reports, strategy, local PDFs, and surviving web captures.", [
    R("The Magic Colony: Secrets", "2003-02-19", "Archive", None, WB+"20030330195310/http://www.brainburst.com/db/article.asp?id=2751", 3,
      "Previously unpublished interviews and the real story behind Magic Colony."),
    R("The Rise and Fall of Mt. Cleverest", "2003-10-17", "PDF", 813058, B+"Cleverest.pdf", 3, "", [("Archive", WB+"20050127210430/http://www.brainburst.com/db/article.asp?id=3425")]),
    R("UG Madness: Matchup Analysis vs. RG Beats", "2003-04-18", "PDF", 876167, q(B, "Brainburst.com Magic the Gathering Resource - UG Madness_ Matchup Analysis vs. RG Beats.pdf"), 3, "",
      [("Archive", WB+"20030606230121/http://www.brainburst.com/db/article.asp?ID=2933")]),
    R("Sloppy Joe&rsquo;s &mdash; The Writers&rsquo; Vote", "2005-03-08", "PDF", 476315, B+"Writers%20Vote.pdf", 3),
    R("There and BoK: the Epic Report (PT Nagoya)", "2005-02-21", "Archive", None, WB+"20050313191701/http://www.brainburst.com/db/article.asp?id=4968", 3),
    R("UG Madness (Extended &mdash; Betrayers of Kamigawa)", "2005-02-02", "Archive", None, WB+"20050207000809/http://www.brainburst.com/db/article.asp?id=4903", 3),
    R("Pro Tour Seattle: Jeez", "2004-07-22", "Archive", None, WB+"20050127211533/http://www.brainburst.com:80/db/article.asp?id=4289", 3),
    R("Oh, Yoko! &mdash; 13th Place", "2003-05-28", "Archive", None, WB+"20030602212727/http://www.brainburst.com/db/article.asp?ID=3052", 3),
    R("Pro Tour Venice: This Is Awkward (55th)", "2003-04-08", "Archive", None, WB+"20050509080714/http://www.brainburst.com:80/db/article.asp?ID=2896", 3),
    R("Chicago &rsquo;03: Finding 0-4ester", "2003-01-28", "Archive", None, WB+"20030606143341/http://brainburst.com/db/article.asp?id=2699", 3),
    R("PT Chicago Report Part 1: My Masters Diary", "2003-01-23", "Archive", None, WB+"20030207112517/http://www.brainburst.com/db/article.asp?id=2686", 3),
]))

SB = M+"sideboard/"
def sb(t, d, f, sz, ext):
    return R(t, d, "PDF", sz, q(SB, f), 3, "", [("Archive", ext)])
folders.append(("Magic: The Gathering / Sideboard", "<i>Week in Review</i>, feature writing, and coverage.", [
    sb("Week in Review: July 2&ndash;8", "2003-07-09", "Week in Review_ July 2-8.pdf", 573473, WB+"20030805015050/http://www.wizards.com/default.asp?x=sideboard/wir/20030709"),
    sb("Giant-Sized Week in Review: June 18&ndash;July 1", "2003-07-03", "Giant-Sized Week in Review_ June 18-July 1.pdf", 827386, WB+"20030729214125/http://www.wizards.com/default.asp?x=sideboard/feature/20030703a"),
    sb("Week in Review: June 11&ndash;17", "2003-06-18", "Week in Review_ June 11-17.pdf", 611029, WB+"20030626034107/http://www.wizards.com/default.asp?x=sideboard/wir/20030618"),
    sb("Week in Review: June 4&ndash;10", "2003-06-11", "Week in Review_ June 4-10.pdf", 416313, WB+"20030813052914/http://www.wizards.com/default.asp?x=sideboard/wir/20030611"),
    sb("Chewing the Fat: Scourge", "2003-06-06", "Chewing the Fat_ Scourge.pdf", 668498, WB+"20030627031254/http://wizards.com/default.asp?x=sideboard/feature/20030606a"),
    sb("Week in Review: May 27&ndash;June 3", "2003-06-05", "Week in Review_ May 27-June 3.pdf", 719522, WB+"20030704215035/http://wizards.com/default.asp?x=sideboard/wir/20030605a"),
    sb("Inside Magic Colony", "2003-05-29", "Inside Magic Colony.pdf", 373093, WB+"20030703160628/http://www.wizards.com/default.asp?x=sideboard/feature/20030529a"),
]))

MT = M+"misetings/"
mise = [("Wizards of the Coast Reveals New &ldquo;Slammer&rdquo; Mechanic", "Wizards of the Coast Reveals New “Slammer” Mechanic", 181127),
    ("The Magic Colony Presents: Who D&rsquo;d It", "The Magic Colony Presents_ Who D'd It", 267380),
    ("Some Guy Finally Gets Feature Match", "Some Guy Finally Gets Feature Match", 169955),
    ("Pro Tour Player Attends PTQ &mdash; The Horror, The Horror", "Pro Tour Player Attends PTQ_ _The Horror, The Horror_", 179115),
    ("Mike Long Admits &ldquo;My Story&rdquo; Complete Lie", "Mike Long Admits “My Story” Complete Lie", 156662),
    ("Jesse Cornelissen Fails to Deliver", "Jesse Cornelissen Fails to Deliver", 155364),
    ("Fuller Throws Eggs at Mr. Jenkins&rsquo; Car, Stomps on Abigail&rsquo;s Petunias", "Fuller Throws Eggs at Mr. Jenkins' Car, Stomps on Abigail's Petunias", 186829),
    ("Cheating Scare Spawns Paranoia known as &ldquo;McCarrelism&rdquo;", "Cheating Scare Spawns Paranoia known as _McCarrelism_", 175032),
    ("Bennett Informed, &ldquo;Incompetence&rdquo; Not In Job Description", "Bennett Informed, _Incompetence_ Not In Job Description", 200836),
    ("Apprehended Shoplifter Claims Only Trying to &lsquo;Mise&rsquo;", "Apprehended Shoplifter Claims Only Trying to ‘Mise’", 180472)]
folders.append(("Magic: The Gathering / MiseTings", "Satire and Magic Colony pieces.", [
    R(t, "2001", "PDF", sz, q(MT, f"MiseTings.Com - {f}.pdf"), 4) for t, f, sz in mise
]))

D = M+"dojo/"
dojo = [("Junior Super Series &amp; My Hero Jasar Elarar", "1998-11-23", "bif.981123jcu.txt", 1536),
    ("[Report] PTQ , Top 4", "1998-08-23", "ptq.980823jcu.txt", 4991),
    ("Tournament Report - 4CU T2", "1998-06-20", "imp.980620jcu.txt", 2022),
    ("JSS Championship Report - Top 37!!!", "1998-06-11", "jss.980611jcu.txt", 4469),
    ("BC PTQ NY", "1998-03-04", "ptq.980304jcu.txt", 4883),
    ("Tempest Contructed Tounrey Report - W/r Scroll Weenie", "1998-02-01", "te2.980201jcu.txt", 3174),
    ("T2 Tourney Report-4CU-BC Super Series", "1998-01-20", "t2.980120jcu.txt", 4979),
    ("Tourney Report - WW/r/b", "1998-01-17", "t2.980117jcu.txt", 4202),
    ("Tournament Report - 4CU T2", "1998-01-11", "t2.980111jcu.txt", 2929)]
folders.append(("Magic: The Gathering / The Dojo", "Early tournament reports and Junior Super Series writing.", [
    R(t, d, "Text", sz, D+f, 4) for t, d, f, sz in dojo
]))

folders.append(("Film and video", "Short films, camcorder footage, and acting work from 1999&ndash;2019.", [
    R("The Construction Movie", "2006", "MP4", None, VID+"2006-the-construction-movie.mp4", 2, "A campus-era featurette, centerpiece of the early work archive."),
    R("Nectar", "2012-01-24", "MOV", None, VID+"2012-01-24-nectar.mov", 3),
    R("Couch Surfing e3", "2011-11-18", "MOV", None, VID+"2011-11-18-couch-surfing-e3.mov", 3),
    R("Couch Surfing e2", "2011-11-11", "MOV", None, VID+"2011-11-11-couch-surfing-e2.mov", 3),
    R("Couch Surfing e1", "2011-10-17", "MOV", None, VID+"2011-10-17-couch-surfing-e1.mov", 3),
    R("Strange Dimension", "2011-02-06", "MOV", None, VID+"2011-02-06-strange-dimension.mov", 3),
    R("short films (1999&ndash;2019)", "", "Folder", None, None, 4, "", [], "locked"),
    R("acting", "", "Folder", None, None, 4, "", [], "locked"),
    R("pt houston &rsquo;02 camcorder footage", "", "Folder", None, None, 4, "", [], "locked"),
]))


def row(r):
    name = f'<a href="{escape(r["href"], quote=True)}">{r["t"]}</a>' if r["href"] else r["t"]
    if r["note"]:
        name += f' <span class="note">({r["note"]})</span>'
    cap = f'<span class="cap">{r["cap"]}</span>' if r["cap"] else ""
    alt = "".join(f' <a href="{escape(h, quote=True)}">{l}</a>' for l, h in r["alt"])
    ty = r["ty"] + (f'<span class="alt">{alt}</span>' if alt else "")
    tab = ' tabindex="0"' if r["cap"] else ""
    cls = f't{r["tier"]}' + (" has-cap" if r["cap"] else "")
    return (f'<tr class="{cls}"{tab}><td class="n">{name}{cap}</td>'
            f'<td class="d">{r["d"]}</td><td class="ty">{ty}</td><td class="sz">{kb(r["sz"])}</td></tr>')

def folder_id(name):
    return "".join(c if c.isalnum() else "-" for c in name.lower()).strip("-").replace("--", "-").replace("--", "-")

body = []
toc = []
total = 0
for name, sub, rows in folders:
    fid = folder_id(name.replace("Magic: The Gathering / ", "mtg-"))
    total += len(rows)
    toc.append(f'<a href="#{fid}">{name.replace("Magic: The Gathering / ", "")}</a>')
    sub_html = f' <span class="sub">{sub}</span>' if sub else ""
    body.append(
        f'<section id="{fid}"><h2>{name}{sub_html} <span class="count">{len(rows)} items</span></h2>\n'
        f'<table><thead><tr><th class="n">Name</th><th class="d">Date</th><th class="ty">Type</th><th class="sz">Size</th></tr></thead>\n<tbody>\n'
        + "\n".join(row(r) for r in rows) + "\n</tbody></table></section>")

html = f"""<!doctype html>
<html lang="en-CA">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>W. Jeff Cunningham</title>
<meta name="description" content="W. Jeff Cunningham &mdash; writing, films, and other projects.">
<meta name="author" content="W. Jeff Cunningham">
<meta name="copyright" content="&copy; 1998-2026 W. Jeff Cunningham. All rights reserved.">
<link rel="canonical" href="https://www.wjc83.ca/">
<meta property="og:title" content="W. Jeff Cunningham">
<meta property="og:image" content="https://www.wjc83.ca/assets/hero.jpeg">
<link rel="icon" type="image/png" href="/favicon-tab-transparent-20260917.png" sizes="32x32">
<link rel="icon" type="image/png" href="/favicon-tab-transparent-20260917-16.png" sizes="16x16">
<link rel="apple-touch-icon" href="/apple-touch-icon.png?v=20260917-2">
<link rel="manifest" href="/site.webmanifest?v=20260917-2">
<meta name="theme-color" content="#ffffff">
<link rel="stylesheet" href="/home.css">
</head>
<body>

<header>
  <div>
    <h1>W. Jeff Cunningham</h1>
    <p class="role">Writer</p>
  </div>
  <figure class="hero" tabindex="0">
    <img src="/assets/hero.jpeg" alt="Street photograph" width="600" height="800">
    <figcaption>Photo by WJC, <cite>The 7 Seas</cite>.</figcaption>
  </figure>
</header>

<nav aria-label="Folders"><span class="count">{total} items:</span> {" ".join(toc)} <a href="/notices/">Notices</a></nav>

<main>
{chr(10).join(body)}
</main>

<footer>W. Jeff Cunningham &middot; Vancouver, BC</footer>

</body>
</html>
"""
# Trademark marks: first use in the listing, plus a notice in the footer.
TM = [("VVIP", "&trade;"), ("Magic: The Gathering", "&reg;"), ("Wizards of the Coast", "&reg;"), ("Star City Games", "&reg;"), ("TCGplayer", "&trade;")]
head, sep, rest = html.partition("<main>")
for mark, sym in TM:
    rest = rest.replace(mark, mark + sym, 1)
html = head + sep + rest
html = html.replace("<footer>W. Jeff Cunningham &middot; Vancouver, BC</footer>",
    "<footer>&copy; 1998-2026 W. Jeff Cunningham. All rights reserved. Vancouver, BC. "
    "<a href=\"/notices/\">Notices</a> (copyright, trademarks)</footer>")

ASCII = [("&mdash;", "-"), ("\u2014", "-"), ("&ndash;", "-"), ("\u2013", "-"),
         ("&rsquo;", "'"), ("&lsquo;", "'"), ("\u2019", "'"), ("\u2018", "'"),
         ("&ldquo;", '"'), ("&rdquo;", '"'), ("\u201c", '"'), ("\u201d", '"'),
         ("&middot;", "-"), ("\u00b7", "-"), ("&hellip;", "..."), ("\u2026", "...")]
for a, b in ASCII:
    html = html.replace(a, b)
open("index.html", "w").write(html)
print(total, "rows")
