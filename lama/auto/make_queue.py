# Generates queue.json (machine) and IDEAS.md (human) for the daily Lama reel automation.
import json
# shot: (seconds, mode, scene for the start frame, action for the video, Lama line (Saudi), English subtitle)
H = 'sfx'; S = 'sync'
IDEAS = [
 ('ramadan-lantern-6m', 'رمضان', 'فانوس بطول ٦ أمتار… من مصنعنا لمكانك', 'A 6-meter lantern, from our factory to your venue', [
  (4, H, 'modern Riyadh mall atrium at night, a giant 6-meter traditional Ramadan lantern hangs from steel cables: octagonal gold-painted steel frame, laser-cut gold metal side panels with fine Islamic geometric patterns, onion dome with crescent finial, shoppers below (approved preview image)', 'the lantern lights up from inside, patterned light spreads across the marble floor, shoppers look up', None, None),
  (5, S, 'PRODA metal factory: Lama stands beside the lantern\'s upright octagonal steel frame, a CNC laser cutter cutting a gold metal sheet behind her, stacks of laser-cut gold panels on a rack', 'Lama turns to camera and speaks while the laser cutter works behind her', 'هذا الفانوس بدأ ألواح معدن نقصّها بالليزر في مصنعنا', 'This lantern started as metal sheets we laser-cut in our factory'),
  (5, S, 'same factory: workers fit laser-cut gold panels onto the frame and weld a seam with bright sparks, the onion dome waits on a pallet, Lama in the foreground', 'sparks fly behind her, Lama speaks', 'لحام، دهان ذهبي، وإضاءة… كل شي عندنا', 'Welding, gold finish and lighting, all in-house'),
  (5, S, 'mall atrium, Lama standing under the finished glowing lantern, shoppers passing', 'Lama gestures up at the lantern and speaks', 'ونركّبه في مكانك قبل رمضان', 'And we install it at your venue before Ramadan'),
  (4, S, 'close medium shot of Lama in the atrium, lantern bokeh behind', 'Lama smiles and speaks', 'احجز قبل ٢٠ يناير', 'Book before 20 January')]),
 ('booth-3-mistakes', 'معارض', '٣ أخطاء تخرب بوثك في المعرض', '3 mistakes that ruin your exhibition booth', [
  (4, H, 'exhibition hall, a dull grey booth with no visitors while crowds walk past', 'the booth spotlights switch off one by one with a dull clunk', None, None),
  (5, S, 'Lama standing in front of the dull booth, hall crowd behind', 'Lama points at the booth and speaks', 'أول غلطة: بوث ما يوضح وش تسوي من بعيد', 'Mistake one: nobody can tell what you do from afar'),
  (5, S, 'Lama inside a cramped booth with walls closing in', 'Lama spreads her hands in the tight space and speaks', 'الثانية: ما فيه مكان يوقف فيه الزائر', 'Two: no space for a visitor to stop'),
  (5, S, 'Lama beside dim, flat lighting in the booth', 'Lama looks up at the weak lights and speaks', 'والثالثة: إضاءة ضعيفة تخلي كل شي باهت', 'Three: weak lighting that makes everything dull'),
  (5, S, 'Lama inside a bright, busy, well-lit modern booth full of visitors', 'Lama smiles at camera and speaks', 'خلّ بوثك علينا… من الفكرة للافتتاح', 'Leave your booth to us, from idea to opening')]),
 ('founding-souq-office', 'يوم التأسيس', 'سوق شعبي داخل مقر شركتك', 'A heritage souq inside your headquarters', [
  (4, H, 'a plain modern office lobby', 'the lobby transforms into a heritage souq: wooden stalls, lanterns and sadu fabrics appear, warm light', None, None),
  (5, S, 'Lama in the heritage souq set inside the office lobby', 'Lama speaks to camera', 'يوم التأسيس هالسنة يوافق ١٥ رمضان', 'Founding Day falls on 15 Ramadan this year'),
  (5, S, 'Lama beside a wooden stall with traditional goods, employees browsing', 'Lama gestures to the stalls and speaks', 'نحوّل مقر شركتك لسوق شعبي يعيشه موظفينك', 'We turn your HQ into a souq your staff can live'),
  (5, S, 'close detail of dakakeen, lanterns and sadu pattern, Lama in frame', 'Lama touches the carved wood and speaks', 'دكاكين وبسطات وتفاصيل تراثية… من مصنعنا', 'Stalls and heritage details, from our factory'),
  (4, S, 'medium close shot of Lama in the souq', 'Lama smiles and speaks', 'احجز باقتك قبل ٣١ يناير', 'Book your package before 31 January')]),
 ('booth-timeline', 'معارض', 'كم ياخذ تنفيذ الجناح؟', 'How long does a booth take?', [
  (4, H, 'an empty exhibition hall floor with a taped outline', 'fast time-lapse: a booth assembles itself on the outline, crew moving quickly', None, None),
  (5, S, 'design studio, Lama at a screen showing a 3D booth render', 'Lama turns from the screen and speaks', 'نبدأ بالتصميم… وتعتمده قبل أي تنفيذ', 'We start with the design, you approve it first'),
  (5, S, 'PRODA factory floor, CNC and carpentry behind Lama', 'Lama walks one step forward and speaks', 'بعدها التصنيع في مصنعنا بالرياض', 'Then fabrication in our Riyadh factory'),
  (5, S, 'exhibition hall, crew installing booth panels behind Lama', 'Lama gestures to the crew and speaks', 'والتركيب في موقعك على نفس المقاسات', 'And installation on site, to the same measurements'),
  (6, S, 'Lama in front of a finished small activation booth', 'Lama speaks with a proud smile', 'أسرع جناح سويناه: ٢٤ ساعة تصنيع و٩ ساعات تركيب', 'Our fastest: 24 hours to build, 9 hours to install')]),
 ('ramadan-crescent-entrance', 'رمضان', 'الهلال… أول شي يشوفه زوارك', 'The crescent: the first thing your visitors see', [
  (4, H, 'mall entrance plaza at dusk, sky above', 'a huge illuminated golden crescent descends slowly from the sky and settles above the entrance, soft dust and glow', None, None),
  (5, S, 'Lama at the mall entrance under the glowing crescent', 'Lama looks up then to camera and speaks', 'أول شي يشوفه زوارك في رمضان… الهلال', 'In Ramadan, the first thing visitors see: the crescent'),
  (5, S, 'factory, Lama beside a crescent frame being fitted with LED strips', 'Lama speaks while a worker fits lights', 'نصنعه بأي مقاس وتصميم في مصنعنا', 'Any size and design, made in our factory'),
  (5, S, 'Lama in a hotel lobby with a crescent installation', 'Lama speaks to camera', 'لمول، فندق، أو مقر شركتك', 'For a mall, a hotel or your HQ'),
  (4, S, 'medium close shot of Lama at night with crescent bokeh', 'Lama smiles and speaks', 'نركّبه قبل رمضان ونفكّه بعد العيد', 'Installed before Ramadan, removed after Eid')]),
 ('logo-sculpture', 'مجسمات', 'شعار شركتك… مجسم في الاستقبال', 'Your logo as a sculpture in your lobby', [
  (4, H, 'corporate lobby with an empty plinth', 'an abstract geometric emblem rises from the plinth and turns into a glossy giant 3D sculpture, light sweep', None, None),
  (5, S, 'Lama at a screen showing an abstract emblem as a 3D model', 'Lama turns and speaks', 'عندك شعار؟ نحوله مجسم ثلاثي الأبعاد', 'Have a logo? We turn it into a 3D sculpture'),
  (5, S, 'factory, Lama beside a CNC cutting a foam emblem', 'foam dust in the light, Lama speaks', 'نقصّه بالمقاس، ونكسيه فايبر ودهان', 'Cut to size, coated in fiberglass and paint'),
  (5, S, 'Lama in an elegant corporate reception next to the glossy emblem sculpture', 'Lama gestures to it and speaks', 'ويصير أول شي يشوفه ضيفك في الاستقبال', 'The first thing your guests see at reception'),
  (4, S, 'medium close shot of Lama in the lobby', 'Lama smiles and speaks', 'للمقرات، المعارض، والافتتاحات', 'For HQs, exhibitions and openings')]),
 ('furniture-warehouse', 'تأجير أثاث', 'أكثر من ٤٠٠٠ قطعة أثاث جاهزة لفعاليتك', '4,000+ furniture pieces ready for your event', [
  (4, H, 'a huge warehouse with long rows of event furniture', 'smooth gliding camera move down the aisle, lights switching on row by row', None, None),
  (5, S, 'Lama walking down the warehouse aisle', 'Lama walks and speaks', 'هنا عندنا أكثر من ٤٠٠٠ قطعة أثاث جاهزة', 'We have over 4,000 furniture pieces ready'),
  (5, S, 'Lama sitting on a majlis seating set in the warehouse', 'Lama gestures around and speaks', 'مجالس، كنب، طاولات، وجلسات خارجية', 'Majlis sets, sofas, tables and outdoor seating'),
  (5, S, 'a finished conference hall setup with lounges, Lama standing in it', 'Lama speaks to camera', 'لمعرضك أو مؤتمرك… نوصّل ونركّب', 'For your exhibition or conference, delivered and set up'),
  (4, S, 'medium close shot of Lama in the event hall', 'Lama smiles and speaks', 'كلمنا ونجهز لك المكان كامل', 'Call us and we set up the whole space')]),
 ('ramadan-restaurant-facade', 'رمضان', 'واجهة مطعمك في رمضان', 'Your restaurant facade for Ramadan', [
  (4, H, 'night street, a plain restaurant facade', 'golden arches and lanterns light up across the facade one by one, warm glow, passers-by turn to look', None, None),
  (5, S, 'Lama in front of the plain restaurant facade in the evening', 'Lama speaks to camera', 'الزبون يقرر من الواجهة… قبل لا يدخل', 'Guests decide at the facade, before they walk in'),
  (5, S, 'Lama under a golden arch entrance with lanterns at night', 'Lama gestures to the arch and speaks', 'أقواس ذهبية، فوانيس، وإضاءة دافية', 'Golden arches, lanterns and warm light'),
  (5, S, 'Lama at an outdoor suhoor seating area by the restaurant', 'Lama speaks while guests sit behind', 'وجلسة سحور برّا تشد الناس', 'And an outdoor suhoor corner that draws people in'),
  (4, S, 'medium close shot of Lama at night', 'Lama smiles and speaks', 'جهّز مطعمك قبل ٢٠ يناير', 'Get your restaurant ready before 20 January')]),
 ('founding-horse', 'يوم التأسيس', 'الخيل العربية… مجسم بطول ٣ أمتار', 'The Arabian horse as a 3-meter sculpture', [
  (4, H, 'a desert plaza at golden hour, an Arabian horse galloping toward camera', 'the horse rears and freezes into a gold sculpture with a burst of dust', None, None),
  (5, S, 'factory, Lama beside a large carved foam horse', 'Lama speaks to camera', 'الخيل العربية… من رموز يوم التأسيس', 'The Arabian horse, a Founding Day symbol'),
  (5, S, 'paint booth, horse sculpture being finished, Lama in frame', 'Lama speaks', 'ننحتها بالحجم اللي تبيه ونشطبها في مصنعنا', 'Carved to any size and finished in our factory'),
  (5, S, 'public plaza with the gold horse sculpture and visitors taking photos, Lama beside it', 'Lama gestures to visitors and speaks', 'وتصير نقطة التصوير في احتفالك', 'It becomes the photo spot of your celebration'),
  (4, S, 'medium close shot of Lama in the plaza', 'Lama smiles and speaks', 'احجز قبل ٣١ يناير', 'Book before 31 January')]),
 ('brief-checklist', 'نصائح', 'وش نحتاج منك عشان نبدأ؟', 'What we need from you to start', [
  (4, H, 'Lama at a bright office desk with a notepad', 'three paper notes fly onto the desk one after another with soft paper sounds', None, None),
  (5, S, 'Lama at the desk holding a tape measure', 'Lama speaks to camera', 'أول شي: المساحة ومقاساتها', 'First: the space and its measurements'),
  (5, S, 'Lama holding a printed brand guideline booklet', 'Lama speaks', 'ثاني شي: هويتك أو شعارك', 'Second: your brand identity or logo'),
  (5, S, 'Lama next to a wall calendar without any text', 'Lama taps the calendar and speaks', 'وثالث شي: تاريخ فعاليتك', 'Third: the date of your event'),
  (4, S, 'medium close shot of Lama at the desk', 'Lama smiles and speaks', 'والباقي علينا… من التصميم للتركيب', 'We handle the rest, from design to install')]),
 ('ramadan-tent-corporate', 'رمضان', 'غبقة شركتك علينا', 'Your company ghabga, set up by us', [
  (4, H, 'an office courtyard at night with a large white tent, dark inside', 'the tent lights switch on revealing a lantern-lit majlis inside', None, None),
  (5, S, 'Lama inside the Ramadan tent with majlis seating', 'Lama speaks to camera', 'خيمة رمضان داخل مقر شركتك', 'A Ramadan tent inside your headquarters'),
  (5, S, 'Lama beside lanterns, carpets and a hospitality table', 'Lama gestures and speaks', 'جلسات، فوانيس، سجاد، وضيافة', 'Seating, lanterns, carpets and hospitality'),
  (5, S, 'employees gathering in the tent, Lama in foreground', 'Lama speaks', 'للإفطار، السحور، أو الغبقة', 'For iftar, suhoor or ghabga'),
  (4, S, 'medium close shot of Lama in the tent', 'Lama smiles and speaks', 'جاهزة على يومك… من مصنعنا ومخزوننا', 'Ready on your day, from our factory and stock')]),
 ('sketch-to-3d', 'تصميم', 'من الرسمة… للواقع', 'From sketch to reality', [
  (4, H, 'a pencil sketch of an exhibition booth on paper on a desk', 'the sketch lifts off the paper and builds itself into a glowing 3D booth model', None, None),
  (5, S, 'Lama at a drafting table with sketches', 'Lama speaks to camera', 'كل مشروع يبدأ برسمة', 'Every project starts with a sketch'),
  (5, S, 'Lama at a large screen with a rotating 3D booth render', 'Lama speaks', 'نحولها تصميم ثلاثي الأبعاد تشوفه قبل التنفيذ', 'We turn it into 3D you see before we build'),
  (5, S, 'Lama inside the real finished booth matching the render', 'Lama spreads her arms and speaks', 'واللي تشوفه في التصميم… تلقاه في الواقع', 'What you see in the design is what you get'),
  (4, S, 'medium close shot of Lama in the booth', 'Lama smiles and speaks', 'صمّم معنا… ونصنّعه لك', 'Design it with us, we build it for you')]),
 ('najdi-majlis', 'يوم التأسيس', 'مجلس نجدي داخل مقرك', 'A Najdi majlis inside your headquarters', [
  (4, H, 'closed carved wooden double doors in a modern hall', 'the doors swing open revealing a Najdi majlis with sadu cushions, steam rising from a dallah', None, None),
  (5, S, 'Lama sitting in the Najdi majlis', 'Lama speaks to camera', 'مجلس نجدي كامل… داخل مقر شركتك', 'A full Najdi majlis inside your HQ'),
  (5, S, 'Lama holding a dallah beside finjan cups, sadu patterns around', 'Lama pours coffee and speaks', 'جلسات سدو، دلال، وإضاءة دافية', 'Sadu seating, dallahs and warm light'),
  (5, S, 'guests being welcomed into the majlis, Lama in foreground', 'Lama speaks', 'لاستقبال ضيوفك في يوم التأسيس', 'To welcome your guests on Founding Day'),
  (4, S, 'medium close shot of Lama in the majlis', 'Lama smiles and speaks', 'احجز باقتك قبل ٣١ يناير', 'Book your package before 31 January')]),
 ('ramadan-photo-spot', 'رمضان', 'ركن تصوير = إعلان مجاني', 'A photo spot is free advertising', [
  (4, H, 'a Ramadan photo spot with a lantern arch in a mall', 'phone camera flashes go off as visitors take selfies, soft shutter sounds', None, None),
  (5, S, 'Lama standing at the lantern-arch photo spot', 'Lama speaks to camera', 'كل صورة هنا… إعلان مجاني لمكانك', 'Every photo here is free advertising for you'),
  (5, S, 'Lama beside a crescent photo frame with visitors posing', 'Lama gestures and speaks', 'ركن تصوير رمضاني بهوية مكانك', 'A Ramadan photo spot in your own identity'),
  (5, S, 'Lama at a cafe entrance with a small lantern photo corner', 'Lama speaks', 'للمول، المطعم، أو المحل', 'For malls, restaurants or shops'),
  (4, S, 'medium close shot of Lama at the photo spot', 'Lama smiles and speaks', 'نصممه ونركّبه قبل رمضان', 'Designed and installed before Ramadan')]),
 ('foam-vs-fiberglass', 'مجسمات', 'فوم ولا فايبر؟', 'Foam or fiberglass?', [
  (4, H, 'two sculptures side by side in the factory, one white foam, one glossy fiberglass', 'a hand knocks on each: a soft dull tap, then a hard solid knock', None, None),
  (5, S, 'Lama holding a light white foam piece easily in one hand', 'Lama lifts it and speaks', 'الفوم خفيف وسريع… للداخل والفعاليات القصيرة', 'Foam is light and fast, for indoor and short events'),
  (5, S, 'Lama beside a glossy fiberglass sculpture outdoors in sunlight', 'Lama speaks', 'الفايبر أقوى… ويعيش برّا تحت الشمس', 'Fiberglass is stronger and lives outdoors in the sun'),
  (5, S, 'factory, Lama beside a sculpture with a foam core being coated', 'Lama speaks', 'وكثير نجمعهم: قلب فوم وطبقة فايبر', 'Often we combine them: foam core, fiberglass shell'),
  (4, S, 'medium close shot of Lama in the factory', 'Lama smiles and speaks', 'قول لنا وين ومتى… ونختار لك الأنسب', 'Tell us where and when, we pick the right one')]),
 ('install-night', 'معارض', 'ليلة التركيب', 'Install night', [
  (4, H, 'empty exhibition hall at night', 'time-lapse: crew and lifts build a booth overnight, lights coming on', None, None),
  (5, S, 'Lama in the hall at night with crew working behind', 'Lama speaks to camera', 'الليلة اللي قبل الافتتاح… هنا يبدأ شغلنا', 'The night before opening is when we get to work'),
  (5, S, 'Lama by a truck at a loading dock unloading booth parts', 'Lama speaks', 'القطع جاية جاهزة من المصنع', 'Every piece arrives ready from the factory'),
  (5, S, 'Lama in the booth as lighting turns on', 'Lama looks around and speaks', 'نركّب، نوصل الإضاءة، ونراجع كل تفصيلة', 'We install, wire the lights and check every detail'),
  (4, S, 'morning, the finished booth with first visitors, Lama in front', 'Lama smiles and speaks', 'والصبح… جناحك جاهز لزواره', 'By morning, your booth is ready for visitors')]),
 ('ramadan-deadline', 'رمضان', 'آخر موعد لحجز ديكور رمضان: ٢٠ يناير', 'Ramadan decor booking deadline: 20 January', [
  (4, H, 'factory at full production, lanterns and crescents lined up', 'fast camera push through the busy factory, sparks and gold dust', None, None),
  (5, S, 'Lama in the busy factory', 'Lama speaks to camera', 'جداول التصنيع لرمضان قاعدة تمتلي', 'Our Ramadan production schedule is filling up'),
  (5, S, 'Lama beside rows of finished lanterns', 'Lama speaks', 'آخر موعد للحجز: ٢٠ يناير', 'Booking deadline: 20 January'),
  (5, S, 'Lama next to a crescent, a tent and a facade arch', 'Lama gestures and speaks', 'فوانيس، أهلّة، خيام، وواجهات', 'Lanterns, crescents, tents and facades'),
  (4, S, 'medium close shot of Lama', 'Lama smiles and speaks', 'كلمنا اليوم على الواتساب', 'Message us on WhatsApp today')]),
 ('proda-architects', 'تشطيبات', 'من التمديدات… لآخر لمسة', 'From rough-in to the final touch', [
  (4, H, 'a bare concrete room with exposed pipes', 'the room transforms into a finished modern office interior, light sweep', None, None),
  (5, S, 'Lama in a raw site with electrical rough-in', 'Lama speaks to camera', 'من التمديدات… لآخر لمسة', 'From rough-in to the final touch'),
  (5, S, 'Lama in the carpentry section of the PRODA factory beside custom furniture', 'Lama speaks', 'تشطيبات، ديكور، وأثاث نصنعه بأنفسنا', 'Finishing, decor and furniture we make ourselves'),
  (5, S, 'Lama in a finished showroom interior', 'Lama gestures around and speaks', 'للمكاتب، المعارض الدائمة، والمحلات', 'For offices, showrooms and shops'),
  (4, S, 'medium close shot of Lama in the showroom', 'Lama smiles and speaks', 'برودا آركيتكتس… نفس الجودة', 'PRODA Architects, the same quality')]),
 ('gov-stage-founding', 'يوم التأسيس', 'منصة احتفال تليق بجهتك', 'A celebration stage worthy of your entity', [
  (4, H, 'a dark formal event hall with a stage', 'stage lights sweep on and an LED wall glows with an abstract heritage pattern, no text', None, None),
  (5, S, 'Lama on the formal stage', 'Lama speaks to camera', 'منصة احتفال تليق بجهتك', 'A celebration stage worthy of your entity'),
  (5, S, 'Lama beside a heritage backdrop with carved patterns', 'Lama gestures and speaks', 'خلفية تراثية، إضاءة، وصوت', 'Heritage backdrop, lighting and sound'),
  (5, S, 'Lama in the hall with guests seated', 'Lama speaks', 'بما يتوافق مع الهوية الرسمية ليوم التأسيس', 'In line with the official Founding Day identity'),
  (4, S, 'medium close shot of Lama by the stage', 'Lama smiles and speaks', 'تصميم وتنفيذ برودا', 'Designed and delivered by PRODA')]),
 ('opening-giant', 'مجسمات', 'افتتاحك يحتاج شي يوقف الناس', 'Your opening needs something that stops people', [
  (4, H, 'a shop front on opening day with a crowd', 'a giant sculpture drops from the sky in front of the shop with a dust burst, the crowd turns', None, None),
  (5, S, 'Lama in front of the shop on opening day', 'Lama speaks to camera', 'افتتاحك يحتاج شي يوقف الناس', 'Your opening needs something that stops people'),
  (5, S, 'factory, Lama beside a giant sculpture in brand colours', 'Lama speaks', 'مجسم عملاق بهوية محلك', 'A giant sculpture in your brand'),
  (5, S, 'Lama in a mall beside a very tall chair sculpture', 'Lama looks up and speaks', 'سوّينا كرسي بطول ٧ أمتار لافتتاح مول', 'We made a 7-meter chair for a mall opening'),
  (4, S, 'medium close shot of Lama with the crowd taking photos', 'Lama smiles and speaks', 'خلّ افتتاحك يتصور… ويتشارك', 'Make your opening the one everyone shares')]),
]

queue = []
for i, (slug, pillar, tar, ten, shots) in enumerate(IDEAS, 1):
    queue.append({'n': i, 'slug': slug, 'pillar': pillar, 'title_ar': tar, 'title_en': ten, 'status': 'todo',
                  'shots': [{'sec': s, 'mode': m, 'scene': sc, 'action': ac, 'line_ar': la, 'sub_en': le} for s, m, sc, ac, la, le in shots]})
json.dump({'version': 1, 'ideas': queue}, open('queue.json', 'w'), ensure_ascii=False, indent=1)

md = ['# أفكار وسيناريوهات فيديوهات لمى', '',
      'كل فيديو حوالي ٢٣ ثانية: لقطة افتتاحية قوية من غير كلام، بعدها ٤ لقطات للمى بتتكلم باللهجة السعودية، وفي الآخر كارت برودا.', '']
for q in queue:
    md += [f"## {q['n']}. {q['title_ar']}", f"*{q['title_en']}*  ·  {q['pillar']}", '']
    for j, s in enumerate(q['shots'], 1):
        if s['mode'] == 'sfx':
            md.append(f"{j}. افتتاحية ({s['sec']} ث، صوت فقط): {s['action']}")
        else:
            md.append(f"{j}. ({s['sec']} ث) لمى: «{s['line_ar']}»")
    md.append('')
open('IDEAS.md', 'w').write('\n'.join(md))
print(len(queue), 'ideas;', sum(sum(s['sec'] for s in q['shots']) for q in queue) / len(queue), 'avg sec')
