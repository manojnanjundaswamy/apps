# Builds the studio's site: a gallery with one scene per product, a page for each, sitemap and robots.
import os,html,json,datetime
from PIL import Image
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D='D:/Vimora/';OUT=ROOT+'/assets/g/';os.makedirs(OUT,exist_ok=True)
BASE='https://apps.manojnanjundaswamy.com'
YEAR=datetime.date.today().year

def pic(name,src,size=None,crop=None,q=82):
    p=OUT+name+'.webp'
    if not os.path.exists(p):
        m=Image.open(D+src);m=m.convert('RGBA' if m.mode in('RGBA','P') else 'RGB')
        if crop: w,h=m.size;m=m.crop((int(w*crop[0]),int(h*crop[1]),int(w*crop[2]),int(h*crop[3])))
        if size: m.thumbnail((size,size),Image.LANCZOS)
        m.save(p,quality=q,method=6)
    w,h=Image.open(p).size
    return f'/assets/g/{name}.webp',w,h
def img(t,alt,cls='',lazy=True): s,w,h=t;return f'<img src="{s}" width="{w}" height="{h}" alt="{html.escape(alt)}"{f" class={chr(34)}{cls}{chr(34)}" if cls else ""}{" loading=lazy decoding=async" if lazy else " fetchpriority=high"}>'
S='releases/untangle-art/store-assets/store-screenshots-v1/';PS='releases/play/shots/'
PLAY=lambda p,m:f'https://play.google.com/store/apps/details?id={p}&referrer=utm_source%3Dwebsite%26utm_medium%3D{m}'

# id, name, kind, colours (ground, ink, accent), one line, words, state, art, shots
P=[
 dict(id='untangleart',name='Untangle Art',full='Untangle Art: Arrow Escape',pkg='com.vimora.untangleart',live=True,cat='PuzzleGame',ground='#0E1A3E',ink='#F6F0DE',acc='#7FE3C4',
  line='Tap the arrows out, one by one. What’s left is a picture.',
  title='Untangle Art: Arrow Escape Puzzle Game for Android',desc='A calm arrow puzzle: tap each arrow out in the right order, clear the maze and reveal the hidden picture. No timer, plays offline, a new puzzle every day.',
  art=lambda:pic('ua-reveal',S+'03-reveal.png',1100,(.20,.36,.82,.72)),shots=[(S+'01-hero.png','Half a peacock drawn as a tangle of arrows, half as the finished picture'),(S+'02-tap.png','A finger taps an arrow and it slides out of the whale'),(S+'04-gallery.png','The gallery of finished pictures'),(S+'06-daily.png','A calendar with a new puzzle for every day')],
  how=['Every arrow points the way it will fly.','Tap one with a free path and it slides off the board.','If another arrow is in the way, clear that one first.','When the last arrow leaves, the board turns over and shows its picture.'],
  more='Every board is drawn from its own picture: animals, landmarks, creatures from old stories. The first ones take a minute. Later ones hold hundreds of arrows, and you’ll want tea.',
  faq=[('Is there a timer?','No. You have three hearts for each level, and all the time you like.'),('Does it work offline?','Yes. You can play every level without the internet.'),('Are there ads?','Never during a puzzle, and none at all in your first levels. Videos for an extra heart or a hint are always your choice.'),('Is it on iPhone?','The app is for Android phones and tablets. You can play the first levels in any browser, on iPhone too.')]),
 dict(id='getoffmyphone',name='Get Off My Phone',full='Get Off My Phone: App Blocker',pkg='com.vimora.getoffmyphone',app=True,cat='ProductivityApplication',ground='#F4B41A',ink='#2C1433',acc='#2C1433',line='An elephant sits on the apps you can’t stop opening. He asks why.',
  title='Get Off My Phone: App Blocker That Blocks Reels and Shorts',desc='An app blocker with an elephant who asks why before you scroll. Block apps, Instagram Reels and YouTube Shorts on Android. No ads, no sign-up. In early testing.',
  art=lambda:pic('gomp','releases/get-off-my-phone/store/phone-8.png',1100,(0,.20,1,.70)),shots=[('releases/get-off-my-phone/store/phone-%d.png'%i,t) for i,t in [(1,'The elephant asks: why YouTube?'),(2,'Reels counted one by one'),(3,'Asking for longer gives three minutes, then two'),(4,'A rule written as a sentence'),(5,'YouTube, only useful videos'),(6,'The first screen, with Focus'),(7,'Screen time by the hour')]],
  how=['Choose the apps, or only Reels and Shorts.','Open one, and he’s sitting on it. Tap a reason, or tap the microphone and say it.','He gets up for as long as your reason needs.','No reason? You’ll probably laugh, and put the phone down.'],more='“Just five minutes,” you said at noon. It was eleven. He wrote it in his diary.',
  feats=[('Block apps, or only the bad part','Close Reels and Shorts, and keep messages and search open.'),('Longer has its price','Need more time? Say what’s left to do, wait a few seconds, and get a little less each time. After the third, the app rests for half an hour.'),('Count Reels, not hours','Choose a number. He counts every one, then stops you.'),('Rules you can read','“After 30 Reels, close them until tomorrow.” Say it aloud, or tap a word to change it.'),('YouTube, only what you came for','He covers the videos that have nothing to do with what you said.'),('Focus with company','25, 50 or 90 minutes, with rain, waves or a fire. He sits and reads along.'),('Friends','Focus together and compare the week. It’s the only part that goes online.')],
  faq=[('Can it block only Reels and Shorts?','Yes. Messages, search and ordinary videos stay open. <a href="/guides/block-reels-keep-messages/">How that works on Android</a>.'),('Can I get locked out?','No. In an emergency, hold the button for ten seconds and he lets you in. Calls and settings are never blocked, and you can switch him off at any time.'),('Does anyone hear what I say?','No. The microphone starts only when you tap it, and your words are understood on the phone and stay there.'),('When can I use it?','It’s in testing on Google Play, and you can join now on the page “Play early”.')]),
 dict(id='vimoramoney',name='Vimora Money',url='https://vimoramoney.com/',live=True,web=True,ground='#0B5D49',ink='#FFFFFF',acc='#FFC24B',line='Say what you spent. It’s already organized.',art=lambda:pic('money','releases/money/store/feature.png',1100,(.585,0,1,1)),cta='Open Vimora Money'),
 dict(id='vimoravoice',name='Vimora Voice',full='Vimora: Voice Typing & Notes',pkg='com.vimora.voice',live=True,ground='#0B0913',ink='#FFFFFF',acc='#FF7AA8',cat='ProductivityApplication',app=True,line='Say it once. It’s organized. Notes, to-dos, reminders and meetings, in 40 languages.',
  title='Vimora Voice: Voice Typing, Notes and Meeting Notes, Offline',desc='Voice typing in any app, voice notes that turn into to-dos and reminders, meeting notes and a two-person translator. 40+ languages, offline, no account. On Google Play for Android.',
  art=lambda:pic('voice','releases/quick-capture/store/feature.png',1100,(.545,0,1,1)),shots=[('releases/quick-capture/store/phone-%d.png'%i,t) for i,t in [(1,'Stop typing, start talking: voice typing in a chat'),(2,'One sentence becomes a reminder, a shopping list and a note about money'),(3,'A meeting written up, with who does what'),(4,'Two people, two languages, one phone'),(5,'Ask what you said, and get the note it came from'),(6,'It works in airplane mode'),(7,'More than 40 languages'),(8,'Your day, listed for you')]],
  how=['Tap the small bubble beside any text box and talk.','Your words appear, without the ums and slips.','Or say a note: “Remind me at six to call Mum, and buy milk.”','Each part lands in its own list, and the reminder is set.'],more='“Buy milk and eggs, and Sam owes me twenty.” One breath, three lists.',
  feats=[('Voice typing in any app','Chats, email, notes and search. Say “my email” and your whole address is typed.'),('Notes that organize themselves','To-dos, reminders, shopping and money are picked out of what you say. Undo is one tap.'),('Meetings and lectures','Record up to two hours with the screen off. Afterwards you see what was decided and who does what.'),('A translator for two','Put the phone between you. Each of you reads the other in your own language.'),('More than 40 languages','Hindi, Kannada, Tamil, Telugu, Spanish, French, German, Japanese, Arabic and more. Mix them the way you talk.'),('Ask your notes','“What does Sam owe me?” You get the answer, and the note it came from.')],
  faq=[('Where do my words go?','Nowhere. Speech is turned into text on your phone, and your notes stay there unless you share them.'),('Does it work offline?','Yes, after downloading the speech files once. <a href="/guides/offline-voice-typing-hindi-kannada/">How well it does in Hindi, Kannada and other languages</a>.'),('What does it cost?','A free version covers 2,000 words of voice typing and notes a week. Pro has no weekly limit and is free for 15 days.'),('Why does it ask for accessibility?','The bubble needs it to find the text box and type into it. You choose whether to turn it on, and nothing on your screen is collected.'),('Which phones does it work on?','Android phones and tablets, from Android 10. It isn’t on iPhone yet.')]),
 dict(id='bedtimebarn',name='Bedtime Barn',full='Bedtime Barn: Shikaku Puzzle',pkg='com.vimora.bedtimebarn',live=True,cat='PuzzleGame',ground='#3B1F86',ink='#FFFFFF',acc='#FFD468',line='Every animal needs a bed. A number puzzle for sleepy evenings.',
  title='Bedtime Barn: Shikaku Puzzle Game for Android',desc='A calm Shikaku puzzle for Android: draw a bed of the right size for every animal and fill the farm. No timer, works offline, a new farm every day.',
  art=lambda:pic('barn','games/bedtime-barn/store/feature_graphic_1024x500.png',1100,(.49,.02,.95,1)),shots=[('games/bedtime-barn/.godot-rebuild/store/screenshots/1-train-your-brain.png','A farm with numbered animals and their beds'),('games/bedtime-barn/.godot-rebuild/store/screenshots/4-daily-workout.png','A new farm for every day'),('games/bedtime-barn/.godot-rebuild/store/screenshots/5-easy-to-expert.png','Farms from 4 by 4 to 10 by 10'),('games/bedtime-barn/.godot-rebuild/store/screenshots/6-sleepy-friends.png','The animals asleep in their own beds'),('games/bedtime-barn/.godot-rebuild/store/screenshots/7-your-yard.png','The yard where the animals play')],
  how=['Every animal wears a number: that’s how many squares its bed needs.','Drag across the grass to draw a rectangle around one animal.','One animal in each bed, no overlaps, and no square left over.','When the last one lies down, night falls over the farm.'],
  more='Puzzle people know it as Shikaku. Everybody else calls it “just one more farm”.',
  faq=[('What is Shikaku?','A Japanese number puzzle. You divide a grid into rectangles, and each one holds a single number that says how big it is. <a href="/guides/shikaku/">Here is how to solve it</a>.'),('Do I have to guess?','No. Every farm has exactly one answer, and you can find it by thinking. If you’re stuck, a hint shows which animal to look at.'),('Does it work offline?','Yes, and there is no timer.'),('Are there ads?','None in the first ten farms, then few. A single payment removes them.'),('Which phones does it work on?','Android phones and tablets. You can also <a href="/bedtimebarn/p/">play it in the browser</a>, on iPhone too.')]),
 dict(id='sandjam',name='Sand Jam',full='Sand Jam: Color Sort Puzzle',pkg='com.vimora.sandjam',ground='#F7C566',ink='#3B1E12',acc='#C4316B',cat='PuzzleGame',line='Send the right truck, and the whole picture turns to sand.',
  title='Sand Jam: Color Sort Puzzle with Falling Sand',desc='A color sort puzzle where trucks collect falling sand, grain by grain, until the picture is gone. In early testing on Android.',
  art=lambda:pic('sand',PS+'sandjam2/feature.png',1100,(.40,0,.80,1)),shots=[(PS+f'sandjam/phone_{i}.png',t) for i,t in [(1,'Trucks lining up under a sand picture'),(2,'Sand of one color pouring into its truck'),(3,'A level nearly finished'),(4,'The map of levels')]],
  how=['The picture is made of real, falling sand.','Tap a truck that isn’t blocked and it drives to the picture.','It takes only sand of its own color.','Keep a free place in the row, and empty the frame.'],more='It sounds simple until five trucks are waiting and none of them is blue.'),
 dict(id='armytowers',name='Army Towers',full='Army Towers: Real War Strategy',pkg='com.vimora.armytowers',ground='#1B1512',ink='#FFF3E0',acc='#FFC533',cat='StrategyGame',line='Draw a line. Your army takes it.',
  title='Army Towers: Tower Conquest Strategy Game',desc='Draw a line from tower to tower and send soldiers, tanks and helicopters to take them all. A war strategy game for Android, now in early testing.',
  art=lambda:pic('army','releases/play/art/B_army.png',1100,(.42,0,1,1)),shots=[(PS+'armytowers/'+f,t) for f,t in [('1-battle.png','Two armies meet between the towers'),('2-tanks.png','Tanks on the road to an enemy tower'),('3-home.png','The base between battles'),('5-levels.png','The list of battles')]],
  how=['Draw a line from your base to the next tower, and soldiers march.','Where two armies meet, they fight on the open field.','Send soldiers to a factory, and vehicles come out.','Hold every tower and the map is yours.'],more='Every tank costs you soldiers. So: ten people on foot, or one tank?'),
 dict(id='mahjong',name='Mahjong',full='Mahjong for Seniors: Big Tiles',pkg='com.vimora.mahjong',ground='#071F17',ink='#FFF7E6',acc='#FF6A55',cat='PuzzleGame',classic=True,line='Big tiles. Every deal can be won.',
  title='Mahjong Solitaire with Big Tiles, Easy on the Eyes',desc='Mahjong solitaire with extra large tiles, no time limit and deals that can always be won. Made for anyone who is tired of squinting. In early testing on Android.',
  art=lambda:pic('mahjong','releases/play/art/B_mahjong.png',1100,(.42,0,1,1)),shots=[(PS+'mahjong/'+f,t) for f,t in [('2-play.png','A board of large mahjong tiles'),('3-howto.png','A finger shows how two tiles match'),('4-daily.png','The deal of the day'),('1-home.png','The first screen, with large buttons')]],
  how=['Find two tiles with the same face.','Both must be free on the left or the right.','Tap them and they leave the table.','Clear the table. If you’re stuck, a shuffle is free.'],more='Tiles you can’t take yet are a shade darker, so your eyes can rest.'),
 dict(id='solitaire',name='Solitaire',full='Klondike Solitaire for Seniors',pkg='com.vimora.solitaire',ground='#0C3A1E',ink='#FFF7E6',acc='#FFCF5C',cat='CardGame',classic=True,line='The one you know, with cards you can read.',
  title='Klondike Solitaire with Large Cards',desc='Classic Klondike solitaire with large, clear cards, one tap to move and deals that can be won. No time limit. In early testing on Android.',
  art=lambda:pic('solitaire','releases/play/art/B_solitaire.png',1100,(.42,0,1,1)),shots=[(PS+'solitaire/'+f,'Klondike solitaire with large cards') for f in ['2-play.png','3-howto.png','4-daily.png','1-home.png']],
  how=['Build the columns down, red on black, black on red.','Turn cards from the pile when you’re stuck.','Bring each suit home, from ace to king.','Tap a card and it goes where it fits.'],more='No coins raining over the cards. Just the cards.'),
 dict(id='sudoku',name='Sudoku',full='Sudoku Large Print: Easy',pkg='com.vimora.sudoku',ground='#0A1236',ink='#FFFFFF',acc='#FFD84D',cat='PuzzleGame',classic=True,line='Large print, and hints that tell you why.',
  title='Large Print Sudoku with Hints That Explain',desc='Sudoku with large print numbers and hints that explain the next step instead of just filling it in. Easy to expert, no time limit. In early testing on Android.',
  art=lambda:pic('sudoku','releases/play/art/B_sudoku.png',1100,(.52,0,1,1)),shots=[(PS+'sudoku/'+f,'Sudoku with large print numbers') for f in ['2-play.png','3-howto.png','4-daily.png','1-home.png']],
  how=['Every row, column and box holds 1 to 9 once.','Tap a square, then a number.','Stuck? The hint shows where to look, and why.','A new puzzle every day.'],more='The hint is the good part. It teaches you the trick, so next time you don’t need it.'),
 dict(id='wordsearch',name='Word Search',full='Word Search: Large Print Easy',pkg='com.vimora.wordsearch',ground='#3A1B12',ink='#FFF3E6',acc='#FFB08F',cat='WordGame',classic=True,line='Fifty-six themes, letters as big as your thumb.',
  title='Word Search with Large Print Letters',desc='Word search puzzles with large letters and 56 friendly themes, easy to hard. No time limit. In early testing on Android.',
  art=lambda:pic('wordsearch','releases/play/art/B_wordsearch.png',1100,(.46,0,1,1)),shots=[(PS+'wordsearch/'+f,'A word search with large letters') for f in ['2-play.png','3-howto.png','4-daily.png','1-home.png']],
  how=['The words to find are under the grid.','They run across and down, and slantwise in the harder ones.','Slide a finger from the first letter to the last.','Stuck? A hint makes the first letter glow.'],more='Good with a cup of tea, or while someone else watches the news.'),
]
BY={p['id']:p for p in P}
MARK='<svg class="mark" viewBox="0 0 64 56" aria-hidden="true"><path d="M2 6h17l13 27 8-16h17L39 50a8 8 0 0 1-14 0Z" fill="currentColor"/><path d="M36 6h26l-6 14H43Z" fill="#FF6F59"/></svg>'
FONT='<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wdth,wght@12..96,75..100,500..800&family=Instrument+Sans:wght@400;500;600&display=swap">'

TABS=[('games','/games/','Games'),('apps','/apps/','Apps'),('studio','/studio/','Studio'),('early','/early/','Play early')]
ME='https://www.manojnanjundaswamy.com/'
def page(path,title,desc,body,ld,image,cls='',ground='#FFFFFF',tab=''):
    nav=''.join(f'<a href="{u}"{" aria-current=page" if k==tab else ""}>{n}</a>' for k,u,n in TABS)
    u=BASE+path
    t=f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="{u}">
<meta property="og:type" content="website"><meta property="og:site_name" content="Vimora Studio"><meta property="og:title" content="{html.escape(title)}"><meta property="og:description" content="{html.escape(desc)}"><meta property="og:url" content="{u}"><meta property="og:image" content="{BASE}{image}"><meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="{ground}">
<link rel="icon" href="/assets/g/v.svg" type="image/svg+xml">
{FONT}
<link rel="stylesheet" href="/assets/g/site.css">
<script type="application/ld+json">{json.dumps(ld,ensure_ascii=False)}</script>
</head>
<body class="{cls}">
<a class="skip" href="#main">Skip to the content</a>
<header class="bar"><a class="home" href="/" aria-label="Vimora Studio, home">{MARK}<span>Vimora</span></a><nav aria-label="Main">{nav}<a class="me" href="{ME}">Manoj<span>’s site</span></a></nav></header>
<main id="main">
{body}
</main>
<footer class="foot"><div>{MARK}<p>Vimora Studio is one person, Manoj Nanjundaswamy, in Bangalore.</p><p><a href="{ME}">Manoj’s own site, with work and CV</a></p></div>
<div class="cols"><div><h2><a href="/games/">Games</a></h2>{''.join(f'<a href="/{p["id"]}/">{p["name"]}</a>' for p in P if not p.get('app') and not p.get('web'))}</div><div><h2><a href="/apps/">Apps</a></h2>{''.join(f'<a href="{p.get("url") or "/"+p["id"]+"/"}">{p["name"]}</a>' for p in P if p.get('app') or p.get('web'))}</div><div><h2><a href="/studio/">Studio</a></h2><a href="/studio/">How it’s made</a><a href="/guides/">Guides</a><a href="/early/">Play early</a><a href="mailto:support@manojnanjundaswamy.com">Write to me</a></div></div>
<p class="small"><a href="mailto:support@manojnanjundaswamy.com">support@manojnanjundaswamy.com</a> <span>© {YEAR} Vimora Studio</span></p></footer>
<script src="/assets/g/site.js" defer></script>{'<script src="/assets/g/shikaku.js" defer></script>' if path=="/guides/shikaku/" else ""}
</body>
</html>
'''
    f=ROOT+path+'index.html';os.makedirs(os.path.dirname(f),exist_ok=True);open(f,'w',encoding='utf8',newline='\n').write(t)

def button(p,m):
    if p.get('soon'): return f'<a class="btn" href="mailto:support@manojnanjundaswamy.com?subject=Tell%20me%20when%20{p["name"].replace(" ","%20")}%20is%20out">Tell me when it’s out</a>'
    if p.get('web'): return f'<a class="btn" href="{p["url"]}">{p["cta"]}</a>'
    if p.get('live'): return f'<a class="btn" href="{PLAY(p["pkg"],m)}">Get it on Google Play</a>'
    return f'<a class="btn" href="/early/#{p["id"]}">{"Try" if p.get("app") else "Play"} it early</a>'
def state(p): return 'Coming soon' if p.get('soon') else 'On the web' if p.get('web') else 'On Google Play' if p.get('live') else 'In testing'
def scene(p,i):
    a=p['art']();link=p.get('url') or f'/{p["id"]}/'
    return f'''<article class="scene {'flip' if i%2 else ''}" style="--g:{p['ground']};--i:{p['ink']};--a:{p['acc']}">
<div class="say"><p class="state">{state(p)}</p><h3><a href="{link}">{p['name']}</a></h3><p class="line">{p['line']}</p><p class="do">{button(p,'home')}{'' if p.get('web') else f'<a class="more" href="{link}">See how it plays</a>' if p.get('cat') and not p.get('app') else f'<a class="more" href="{link}">See more</a>'}</p></div>
<a class="art" href="{link}" tabindex="-1" aria-hidden="true">{img(a,'')}</a></article>'''

def tiles(L): return '<div class="four">'+''.join(f"""<a class="tile" style="--g:{p['ground']};--i:{p['ink']}" href="{p.get('url') or '/'+p['id']+'/'}">{img(p['art'](),'')}<b>{p['name']}</b><span>{p['line']}</span></a>""" for p in L)+'</div>'
games=[BY[k] for k in ['untangleart','bedtimebarn','sandjam','armytowers']];classics=[p for p in P if p.get('classic')];apps=[BY['vimoravoice'],BY['getoffmyphone'],BY['vimoramoney']]
LION=pic('lion',S+'03-reveal.png',900,(.20,.385,.82,.705))
home=f'''<section class="hero"><div class="intro"><h1>Small things, <br>made with <br class="wide">care.</h1><p>Puzzles to unwind with and apps that listen. Made by one person, tested by kind strangers, with no tricks to keep you hooked.</p><p class="try">Go on, tap an arrow.</p></div>
<div class="toy" id="toy" data-lion="{LION[0]}"><canvas width="720" height="720" aria-label="A small arrow puzzle. Tap the arrows whose way is free until a picture shows." role="img"></canvas><p class="done" hidden><b>A lion. Well done.</b> <a class="btn" href="{PLAY('com.vimora.untangleart','toy')}">More in Untangle Art</a> <button class="again" type="button">Play again</button></p></div></section>
<section class="first"><h2>Start here</h2>{scene(BY['untangleart'],0)}{scene(BY['vimoravoice'],1)}{scene(BY['getoffmyphone'],0)}{scene(BY['vimoramoney'],1)}</section>
<section class="shelf" aria-labelledby="gm"><div class="shelf-head"><h2 id="gm">Games</h2><p>Puzzles for the evening, and one small war.</p></div>{tiles(games[1:]+classics[:1])}<p class="all"><a class="btn" href="/games/">All {len(games)+len(classics)} games</a></p></section>
<section class="plain"><h2>How things are made here</h2><p>Nothing ships until it can be put down easily. No ads in the middle of a puzzle, no fake countdowns, and anything that costs money says so first. If an app needs your microphone or your screen, it tells you why before it asks.</p><p>If something is broken, <a href="mailto:support@manojnanjundaswamy.com">write to me</a>. I answer.</p></section>'''
org={'@type':'Organization','@id':BASE+'/#studio','name':'Vimora Studio','url':BASE+'/','logo':BASE+'/assets/g/v.svg','founder':{'@type':'Person','name':'Manoj Nanjundaswamy','url':'https://manojnanjundaswamy.com/'},'email':'support@manojnanjundaswamy.com'}
page('/','Vimora Studio: calm puzzle games and apps that listen','Untangle Art, Sand Jam, Bedtime Barn, large print classics, Get Off My Phone, Vimora Money and Vimora Voice. Small games and apps for Android and the web, made by one person in Bangalore.',home,{'@context':'https://schema.org','@graph':[org,{'@type':'WebSite','url':BASE+'/','name':'Vimora Studio','publisher':{'@id':BASE+'/#studio'}},{'@type':'ItemList','itemListElement':[{'@type':'ListItem','position':i+1,'name':p['name'],'url':p.get('url') or f'{BASE}/{p["id"]}/'} for i,p in enumerate(P)]}]},'/assets/g/og.jpg','front')

def listing(L): return {'@context':'https://schema.org','@graph':[org,{'@type':'ItemList','itemListElement':[{'@type':'ListItem','position':i+1,'name':p['name'],'url':p.get('url') or f'{BASE}/{p["id"]}/'} for i,p in enumerate(L)]}]}
page('/games/','Calm puzzle games and large print classics for Android: Vimora Studio','Arrow puzzles, falling sand, sleepy animals, a quick war, and large print Mahjong, Solitaire, Sudoku and Word Search. Fair about ads, playable offline.',f'''<header class="lead-in"><h1>Games</h1><p>Two are on Google Play. The others are in testing, and you can play them early. Or <a href="/untangleart/play/">play Untangle Art right here</a>.</p></header>{''.join(scene(p,i) for i,p in enumerate(games))}<section class="shelf" aria-labelledby="cl"><div class="shelf-head"><h2 id="cl">The classics, in large print</h2><p>For anyone who has ever said “who can read this?”</p></div>{tiles(classics)}</section>''',listing(games+classics),'/assets/g/og.jpg','inner',tab='games')
page('/apps/','Apps that listen: app blocker, voice notes and money tracker by Vimora Studio','Get Off My Phone blocks Reels and Shorts, Vimora Voice turns talking into notes, and Vimora Money keeps track of what you spend when you say it.',f'''<header class="lead-in"><h1>Apps</h1><p>Three helpers you simply talk to: for your notes, your habits and your money.</p></header>{''.join(scene(p,i) for i,p in enumerate(apps))}''',listing(apps),'/assets/g/gomp.webp','inner',tab='apps')
STUDIO=[('A puzzle starts as a picture','Every board in Untangle Art is cut from its own drawing into arrows by a program I wrote. It then solves each board itself and throws away the ones with dead ends.','lion'),('The elephant has joints','He is a felt toy in pieces: head, ears, trunk, cape. The phone moves them on springs, so he never plays the same clip twice.','gomp'),('The sand is real, almost','Each grain in Sand Jam falls by itself and finds its own place. Trucks only take their own color.','sand')]
page('/studio/','How Vimora Studio makes games and apps, one person at a time','Vimora Studio is one person in Bangalore. How a puzzle is cut from a picture, how a felt elephant moves, and what every game here promises.',f'''<header class="lead-in"><h1>One person, many small worlds</h1><p>I’m Manoj. I design, write, draw with machines, test and answer the mail. By day I build backend systems; <a href="{ME}">that story has its own site</a>.</p></header>
<section class="made">{''.join(f'<article><img src="/assets/g/{n if n!="lion" else "ua-reveal"}.webp" alt="" loading="lazy"><div><h2>{h}</h2><p>{t}</p></div></article>' for h,t,n in STUDIO)}</section>
<section class="plain"><h2>What every game promises</h2><ul class="oath"><li>No ads in the middle of a puzzle.</li><li>No countdowns made up to hurry you.</li><li>It plays offline.</li><li>Anything that costs money says so first.</li><li>If it wants your microphone or your screen, it says why before it asks.</li></ul></section>
<section class="plain"><h2>Help a small studio</h2><p>Try a new game or app for two weeks before it comes out. It’s the one thing I can’t do alone.</p><p><a class="btn" href="/early/">Play early</a></p></section>''',{'@context':'https://schema.org','@graph':[org,{'@type':'AboutPage','url':BASE+'/studio/','name':'About Vimora Studio'}]},'/assets/g/og.jpg','inner',tab='studio')

for p in P:
    if not p.get('cat'): continue
    a=p['art']();sh=[(pic(f'{p["id"]}-{i}',s,1000),t) for i,(s,t) in enumerate(p['shots'])]
    others=[BY[k] for k in ['vimoravoice','getoffmyphone'] if k!=p['id']]+[BY['untangleart'],BY['bedtimebarn']] if p.get('app') else [q for q in P if q is not p and q.get('cat') and bool(q.get('classic'))==bool(p.get('classic')) and not q.get('app')][:3] or [BY['untangleart']]
    faq=p.get('faq') or [('When can I play it?','It’s in early testing on Google Play. You can join now, for nothing, on the page “Play early”.'),('Is there a time limit?','No. Take as long as you like.') if p['cat']!='StrategyGame' else ('Do I need the internet?','No. The whole game works offline.'),('Is it free?','Yes. There’s a short ad now and then after a battle you won, never during one, and one purchase removes them. Coins are there if you want them, but you can earn them all by playing.' if p['id']=='armytowers' else 'Yes, with a few ads: now and then between games, never during one. You can remove them with a single purchase.')]
    try_=f'<p class="web"><a href="/untangleart/play/">Play the first levels right here, in the browser</a></p>' if p['id']=='untangleart' and os.path.exists(ROOT+'/untangleart/play/index.html') else '<p class="web"><a href="/bedtimebarn/p/">Play it right here, in the browser</a></p>' if p['id']=='bedtimebarn' else ''
    body=f'''<article class="product" style="--g:{p['ground']};--i:{p['ink']};--a:{p['acc']}">
<div class="top"><div class="say"><p class="state">{state(p)}</p><h1>{p['name']}</h1><p class="line">{p['line']}</p><p class="do">{button(p,'product')}</p>{try_}</div><div class="art">{img(a,p['name']+', the main picture',lazy=False)}</div></div>
<div class="how"><div><h2>{'How it works' if p.get('app') else 'How it plays'}</h2><ol>{''.join(f'<li>{x}</li>' for x in p['how'])}</ol></div><p class="aside">{p['more']}</p></div>
{f'<section class="feats"><h2>What it does</h2><dl>'+''.join(f'<div><dt>{h}</dt><dd>{t}</dd></div>' for h,t in p['feats'])+'</dl></section>' if p.get('feats') else ''}
<div class="shots" role="group" aria-label="Pictures">{''.join(img(x,t) for x,t in sh)}</div>
<div class="ask"><h2>Good questions</h2><dl>{''.join(f'<dt>{q}</dt><dd>{r}</dd>' for q,r in faq)}</dl><p class="links"><a href="/{p['id']}/privacy/">Privacy</a> <a href="mailto:support@manojnanjundaswamy.com?subject={p['name'].replace(' ','%20')}">Ask something else</a></p></div>
<div class="next"><h2>Also from here</h2><div class="four">{''.join(f"""<a class="tile" style="--g:{q['ground']};--i:{q['ink']}" href="/{q['id']}/">{img(q['art'](),'')}<b>{q['name']}</b><span>{q['line']}</span></a>""" for q in others)}</div></div></article>'''
    ld={'@context':'https://schema.org','@graph':[org,{'@type':'MobileApplication' if p.get('app') else ['VideoGame','MobileApplication'],'name':p['full'],'description':p['desc'],'url':f'{BASE}/{p["id"]}/','image':BASE+a[0],'operatingSystem':'Android','applicationCategory':'ProductivityApplication' if p.get('app') else 'GameApplication',**({} if p.get('app') else {'genre':{'PuzzleGame':'Puzzle','StrategyGame':'Strategy','CardGame':'Card','WordGame':'Word'}[p['cat']]}),'author':{'@id':BASE+'/#studio'},**({'offers':{'@type':'Offer','price':'0','priceCurrency':'USD','url':'https://play.google.com/store/apps/details?id='+p['pkg']}} if p.get('live') else {})},{'@type':'FAQPage','mainEntity':[{'@type':'Question','name':q,'acceptedAnswer':{'@type':'Answer','text':r}} for q,r in faq]}]}
    page(f'/{p["id"]}/',p['title'],p['desc'],body,ld,a[0],'inner',p['ground'],'apps' if p.get('app') else 'games')

need={'getoffmyphone':0,'wordsearch':1,'solitaire':2}
test=sorted([p for p in P if p.get('pkg') and not p.get('live') and not p.get('soon')],key=lambda p:need.get(p['id'],9))
early=f'''<article class="early"><h1>Try it before everyone else</h1><p class="lead">A new game or app needs a few people who keep it on their phone for two weeks. That’s all it takes, it costs nothing, and you’ll have shaped it.</p>
<ol class="steps"><li><b>Join the group of testers</b><p>It’s a Google group. Use the same Google account as on your phone.</p><a class="btn" href="https://groups.google.com/g/untangle-art-testers">Join the group</a></li><li><b>Pick one and tap “Become a tester”</b><ul class="pick">{''.join(f"""<li id="{p['id']}"><span>{p['name']}{"<small>needs you most</small>" if p["id"] in need else ""}</span><a href="https://play.google.com/apps/testing/{p['pkg']}">Become a tester</a></li>""" for p in test)}</ul></li><li><b>Keep it for 14 days</b><p>Use it when you feel like it. If something is odd, <a href="mailto:support@manojnanjundaswamy.com">tell me</a>.</p></li></ol></article>'''
page('/early/','Try new Android games and apps early: test for Vimora Studio','Join a small group that tries new Android games and apps before they come out: Get Off My Phone, Sand Jam, Army Towers, large print Mahjong, Solitaire, Sudoku and Word Search. Free.',early,{'@context':'https://schema.org','@graph':[org]},'/assets/g/og.jpg','inner',tab='early')

import sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from guides import make
GUIDES=make(page,BASE,PLAY,org,html)

# Sharing picture, mark, sitemap, robots
o=Image.new('RGB',(1200,630),'#0E1A3E');x=0
for k in ['ua-reveal','sand','barn','army']:
    m=Image.open(OUT+k+'.webp').convert('RGB');s=630/m.height;m=m.resize((int(m.width*s),630));c=(m.width-300)//2;o.paste(m.crop((c,0,c+300,630)),(x,0));x+=300
o.save(OUT+'og.jpg',quality=86)
open(OUT+'v.svg','w').write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 56"><style>.a{fill:#16213A}@media(prefers-color-scheme:dark){.a{fill:#fff}}</style><path class="a" d="M2 6h17l13 27 8-16h17L39 50a8 8 0 0 1-14 0Z"/><path d="M36 6h26l-6 14H43Z" fill="#FF6F59"/></svg>')
urls=['/','/games/','/apps/','/studio/']+[f'/{p["id"]}/' for p in P if not p.get('url') and os.path.exists(f'{ROOT}/{p["id"]}/index.html')]+GUIDES+['/early/']+(['/untangleart/play/'] if os.path.exists(ROOT+'/untangleart/play/index.html') else [])
open(ROOT+'/sitemap.xml','w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'<url><loc>{BASE}{u}</loc><lastmod>{datetime.date.today()}</lastmod></url>\n' for u in urls)+'</urlset>\n')
open(ROOT+'/robots.txt','w').write(f'User-agent: *\nAllow: /\n\nSitemap: {BASE}/sitemap.xml\n')
print(len(urls),'pages', sum(os.path.getsize(OUT+f) for f in os.listdir(OUT))//1024,'KB of pictures')
