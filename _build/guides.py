"""Pages that answer one question each. Every fact here was checked on the date the page shows; change the date with the fact."""
def make(page, BASE, PLAY, org, html):
    DAY='25 December 2026'; ISO='2026-12-25'
    G=[]
    def guide(slug,title,desc,h1,lead,body,faq,image,cta):
        path=f'/guides/{slug}/'
        ld={'@context':'https://schema.org','@graph':[org,{'@type':'Article','headline':h1,'description':desc,'datePublished':ISO,'dateModified':ISO,'image':BASE+image,'mainEntityOfPage':BASE+path,'author':{'@type':'Person','name':'Manoj Nanjundaswamy','url':'https://www.manojnanjundaswamy.com/'},'publisher':{'@id':BASE+'/#studio'}},
          {'@type':'FAQPage','mainEntity':[{'@type':'Question','name':q,'acceptedAnswer':{'@type':'Answer','text':r}} for q,r in faq]}]}
        b=f'''<article class="guide"><header><h1>{h1}</h1><p class="lead">{lead}</p><p class="by">By Manoj Nanjundaswamy, who makes the app described here. Checked on {DAY}.</p></header>
{body}
<section><h2>Short questions</h2><dl>{''.join(f'<dt>{q}</dt><dd>{r}</dd>' for q,r in faq)}</dl></section>
<p class="end">{cta}</p></article>'''
        page(path,title,desc,b,ld,image,'inner'); G.append((path,h1,desc))
    btn=lambda pkg,m,t:f'<a class="btn" href="{PLAY(pkg,m)}">{t}</a>'

    guide('shikaku','Shikaku: Rules, How to Solve It, and a Puzzle to Play | Android App',
     'What Shikaku is, its three rules, five ways to solve it without guessing, and puzzles to play on this page. Also as an Android app.',
     'Shikaku: how it works, and how to solve it',
     'Shikaku is a number puzzle from Japan. You cut a grid into rectangles. Each rectangle holds one number, and that number is its size. You can play one right here.',
     '''<section class="play" id="shikaku" aria-label="Shikaku puzzle"><div class="sk-bar" role="group" aria-label="Size"><button type="button" data-n="0" aria-pressed="true">4 × 4</button><button type="button" data-n="1" aria-pressed="false">5 × 5</button><button type="button" data-n="2" aria-pressed="false">6 × 6</button></div><div class="sk"></div><p class="sk-say" aria-live="polite">Drag from one corner of a rectangle to the other. Tap a rectangle to remove it.</p></section>
<section><h2>The three rules</h2><ol><li>Divide the whole grid into rectangles. Squares count as rectangles.</li><li>Every rectangle contains exactly one number.</li><li>The number says how many squares the rectangle covers.</li></ol><p>A 4 can be 1 × 4, 4 × 1 or 2 × 2. A 5 can only be a straight line, and so can a 3 or a 7. Nothing may overlap, and no square may be left over.</p></section>
<section><h2>Five ways to solve it without guessing</h2>
<h3>Begin with what can only go one way</h3><p>A 1 is finished at once. A 3 in a corner can lie in two directions at most, and often a neighbouring number blocks one of them.</p>
<h3>Look at the large numbers</h3><p>In a small grid, a 6 has very few places where it fits. Try each shape in your head and drop those that would swallow a second number.</p>
<h3>Ask who can reach a lonely square</h3><p>Pick an empty square in a corner. If only one number is close enough to cover it, that rectangle has to stretch there.</p>
<h3>Find the squares that every option shares</h3><p>When a number has two or three possible rectangles, some squares are in all of them. Those squares are taken, so other rectangles can’t use them.</p>
<h3>Count what is left</h3><p>Near the end, the squares that remain often have the shape of the last rectangle.</p></section>
<section><h2>Where it comes from</h2><p>Yoshinao Anpuku, then a mathematics student at Kyoto University, invented it in 1989. The puzzle magazine Nikoli published it. The Japanese name is short for “divide into rectangles”, and in English it is also called Rectangles or Divide by Box (<a href="https://en.wikipedia.org/wiki/Shikaku">Wikipedia</a>, <a href="https://atlasobscura.com/articles/nikoli-puzzle-communication">Atlas Obscura</a>).</p></section>
<section><h2>Shikaku on an Android phone</h2><p><a href="/bedtimebarn/">Bedtime Barn</a> is my Shikaku game for Android. The numbers hang on animals, and the rectangles are their beds. The farms grow from 4 × 4 to 10 × 10, each has exactly one answer, and there is a new one for everybody every day. It has no timer and works without internet. There are no ads in the first ten farms and few after that; one payment removes them.</p></section>''',
     [('Is there a Shikaku app for Android?','Yes. Bedtime Barn is a Shikaku game for Android phones and tablets, free on Google Play, with a new puzzle every day. It works offline and has no timer.'),
      ('Do I ever have to guess?','Not in a well-made puzzle. It has one answer, and you can reach it by thinking.'),
      ('Is Shikaku like Sudoku?','Both are logic puzzles without words. Sudoku is about which number goes where. In Shikaku the numbers are given, and you find the shapes.'),
      ('Is it good for beginners?','Yes. A 4 × 4 grid takes about a minute, and the rules fit in one sentence.')],
     '/assets/g/barn.webp',btn('com.vimora.bedtimebarn','guide_shikaku','Get Bedtime Barn on Google Play'))

    guide('offline-voice-typing-hindi-kannada','Offline Voice Typing in Hindi, Kannada and Other Indian Languages (Android)',
     'How to type by voice in Hindi, Kannada, Telugu, Bengali or Marathi without internet on Android, what to download first, and how many words go wrong in our test.',
     'Voice typing without internet, in Hindi, Kannada and more',
     'You can speak into any Android app and see your words typed, even in airplane mode. The speech files for your language are downloaded once, over Wi-Fi. This is how it works, and how well.',
     '''<section><h2>How to set it up</h2><ol><li>Install <a href="/vimoravoice/">Vimora Voice</a> on a phone with Android 10 or newer.</li><li>Choose your language. The speech files for one Indian language are about 140 MB, so use Wi-Fi.</li><li>Turn on the bubble if you want to type in other apps. Android asks for the accessibility permission, because the app has to find the text box.</li><li>Open a chat, tap the bubble and talk. Try it in airplane mode: nothing is sent anywhere.</li></ol></section>
<section><h2>How many words go wrong</h2><p>We ran 15 recordings of real speakers in each language through the speech models, on 5 December 2026. The recordings come from <a href="https://huggingface.co/datasets/google/fleurs">FLEURS</a>, a public collection by Google. The speakers read long, encyclopedia-like sentences, which are harder than everyday notes.</p>
<table><caption>Words written wrongly, out of 100</caption><thead><tr><th scope="col">Language</th><th scope="col">Wrong words</th></tr></thead><tbody><tr><td>Hindi</td><td>4.2</td></tr><tr><td>Kannada</td><td>6.2</td></tr><tr><td>Bengali</td><td>6.7</td></tr><tr><td>Marathi</td><td>9.3</td></tr><tr><td>Telugu</td><td>9.9</td></tr><tr><td>Punjabi</td><td>11.7</td></tr><tr><td>Malayalam</td><td>13.6</td></tr><tr><td>Gujarati</td><td>14.2</td></tr><tr><td>Tamil</td><td>17.2</td></tr><tr><td>Urdu</td><td>22.1</td></tr></tbody></table>
<p>Fifteen recordings is a small sample, and I made the test myself. A noisy room or a strong dialect gives worse results. Tamil and Urdu are clearly weaker than Hindi today.</p></section>
<section><h2>Mixing English with your own language</h2><p>Most of us say “meeting” and “order” in the middle of a Kannada or Hindi sentence. The app expects that. For Hindi you choose how it is written: in Devanagari, in English letters (“kal milte hain”), or mixed.</p></section>
<section><h2>More than typing</h2><p>You can also speak a note, such as “remind me at six to call Amma, and buy milk and curd”. The reminder and the shopping list are filled in from that one sentence.</p></section>
<section><h2>What it costs</h2><p>2,000 words of voice typing and notes a week are free, with English and one more language. Pro has no weekly limit and includes every language. It costs ₹69 a month in India, after 15 days without paying. There are no ads and there is no account.</p></section>''',
     [('Can I use voice typing in Kannada without internet?','Yes. Vimora Voice for Android turns Kannada speech into text on the phone. You download the speech files once, about 140 MB, and after that it works in airplane mode.'),
      ('Which Indian languages work offline?','Hindi, Kannada, Telugu, Tamil, Marathi, Bengali, Malayalam, Gujarati, Punjabi and Urdu.'),
      ('Is my voice sent to a server?','No. Speech is turned into text on your phone, and your notes stay there unless you share them or back them up.'),
      ('Does it work in WhatsApp?','Yes. The bubble types into the text box of any app, WhatsApp too.')],
     '/assets/g/voice.webp',btn('com.vimora.voice','guide_offline_voice','Get Vimora Voice on Google Play'))

    guide('block-reels-keep-messages','How to Block Instagram Reels but Keep Messages (Android)',
     'Close only Instagram Reels or YouTube Shorts on Android and keep messages, search and normal videos open. What Android itself can do, and what needs an app.',
     'Block Reels and Shorts, and keep your messages',
     'Android can limit a whole app, but not one part of it. To close only Reels or Shorts you need an app that can tell which part of Instagram or YouTube is on the screen.',
     '''<section><h2>What your phone can do without an app</h2><p>Android’s Digital Wellbeing, in the phone’s settings, has app timers. You give Instagram thirty minutes a day, and it closes when they are used up. That is free and already there. But the timer closes all of Instagram, your messages too. If you only want fewer hours, start with it.</p></section>
<section><h2>Closing only the feed</h2><p>Apps that do this use Android’s accessibility permission, because no other way tells them whether you are in Reels or in a chat. It is a strong permission. Before you allow it, the app should tell you what it sees and what leaves the phone. If it doesn’t, choose another.</p></section>
<section><h2>How Get Off My Phone does it</h2><p><a href="/getoffmyphone/">Get Off My Phone</a> is mine. When you open Reels, a felt elephant sits down on it and asks why. Your messages, search and profile stay open.</p><ul><li>Tap a reason, or say it, and he lets you in for that long.</li><li>Or allow yourself a number of videos, for example five. He counts them.</li><li>If you ask for more time, you wait a few seconds and get a little less each time. After the third, it stays closed for half an hour.</li><li>In an emergency you hold a button for ten seconds. You can also switch him off or remove the app at any time.</li></ul><p>What he sees stays on the phone. It is in testing on Google Play now, and <a href="/early/">you can join</a>.</p></section>
<section><h2>Making it last past the first week of January</h2><p>Block one thing, the one you open without thinking. Decide what you do instead, such as a book beside the bed. And leave yourself a way through, or you will switch the blocker off the first time you really need the app.</p></section>''',
     [('Can I block Reels without deleting Instagram?','Yes, on Android, with an app that recognises the Reels page. Messages stay open. Android’s own app timer can only close all of Instagram.'),
      ('Can I block YouTube Shorts but keep normal videos?','Yes, in the same way. Get Off My Phone closes Shorts and leaves search and ordinary videos open.'),
      ('Why does a blocker need the accessibility permission?','It is how an app learns which app or page is on the screen. Read what it says about it before you agree.')],
     '/assets/g/gomp.webp','<a class="btn" href="/early/#getoffmyphone">Try Get Off My Phone early</a>')

    page('/guides/','Guides: Shikaku, offline voice typing, and blocking Reels | Vimora Studio','Short, checked answers: how to solve Shikaku, how to type by voice without internet in Hindi and Kannada, and how to block Reels but keep messages.',
     '<header class="lead-in"><h1>Guides</h1><p>One question each, answered plainly, with the date it was checked.</p></header><ul class="glist">'+''.join(f'<li><a href="{p}"><b>{t}</b><span>{d}</span></a></li>' for p,t,d in G)+'</ul>',
     {'@context':'https://schema.org','@graph':[org,{'@type':'ItemList','itemListElement':[{'@type':'ListItem','position':i+1,'name':t,'url':BASE+p} for i,(p,t,d) in enumerate(G)]}]},'/assets/g/og.jpg','inner')
    return ['/guides/']+[p for p,_,_ in G]
