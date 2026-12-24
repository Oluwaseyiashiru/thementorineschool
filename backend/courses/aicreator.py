from build_course import *
COURSE = dict(folder='aicreator', slug='ai-video-image-creator', name='AI Video & Image Creator', after='3d-artist', weeks='6–8', a='an', role='AI video & image creator',
 tag='Turn one idea into pictures that move', project='the Campaign Reel',
 sub='Learn to make pictures and short videos with AI that a real business can use: plan first, prompt clearly, keep one look, add voice and captions, and check every detail. You finish a full campaign for a small bakery. A phone or laptop is enough to begin.',
 blurb='Prompts that work, consistent characters and products, moving shots, voice, editing, captions, and the rules on faces, rights and honesty — ending in The Campaign Reel, a complete set of images and videos, with full training pages inside.',
 subtitle='The complete AI video & image training — planning, prompts, consistency, motion, sound, editing and responsible use. Recommended duration: 6–8 weeks.',
 desc='Make images and short videos with AI that brands can really use. Free 12-part syllabus, 6–8 weeks, capstone and certificate. Start free for 7 days.',
 tools=['An AI image tool','An AI video tool','CapCut or another editor','Canva','A voice recorder','Any AI chat tool','Google Drive'])
PARTS = [
P('Start Here','START HERE','What clients really pay for, how one job runs, and the free setup to begin today.','Your folder is ready and you have made your first picture',[
 ('What the job really is',[
  p('Anyone can type words and get a picture. A client pays for something else: <strong>the right picture, in their style, on time, that will not embarrass them</strong>. You plan, you choose, you repair, and you deliver.'),
  T(['A hobby','A job'],['One lucky picture','Ten that belong together'],['‘Look how cool’','‘This sells the cinnamon roll’'],['Six fingers? Funny','Six fingers? Not delivered']),
  p('Adverts may say <em>AI content creator</em>, <em>AI video editor</em>, <em>creative producer</em> or <em>generative AI artist</em>.')]),
 ('How one job runs',[
  R('Tap a day',['Monday','The client’s wish becomes a brief of ten lines.'],['Tuesday','Ideas and a storyboard with six boxes. The client says yes to this, before anything expensive.'],['Wednesday','Make pictures. Throw most of them away.'],['Thursday','Make them move. Add voice, music and captions.'],['Friday','Check, export in three sizes, deliver.'])]),
 ('Meet Sunny Crust',[
  p('You will create for <strong>Sunny Crust</strong>, a made-up neighbourhood bakery. Peter bakes, and Ella runs the shop. They want people to come on slow weekday mornings. Their star is a cinnamon roll.')]),
 ('Set up without paying',[
  ol('Choose one image tool and one video tool that offer some free use. They change often, so read today’s limits.','Read two lines in their terms: may you use the results for business, and are they public?','Install an editor on your phone or laptop.','Make a folder: 1 Brief, 2 Pictures, 3 Clips, 4 Sound, 5 Finished.'),
  W('This course names few tools on purpose. Buttons move every month. Light, story and judgement do not.')]),
 ('Your first picture',[
  X('A warm cinnamon roll on a white plate, on a wooden table by a window. Soft morning light from the left. Close view. No text.'),
  p('Make four versions. Choose one, and write down why. That sentence is the start of your eye.'),
  Q('Four pictures. Which do you keep?',['The most spectacular','The one that makes you want breakfast and has no mistakes','The first'],1,'The picture has a job: to bring someone into the bakery. Spectacular and hungry are not always the same thing.')]),
],'Five folders, one picture you chose on purpose, and one sentence that says why.'),

P('Seeing Like a Creator','WEEK 1','Light, framing and colour, so that you can ask for what you want.','A board of 20 pictures you can explain',[
 ('Six things in every picture',[
  T(['Look at','Ask'],['Subject','What is it about? One thing'],['Framing','Close, middle or far?'],['Angle','From above, eye level, below?'],['Light','From where? Hard or soft?'],['Colour','Two or three main colours?'],['Space','Where could words go?'])]),
 ('Light changes the feeling',[
  R('Tap a light',['Soft window light','Calm, honest, fresh. Good for food.'],['Low evening sun','Warm, long shadows, a little nostalgic.'],['Hard midday sun','Energy, strong shadows, summer.'],['One lamp in the dark','Drama, a secret, late night.']),
  Q('Sunny Crust wants slow mornings to feel inviting. Which light?',['One lamp in the dark','Soft window light','Neon'],1,'The light should tell the same story as the words. Morning, calm, come in.')]),
 ('Framing for a phone',[
  p('Most people will see your work on a phone, held upright, with a thumb ready to leave.'),
  T(['Shape','Where'],['9:16, tall','Reels, Shorts, TikTok, stories'],['4:5','Posts in a feed'],['1:1, square','Shops and many adverts'],['16:9, wide','YouTube, websites']),
  p('Keep faces and words away from the top and the bottom. Buttons cover them there.')]),
 ('Do it: the board',[
  ol('Collect 20 pictures that you like: food, streets, faces, adverts.','For each, write the six things in ten words.','Take one of them, and try to describe it so well that a friend could draw it.','Use the board to learn. Do not copy one artist’s work or name.')]),
],'20 pictures, and for any of them you can say where the light comes from.'),

P('Prompts That Work','WEEKS 1–2','A simple order for your words, one change at a time, and a book of prompts you can trust.','Your prompt book with 15 tested recipes',[
 ('An order for your words',[
  p('Say it as you would to a photographer:'),
  X('[Subject]   a cinnamon roll with melting icing\n[Action]    a hand pulls a piece away\n[Place]     on a wooden table in a small bakery\n[Light]     soft window light from the left\n[Camera]    close view, blurred background\n[Style]     natural food photo, warm colours\n[Space]     empty space at the top for words')]),
 ('Watch a prompt grow',[
  R('Tap to add one thing',['Subject only','a cinnamon roll\n\n→ You get any roll, anywhere.'],['+ place and light','a cinnamon roll on a wooden table, soft window light from the left\n\n→ Now it is morning.'],['+ camera','a cinnamon roll on a wooden table, soft window light from the left, very close, blurred background\n\n→ Now you can almost smell it.'],['+ what it is for','a cinnamon roll on a wooden table, soft window light from the left, very close, blurred background, empty space at the top for a headline\n\n→ Now it is an advert.'])]),
 ('Change one thing at a time',[
  p('If you change five words, you will not know which one helped. Keep the good version, change one part, and compare.'),
  Q('The roll is perfect, but the table is too dark. What do you do?',['Write a completely new prompt','Keep everything, and change only the table and the light','Accept it'],1,'You protect what works. Many tools can also repair just one area: look for ‘edit’ or ‘inpaint’.')]),
 ('Things that often go wrong',[
  T(['Problem','Try'],['Strange hands','Hide them, crop, or repair only the hand'],['Broken letters','Ask for no text. Add the words in Canva'],['Too perfect, like plastic','Ask for crumbs, a used table, natural skin'],['Everything looks the same','Change the angle and the time of day'])]),
 ('Do it: your prompt book',[
  ol('Make a sheet: prompt, picture, tool, what worked, what did not.','Write 15 recipes: 5 food, 5 places, 5 people from behind or far away.','Test each one twice. Is it good both times?','Mark the five that you would use for a client.')]),
],'15 recipes, five that work twice, and no picture with letters that nobody can read.'),

P('One Look, Many Pictures','WEEKS 2–3','Keep a product, a person and a style the same from picture to picture.','A set of nine pictures that belong together',[
 ('Write a look sheet',[
  X('Sunny Crust look\nLight:    morning, soft, from the left\nColours:  butter yellow, warm white, brown\nPlace:    small bakery, wood, white tiles\nCamera:   close, natural, never from below\nNever:    neon, rain, plastic shine, text in the picture'),
  p('Put these lines into every prompt. The client can approve one page instead of a hundred pictures.')]),
 ('Keep the product honest',[
  p('Start from a real photo of the real product whenever you can, and change what is around it. Most tools accept a <strong>reference picture</strong>.'),
  Q('The AI made the roll twice as big, with more icing than Peter’s. Ella loves it. What do you say?',['Great, let us use it','‘It is beautiful, and it is not your roll. People will be disappointed at the counter. Let me match the real one.’','Nothing'],1,'A picture of a product is a promise. In many countries a misleading one is also against advertising rules.')]),
 ('Keep a person the same',[
  p('Create one invented person, then use that picture as the reference each time. Describe the same three things in every prompt: hair, clothes, one detail.'),
  R('Tap a change',['Same face, new place','Keep the reference and the three details. Change only the place.'],['The face drifts','Go back to the first picture. Do not build on a copy of a copy.'],['Side view','Make a small sheet first: front, side, back.'])]),
 ('Choose like an editor',[
  ol('Make many, and look at them small, as on a phone.','Throw out every one with a mistake.','Lay the rest side by side. Which one does not belong?','Keep nine.')]),
 ('Do it: the nine',[
  ol('Write the look sheet.','Make three pictures of the product, three of the place and three of people.','Put them in a 3 × 3 grid.','Ask someone: ‘Are these from one company?’')]),
],'Nine pictures in a grid. A stranger says ‘one company’ and can describe it in three words.'),

P('Story Before Motion','WEEK 3','Turn a wish into a brief, a hook and six drawn boxes, before you use a single credit.','An approved storyboard',[
 ('Ten lines of brief',[
  X('Who is it for?        Office workers near the shop\nWhat do they feel?    Tired, always in a hurry\nWhat should they do?  Come before 10 on a weekday\nWhat do we show?      The roll, the smell, a quiet table\nOne sentence          ‘Ten minutes that belong to you’\nWhere, how long?      Reel, 20 seconds, tall\nMust be in it         Address, logo\nMust not be in it     Prices\nWhen?                 Friday\nWho says yes?         Ella')]),
 ('The first two seconds',[
  p('Begin in the middle of something. No logo, no ‘hello everybody’.'),
  R('Tap an opening',['Weak','The logo turns slowly. Music.'],['Better','A roll on a plate.'],['Strong','A hand pulls the roll apart. Steam. The words: ‘It is 8:40. You have ten minutes.’'])]),
 ('Six boxes',[
  T(['Seconds','We see','We hear or read'],['0–2','Hands pull the roll apart','‘You have ten minutes’'],['2–6','Rain on the street, people rushing','City noise'],['6–10','The bakery door, warm light','The bell. Silence'],['10–14','A quiet table, a cup, the roll','‘They belong to you’'],['14–17','A smile, seen from the side','Soft music'],['17–20','Shop front, address','‘Before ten. Sunny Crust.’'])]),
 ('Why the client must say yes now',[
  Q('Ella says: ‘Just make it, I trust you.’ What do you do?',['Start the video','Send the six boxes: ‘Two minutes, please. Changes are easy today, and slow on Thursday’','Wait for her to change her mind'],1,'Drawing a box again takes a minute. Making the clip, the voice and the edit again takes a day.')]),
 ('Do it: your storyboard',[
  ol('Write the ten lines.','Write five openings, and choose one.','Draw six boxes. Stick figures are fine.','Read the words aloud with a timer.')]),
],'Six boxes and ten lines, approved by someone who plays Ella, and it fits into 20 seconds.'),

P('Making It Move','WEEKS 4–5','Turn pictures into short clips, ask for small movements, and hide the weak moments.','Six clips that cut together',[
 ('Start from a picture',[
  p('First make a good still picture. Then ask the video tool to move it. This is called <strong>image to video</strong>, and it gives you far more control than words alone.')]),
 ('Ask for one small movement',[
  T(['Ask for','Not'],['Steam rises slowly','Everything moves'],['The camera moves in slowly','The camera flies around the shop and out of the window'],['She turns her head to the window','She dances, sits, eats and laughs']),
  X('Steam rises from the roll. The camera moves in very slowly. Nothing else moves.'),
  Q('Your clip is 5 seconds. A hand looks wrong in the last second. What now?',['Throw it away','Use the first 3 seconds','Hope that nobody sees it'],1,'You need only two or three seconds per shot. Good creators cut before it goes wrong.')]),
 ('Look for these mistakes',[
  R('Tap where to look',['Hands','Count the fingers. Watch them when they touch something.'],['Background','People who melt together. Doors that move.'],['Objects','Does the cup keep its shape? Does the roll grow back?'],['Eyes and mouth','Play it slowly. If you feel uneasy, others will as well.'])]),
 ('Save your credits',[
  ol('Test in low quality or short length.','Write down each prompt and what it cost.','Repeat only the shot that failed.','Pay for full quality at the end, for the chosen ones.')]),
 ('Do it: six clips',[
  ol('Make one still for each storyboard box.','Move each with one sentence.','Make two versions of each, and choose one.','Put them in order without sound. Can a friend tell the story?')]),
],'Six clips in order. A friend tells you the story with the sound off.'),

P('Sound, Voice and Editing','WEEKS 5–6','A clear voice, music you may use, captions people can read, and cuts that feel right.','A finished 20-second reel',[
 ('Voice',[
  p('Use your own voice, a voice from a tool that allows business use, or a person who agreed in writing. <strong>Never copy somebody’s voice without permission</strong>, famous or not.'),
  ul('Write for the ear: short, one idea.','Read it aloud. Where you run out of air, make a full stop.','Leave a little space before the last line, and never cut its last word.')]),
 ('Music and noise',[
  p('Small sounds make AI pictures feel real: a bell, a cup, rain. Add them before the music.'),
  Q('A song is everywhere this week. May Sunny Crust use it?',['Yes, everybody does','Only if a business licence covers it. Otherwise take music that is licensed for business','Yes, if it is under 10 seconds'],1,'Songs offered for personal accounts are often not cleared for companies. ‘Under ten seconds is free’ is a myth.')]),
 ('Captions',[
  T(['Do','Do not'],['Two short lines at most','A wall of words'],['Big, with a strong contrast','Yellow on white'],['In the middle third','Under the app’s buttons'],['Exactly what is said','Automatic captions that nobody has read'])]),
 ('Cut on purpose',[
  R('Tap an edit',['Cut on movement','She reaches for the cup, cut, the cup is in her hand. Nobody sees the cut.'],['Cut to the sound','The bell rings, and we are inside.'],['Hold','Leave the quiet table for three full seconds. After the rush, that is the point.'])]),
 ('Do it: the edit',[
  ol('Voice first, then clips to fit it, then noise, then music, then captions.','Watch it without sound, and then listen without watching.','Watch it on a phone, outside, in the light.','Cut one second. It is nearly always better.')]),
],'A 20-second reel that works without sound and works without pictures.'),

P('Rights, Faces and Honesty','WEEK 6','What you may make, what you must not, and how to tell people that it is AI.','A one-page promise to your clients',[
 ('Faces need a yes',[
  p('Do not put a real person into a place, a sentence or an act that did not happen, without clear permission. That includes stars, politicians, your friends and the client’s competitor.'),
  Q('A client wants ‘a famous footballer eating our roll’. What do you say?',['Make it, it is only a joke','‘Not without his agreement. I can create an invented player in our own colours’','Make it and add a small star'],1,'You say no to the risk and yes to the idea. The invented player can stay with the bakery for years.')]),
 ('No false proof',[
  R('Tap a request',['‘Make five happy customers who say nice things’','No. Invented people must not give reviews. Ask real customers for one sentence.'],['‘Show the shop fuller than it is’','No crowd that was never there. Show one good table, honestly.'],['‘Before and after, for a skin cream’','Not with AI. The result would be invented.'],['‘A dragon made of bread’','Yes! Everybody can see that it is a story.'])]),
 ('Say that it is AI',[
  p('Platforms ask creators to label realistic AI content, and some countries require it. Use the label. Tell your client in writing what was made with AI.')]),
 ('Who owns it?',[
  ul('Read the tool’s terms: business use, public or private, free or paid plan.','Rules on copyright for AI work differ by country and are still changing. Do not promise a client that they own it like a photo.','Do not ask for a living artist’s style by name, a film character or a brand’s logo.','Never upload a client’s secret product to a tool that may show it to others.'),
  W('This is good practice, not legal advice. For a big campaign, the client should ask a lawyer.')]),
 ('Do it: your promise',[
  X('What I promise\n1. No real faces or voices without written permission.\n2. No invented customers, reviews or results.\n3. AI content is labelled where it should be.\n4. Your files stay private.\n5. You see the plan before I make it.'),
  p('Change it until it sounds like you. Put it at the end of every offer.')]),
],'One page with five promises, and you can say no to the footballer in one friendly sentence.'),

P('Working With Clients','WEEKS 6–7','Prices, corrections, file names and a delivery that needs no explanation.','An offer, a feedback form and a delivery folder',[
 ('An offer in one page',[
  X('Sunny Crust, morning campaign\nYou receive:  9 pictures, 1 reel of 20 sec, 3 story versions\nSizes:        9:16, 4:5, 1:1\nIncluded:     storyboard, 2 rounds of changes\nNot included: advertising costs, printing\nDays:         5 working days after your yes\nPrice:        ______, half at the start')]),
 ('What is a fair price?',[
  p('Do not count only the minutes in the tool. Count thinking, failed attempts, changes, tools and tax.'),
  Q('It took you two hours. Is it a two-hour price?',['Yes','No. The client buys a finished campaign, your eye and the tests you did before','Only if they ask'],1,'Work out your real hours and costs first, so that you never lose money. Then set a price for the whole result.')]),
 ('Feedback that helps',[
  R('Tap what the client says',['‘Make it pop’','‘Shall I make the roll bigger, or the colours stronger?’'],['‘I do not like it’','‘Is it the story, the look or the speed?’'],['‘My cousin says it needs a dog’','‘Would a dog bring more people before ten? If yes, I will show you one box with it.’'],['The third round','‘Gladly. That is outside the two rounds. It would cost … Shall I?’'])]),
 ('Deliver like a professional',[
  X('SunnyCrust_Reel_9x16_v3_FINAL.mp4\nSunnyCrust_Post_4x5_v3.jpg\nREADME: where each file goes, caption text, AI label, music licence'),
  p('Open every file on a phone before you send the link.')]),
 ('Do it: the package',[
  ol('Write the offer.','Make a feedback form with three questions: story, look, speed.','Export your reel in three sizes. Check that nothing important is cut off.','Send the folder to a friend. Do they understand it without you?')]),
],'Someone opened your folder and posted the right file in the right place without asking you anything.'),

P('Capstone and Career','WEEKS 7–8','Build the Campaign Reel, show your thinking, and find people who need it.','The Campaign Reel, in one link',[
 ('THE CAPSTONE: The Campaign Reel',[
  p('Choose a small business that says yes, or invent one.'),
  T(['Piece','What it holds','From'],['Brief and look sheet','Two pages','Parts 3 and 4'],['Nine pictures','One family','Part 3'],['Storyboard','Six boxes, approved','Part 4'],['The reel','20 seconds, three sizes','Parts 5 and 6'],['Promise','Rights and honesty','Part 7'],['Package','Offer, folder, README','Part 8'])]),
 ('Show the road, not only the result',[
  p('Many people have pretty AI pictures. Few can show how they decided. For each piece, show the first bad version, what you changed, and the final one.'),
  Q('How many works belong in your first portfolio?',['Everything you ever made','Three to five that you can explain','One'],1,'People remember your weakest picture. Leave it out.')]),
 ('Finding the work',[
  p('Search for: <em>AI video creator</em>, <em>short-form video editor</em>, <em>AI content creator</em>, <em>social media designer</em>, <em>creative strategist</em>. Also look at local shops with good products and dark photos.'),
  p('Watch out for jobs that want fake celebrities, fake reviews or copied voices. The money is quick, and your name stays on it.')]),
 ('Your first message',[
  X('Hi Ella,\nYour cinnamon rolls look much better in the window than on your page.\nI made three pictures from your own photo to show what I mean: [link]\nThey are made with AI, and the roll is still yours.\nI could do a full morning campaign in five days.\nDo you have ten minutes on Tuesday?'),
  p('Use only photos that you may use, and do not publish the result without a yes.')]),
],'The Campaign Reel opens from one link, shows how you think, and has reached five businesses you would be proud to work for.'),

P('Cheat Sheets','REFERENCE','Prompts, video and checks on three small pages.','Always open in a second tab',[
 ('Prompts on one page',[
  X('Subject · action · place · light · camera · style · space'),
  ul('One change at a time.','No letters in the picture.','The look sheet goes into every prompt.','Always go back to the first reference.')]),
 ('Video on one page',[
  ol('Brief, hook, six boxes, yes.','Still picture first.','One small movement.','Use the best two or three seconds.','Voice, clips, noise, music, captions.','Watch it without sound.')]),
 ('Before you send it',[
  T(['Check','Question'],['Hands, eyes, letters','Is anything strange?'],['Product','Is it the real one?'],['People','Did every real person say yes?'],['Sound','May a business use it?'],['Label','Do we say that it is AI?'],['Sizes','Is anything under the buttons?'])]),
],None),

P('Study Plan','STUDY PLAN','A week-by-week plan at about one hour a day, with one rest day.','Your week-by-week schedule',[
 ('The plan',[
  T(['Week','Read','Make'],['1','Parts 0 and 1, begin 2','The picture board, five recipes'],['2','Finish Part 2, begin 3','15 recipes, the look sheet'],['3','Finish Part 3, then 4','Nine pictures, the storyboard'],['4','Part 5','The first three clips'],['5','Finish Part 5, begin 6','Six clips, the voice'],['6','Finish Part 6, then 7','The reel, your promise'],['7','Part 8, begin 9','Offer and delivery folder'],['8','Part 9','The Campaign Reel, five messages'])]),
 ('If you fall behind',[
  ul('Free credits used up? Do Parts 4, 7 and 8. They need none.','Never skip the storyboard. It saves the most time.','Practise your eye on the bus: where does the light come from?'),
  Q('Fifteen minutes today. What is the best use?',['Try three new tools','Improve one prompt, one change at a time','Watch what others make'],1,'New tools feel like progress. One recipe that works twice is progress.')]),
],None),
]
