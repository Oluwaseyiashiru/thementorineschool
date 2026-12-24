from build_course import *
COURSE = dict(folder='salesdevelopment', slug='sales-development', name='Sales Development Rep (SDR)', short='Sales Development', after='business-analyst', weeks='5–8', a='a', role='sales development rep',
 tag='Start the conversations that become sales', project='the Meeting Machine',
 sub='Learn the job that remote companies hire beginners for: find the right people, write to them, call them, and book the meeting. Seven short skills, one finished project, and no selling tricks. No experience needed.',
 blurb='Find the right people, write messages that get answers, follow up without begging, call with confidence, handle ‘no’, book the meeting and keep a clean CRM — ending in The Meeting Machine, a full outreach campaign, with full training pages inside.',
 subtitle='The complete sales development training — finding the right people, cold email, follow-up, calls, objections, booking meetings and CRM. Recommended duration: 5–8 weeks.',
 desc='Find the right people, write to them, call them and book meetings. Free 12-part syllabus, 5–8 weeks, capstone and certificate. Start free for 7 days.',
 tools=['Google Sheets','Gmail','Google Calendar','LinkedIn','HubSpot CRM (free plan)','A phone or Zoom','A voice recorder','Any AI chat tool'])

PARTS = [
P('Start Here','START HERE','What an SDR does all day, what a good day looks like, and the free tools to set up now.','Your tools are ready and you have met Quiet Table',[
 ('What the job really is',[
  p('A company sells something useful. Most people who need it have never heard of it. A <strong>sales development rep</strong>, or SDR, starts the conversation. You find the right people, you contact them, and you book a meeting for a colleague who closes the sale.'),
  p('You will also see the job called <em>BDR</em>, <em>appointment setter</em> or <em>lead generation specialist</em>. The names change, and the work stays almost the same.'),
  T(['Your job','Not your job'],['Find people who may need it','Contact everyone on earth'],['Start an honest conversation','Push, beg or trick'],['Book a meeting that should happen','Close the sale yourself'])]),
 ('One day at work',[
  R('Tap an hour of the day',['9:00','Check replies first. A person who answered is worth more than fifty who did not.'],['10:00','Research 15 new people. One useful fact for each.'],['11:00','Send 15 first messages, and the follow-ups that are due today.'],['14:00','Call for one hour. New York is waking up.'],['16:00','Write every call in the CRM. Confirm tomorrow’s meetings.']),
  p('Notice how little of the day is talking. Good SDRs are organised first and charming second.')]),
 ('Three rules for this course',[
  ul('<strong>Tell the truth.</strong> Never invent a customer, a number or a friend in common.','<strong>Respect a no.</strong> When someone asks you to stop, you stop, and you write it down.','<strong>Practise out loud.</strong> You cannot learn calls by reading.'),
  Q('A manager says: ‘Write that we met at a conference. It gets more replies.’ You never met. What do you do?',['Write it, the manager decides','Offer a true opening line that you can test against it','Say nothing and skip the message'],1,'A lie gets a reply and loses the sale when they find out. A true reason to write works as well, and you can stand behind it on the call.')]),
 ('Set up your free tools',[
  ol('Make a Google account for this course, or use your own.','Open Google Sheets and name a new sheet <em>Meeting Machine</em>.','Create a free HubSpot CRM account. You will use it from Part 8.','Complete your LinkedIn profile: a clear photo, one line about what you do, and no spelling mistakes.','Find a quiet corner and record yourself for thirty seconds. Keep the recording. You will laugh at it in Week 5.')]),
 ('Meet Quiet Table',[
  p('In this course you will practise for <strong>Quiet Table</strong>, a made-up company. It sells simple booking software to small restaurants. Guests book online, and the restaurant sends them a reminder so that fewer tables stay empty. It costs $49 a month.'),
  p('You will write for Quiet Table first. In the capstone you choose your own company.')]),
],'Your sheet, CRM account and LinkedIn profile are ready. Tell a friend what an SDR does in two sentences. If they can repeat it, you understand it.'),

P('How Selling Works','WEEK 1','The path from stranger to customer, the words that every sales team uses, and where you stand in it.','A one-page map of how one company sells',[
 ('The path from stranger to customer',[
  T(['Step','The person thinks','Who works here'],['Stranger','I have never heard of you','You'],['Lead','I know you exist','You'],['Conversation','This may be about me','You'],['Meeting','Show me','You hand over here'],['Offer','Is it worth the money?','The closer'],['Customer','Was I right to trust you?','The support team']),
  p('The whole path is called the <strong>pipeline</strong>. When a company says ‘the pipeline is empty’, it means that nobody is starting new conversations. That is why they hire you.')]),
 ('Words you will hear on day one',[
  T(['Word','Plain meaning'],['Prospect','A person you would like to talk to'],['ICP','Ideal customer profile: who we want most'],['Outbound','We contact them first'],['Inbound','They contacted us first'],['AE','Account executive: the person who closes'],['Quota','The number you are expected to reach']),
  Q('Someone fills in the form on our website at 10:02. Is that inbound or outbound, and how fast do you answer?',['Outbound, tomorrow','Inbound, as soon as you can','Inbound, at the end of the week'],1,'They are thinking about it right now. By tomorrow they may be talking to somebody else.')]),
 ('Why people buy',[
  p('A restaurant owner does not want software. They want fewer empty tables on Friday. People buy to get <strong>out of a problem</strong> or <strong>closer to something they want</strong>. The product is only the road.'),
  R('Tap a feature to hear what the owner hears',['Online booking','‘My phone stops ringing while I cook.’'],['Reminder messages','‘Fewer tables that are booked and stay empty.’'],['Guest notes','‘My staff remember the birthday, even when I am away.’'],['Monthly report','‘Hmm. Maybe later.’']),
  W('The last one is not exciting, and that is useful to know. Lead with what they feel every week.')]),
 ('Do it: draw one company’s path',[
  ol('Choose a real company whose product you understand.','Write its customer in one line. Be narrow: ‘dentists with one clinic’ and not ‘businesses’.','Write the problem in the customer’s own words. Read reviews to find those words.','Draw the six steps. Under each one, write what the company does today.','Mark the step where you think they lose most people.')]),
],'Your one-page map shows who the customer is, what hurts, and the six steps. Explain it to a friend in one minute without the word ‘solution’.'),

P('Finding the Right People','WEEKS 1–2','A clear picture of the best customer, a clean list of real people, and the rules about using their details.','A list of 50 good prospects, with one true fact each',[
 ('A narrow door is better',[
  p('Beginners write to everyone and hear from nobody. Decide who fits <em>before</em> you search.'),
  T(['Question','Quiet Table’s answer'],['What kind of business?','Restaurants with table service'],['What size?','20 to 80 seats, one or two branches'],['Where?','Cities in the UK, Ireland and the US'],['What tells us they need it?','Booking by phone only, reviews that mention waiting'],['Who decides?','The owner or the general manager'],['Who do we leave alone?','Fast food, big chains, places with a booking system'])]),
 ('Fit or no fit?',[
  Q('A 45-seat Italian restaurant in Leeds. Website says ‘Call to book’. Two reviews say ‘nobody picks up’. Fit?',['Strong fit','Weak fit','No fit'],0,'Right size, right place, and their guests are describing the problem for you.'),
  Q('A burger chain with 300 branches. Fit?',['Strong fit, it is huge','No fit, leave it','Write to all 300'],1,'A chain decides slowly, in a head office, and it probably has a system already. Big is not the same as good.')]),
 ('Where to look',[
  T(['Place','What you find'],['Google Maps','Businesses by area, with reviews and phone numbers'],['Their website','The owner’s name, how they take bookings, the news'],['LinkedIn','Who does what, and who is new in the job'],['Local news and food blogs','Openings, prizes, second branches']),
  p('A new manager, a new branch or a new complaint is called a <strong>trigger</strong>. It is a true reason to write today.')]),
 ('The rules about people’s details',[
  ul('Use details that a business shares for business. Leave private numbers and home addresses alone.','Say who you are and how to stop your messages, every time.','Keep a <strong>do-not-contact list</strong> and check it before every send.','Rules differ by country. The US, the UK, the EU and Nigeria each have laws about email, calls and personal data. Ask the company you work for which rules it follows, and get the answer in writing.'),
  W('Someone who tells you to stop has done you a favour. You will never waste another minute on them, and they will remember that you listened.')]),
 ('Do it: build your list',[
  p('Make these columns in your sheet:'),
  X('Business | Person | Role | City | Seats | How they book | Trigger | Source link | Status'),
  ol('Find 50 restaurants that fit. Work in one city at a time.','Fill every column. If you cannot find a name, write ‘not found’. Never guess.','Paste the link where you found the trigger.','Delete the ten weakest. Now find ten better ones.')]),
],'50 rows, no guesses, and every trigger has a link. Pick any row and say in one sentence why this person, and why now.'),

P('The First Message','WEEKS 2–3','Short emails that sound like a person, start with them and ask for one small thing.','Ten first messages that you would answer yourself',[
 ('Four lines are enough',[
  T(['Line','Job','Example'],['1. Them','Show that you looked','Two of your reviews this month say nobody picked up the phone on a Friday.'],['2. Problem','Say what it may cost','Those guests often book somewhere else.'],['3. You','One line, no list','We help small restaurants take bookings while the kitchen is busy.'],['4. Ask','One small question','Is Friday booking a problem you are trying to fix?']),
  p('That is about fifty words. It fits on a phone without scrolling, and that is where it will be read.')]),
 ('Repair this email',[
  R('Tap to watch it improve',['The first try','Subject: Innovative Restaurant Solution!!!\n\nDear Sir/Ma,\nI hope this email finds you well. Quiet Table is a leading provider of cutting-edge booking solutions. We have many features including online booking, reminders, reports, guest notes and more. Kindly book a 45-minute demo at your earliest convenience.'],['Start with them','Subject: Friday calls at Luca’s\n\nHi Marco,\nTwo of your reviews this month say nobody picked up the phone on a Friday.\n\nQuiet Table is a leading provider of...'],['Cut the boasting','Hi Marco,\nTwo of your reviews this month say nobody picked up the phone on a Friday. Those guests often book somewhere else.\n\nWe help small restaurants take bookings while the kitchen is busy.\n\nKindly book a 45-minute demo.'],['Ask for less','Subject: Friday calls at Luca’s\n\nHi Marco,\nTwo of your reviews this month say nobody picked up the phone on a Friday. Those guests often book somewhere else.\n\nWe help small restaurants take bookings while the kitchen is busy.\n\nIs that a problem you are trying to fix?\n\nTemi, Quiet Table\n(Not for you? Tell me, and I will not write again.)'])]),
 ('Subject lines',[
  p('Two to five words that only this person could receive. If you could send it to a thousand people, it is too general.'),
  Q('Which subject line would Marco open?',['Boost your revenue today','Friday calls at Luca’s','Re: our conversation'],1,'It names his place and his problem. ‘Re: our conversation’ pretends that you have spoken before, and that is a lie on the first line.')]),
 ('Use AI without sounding like it',[
  p('AI is good at a first draft and at finding a shorter way to say something. It has not read Marco’s reviews, and it will happily invent one.'),
  X('Here are three true facts about a restaurant owner: [facts].\nWrite a first email in under 55 words.\nLine 1 is about them. Line 4 is one small question.\nPlain words. No praise. Do not add any fact that is not in my list.'),
  p('Check every fact, then read it aloud. If you would not say it to someone’s face, change it.')]),
 ('Do it: ten messages',[
  ol('Take the ten strongest rows from your list.','Write one message for each. Line 1 must be different every time.','Count the words. Cut any message over 60.','Send three to a friend, and ask: ‘Which one feels like it was written for one person?’')]),
],'Ten messages under 60 words, each with a true first line and one small question. Cover the name of the restaurant. Can a friend still guess which one it is for?'),

P('The Follow-Up','WEEK 3','A calm plan of messages over two weeks. Most people are busy, and few of them are angry.','A five-step sequence that adds something each time',[
 ('Silence is not a no',[
  p('Marco read your message with a pan in one hand. He meant to answer. A polite second message helps him. The seventh one with ‘just checking in’ does not.'),
  T(['Day','Where','What it adds'],['1','Email','The reason you wrote'],['3','Email','One useful idea they can use without you'],['6','Call','A voice'],['9','Email','A short story of a similar problem'],['14','Email','A polite goodbye']),
  p('A planned series like this is called a <strong>sequence</strong>.')]),
 ('Every message brings a gift',[
  R('Tap a day',['Day 3','Hi Marco, one idea that costs nothing: put ‘text us to book’ on your voicemail for Friday nights. Guests get an answer, and you get a list.'],['Day 9','Hi Marco, many small places tell us the same thing: the calls come at 7 PM, when nobody has a free hand. Is it like that at Luca’s?'],['Day 14','Hi Marco, I have not heard from you, so I will stop here. If Fridays become a problem, my number is below. I hope the new terrace is full.']),
  W('The day 14 message is often the one that gets an answer. It asks for nothing, and it makes clear that this is the last one.')]),
 ('What never to write',[
  T(['Do not write','Because'],['Just following up','It adds nothing'],['Did you see my last email?','It blames them'],['I will assume you hate money','It is rude, and it is not funny'],['Re: (when there was no reply)','It is a trick']),
  Q('Marco answers: ‘Not now, we are moving the kitchen until March.’ What do you do?',['Send the rest of the sequence','Thank him, stop, and set a reminder for the middle of March','Delete him'],1,'He gave you the best thing in sales: a real reason and a date. Write both down, and write back when you said you would.')]),
 ('Do it: your sequence',[
  ol('Write five steps for your best ten prospects. Use the table above.','For each step, finish the sentence: ‘After this message they have…’. If you cannot, rewrite it.','Add a column to your sheet: <em>Next step</em> and <em>Date</em>.','Write the rule at the top: a reply of any kind stops the sequence.')]),
],'Five steps, each one adding something, and a rule for when to stop. Send the goodbye message to a friend. Does it make them smile or feel guilty? Only one of those is right.'),

P('The Call','WEEKS 3–4','What to say in the first ten seconds, how to listen, and how to stop being afraid of the phone.','Ten practice calls, and three you are proud of',[
 ('The first ten seconds',[
  p('They did not expect you. Say who you are, admit that this is a cold call, and ask for a moment.'),
  chat(['You','Hi Marco, this is Temi from Quiet Table. You were not expecting my call. Can I have thirty seconds to say why I rang, and then you decide?',True],['Marco','Go on, quickly.',False],['You','Two of your reviews say nobody answered on a Friday. We help small restaurants with that. How do you handle Friday calls today?',True],['Marco','Badly! My wife answers when she can.',False]),
  p('Look at the last line. He is telling you the truth because you asked and then stopped talking.')]),
 ('Ask, then be quiet',[
  T(['Weak question','Better question'],['Do you want more customers?','What happens when the phone rings at 7 PM?'],['Are you happy with your system?','What do you do today when a table does not show up?'],['Would you like a demo?','If that stopped, what would change for you?']),
  p('Good questions begin with <em>what</em> or <em>how</em>. Count to three after they finish. The important part often comes in the second sentence.')]),
 ('Your voice',[
  ul('Stand up. It changes how you sound.','Slow down for your name and your company’s name.','You do not need an American or British accent. You need clear words and short sentences.','Smile when they pick up. People can hear it.'),
  Q('You speak, and the line is bad. They say ‘What? Who is this?’ What now?',['Repeat the same words, faster','Slow down: ‘Temi. From Quiet Table. Is the line better now?’','Hang up'],1,'Say less, and say it slowly. Asking about the line also gives them something easy to say yes to.')]),
 ('When nobody picks up',[
  p('Leave one short voicemail, and only one.'),
  X('Hi Marco, Temi from Quiet Table.\nI rang about the Friday phone calls in your reviews.\nI will send you a short email today with the subject ‘Friday calls’.\nNo need to ring back.'),
  p('Now your email is expected.')]),
 ('Do it: ten calls with a friend',[
  ol('Give a friend a role: busy owner, kind owner, angry owner.','Call them for real, on the phone, from another room.','Record it, with their permission.','Listen once and count: who spoke more?','Do it again. Ten calls take one evening.'),
  p('Before you record a real customer, ask the company for its rules. In some places everyone on the call must agree.')]),
],'Ten practice calls done, and three recordings where the other person speaks more than you. Play the first and the tenth, one after the other.'),

P('Questions and ‘No’','WEEKS 4–5','Find out in five questions whether a meeting makes sense, and answer objections without a fight.','An objection sheet in your own words',[
 ('Is this meeting worth having?',[
  p('Your colleague’s time is expensive, and so is Marco’s. Check four things, in normal conversation:'),
  T(['Check','Ask it like this'],['Need','What happens on a busy Friday?'],['Person','Who else would want to see this before you decide?'],['Time','Is this something for this month, or for later?'],['Money','Do you pay for anything like this today?']),
  p('You will meet this list under the name <strong>BANT</strong>: budget, authority, need, time. The name helps you remember. Never read it out like a form.')]),
 ('Listen, agree, ask',[
  p('An objection is seldom a wall. Often it is a question in a bad mood. Use three steps:'),
  ol('<strong>Listen</strong> to the end. Do not jump in.','<strong>Agree</strong> with the part that is true.','<strong>Ask</strong> one question that moves things forward.'),
  R('Tap an objection',['It is too expensive','‘$49 is money, I understand. How many empty tables does a Friday no-show cost you?’\n\nIf the answer is ‘none’, it really is too expensive for him.'],['Send me an email','‘I will. So that I send the right thing: is it the Friday calls or the no-shows that bother you more?’'],['We already have something','‘Good, then you know why it matters. What do you wish it did better?’'],['I am busy','‘Of course, it is lunch. Is 3 o’clock better, or tomorrow morning?’'],['Take me off your list','‘Done, and I am sorry for the trouble. Have a good service.’\n\nThen really do it. This one is not an objection.'])]),
 ('When the answer is really no',[
  Q('Marco says: ‘We are closing the restaurant in June.’ What do you do?',['Book the meeting anyway, it counts for your number','Wish him well, close the record and note why','Offer a discount'],1,'A meeting that should not happen wastes two people’s time, and your team will stop trusting your meetings. An honest ‘no’ is good work.'),
  W('SDRs hear ‘no’ many times a day. It is about the timing, the budget or the product. It is almost never about you.')]),
 ('Do it: your objection sheet',[
  ol('Write the five objections you fear most.','Write your answer to each in under 25 words, in words that you would really say.','Ask a friend to throw them at you in any order.','Change any answer that sounds like a robot.')]),
],'Five objections, five short answers, and one line that says when you stop. A friend throws three at you, and you stay calm.'),

P('Booking the Meeting','WEEK 5','Offer times that work in their country, send an invitation that explains itself, and hand over properly.','One perfect invitation and one handover note',[
 ('Offer two times',[
  p('‘When are you free?’ gives them homework. Offer two times and make it easy to say yes.'),
  chat(['You','It sounds as if Sam should show you how the reminders work. It takes twenty minutes. Tuesday at 3, or Wednesday at 10, your time?',True],['Marco','Wednesday. Ten.',False],['You','Wednesday the 13th at 10, UK time. What is the best email for the invitation?',True])]),
 ('The time zone trap',[
  T(['When it is 10:00 in','In winter, Lagos is','In summer, Lagos is'],['London','11:00','10:00'],['New York','16:00','15:00'],['Los Angeles','19:00','18:00']),
  Q('You agree on ‘10 AM’ with someone in New York, in January. You are in Lagos. When do you sit down?',['10 AM','4 PM','3 PM'],1,'New York is six hours behind Lagos in winter and five in summer. Always say whose time you mean, and let the calendar convert it.')]),
 ('An invitation that explains itself',[
  X('Title:  Quiet Table and Luca’s: Friday bookings (20 min)\n\nMarco, this is what we will cover:\n1. How Friday calls work for you today\n2. How the reminders would look for your guests\n3. Whether it makes sense. If not, we will say so.\n\nSam will lead. Join here: [link]\nNeed another time? Just reply.'),
  p('Send it while you are still on the phone, and ask if it has arrived. Remind them the day before, in one friendly line.')]),
 ('The handover note',[
  p('Marco should never have to tell his story twice.'),
  T(['Write','For Marco'],['Who','Marco Bianchi, owner, decides with his wife'],['Problem','Misses calls on Fridays, about two no-shows a week'],['His words','‘My wife answers when she can’'],['Today','Paper diary'],['Careful','He was burned by a system with a long contract']),
  W('Sam opens the call with ‘I hear your wife is the booking system’. Marco laughs. The sale begins there, and you made it possible.')]),
 ('Do it: book one',[
  ol('Run a practice call with a friend until they agree on a time.','Send a real calendar invitation with the text above, changed for your prospect.','Write the handover note in under 80 words.','Give it to another friend. Can they start the meeting without asking you anything?')]),
],'One invitation that a stranger understands, in the right time zone, and one handover note. Your friend can say who, what hurts, and what to be careful about.'),

P('CRM, Numbers and Tools','WEEKS 5–6','Keep every promise in one place, read your own numbers, and know what to change next.','A working CRM with 20 records and a weekly report',[
 ('If it is not in the CRM, it did not happen',[
  p('A <strong>CRM</strong> is the team’s memory. Each person has a record, and each record has a next step with a date. HubSpot, Salesforce and Pipedrive look different and work the same way.'),
  T(['Bad note','Good note'],['Called, he will think','Called 12 Jan. Likes reminders. Worried about long contracts. Call Tue 19 Jan at 15:00 UK after he asks his wife.'],['Interested!!','Two no-shows a week. Decides alone. Wants to see the guest’s message.']),
  p('Write the note within two minutes of the call. After ten calls, they all sound the same.')]),
 ('Read your own week',[
  p('These are practice numbers for one made-up week:'),
  T(['Step','Number','Out of the step before'],['People contacted','100',''],['Replied or picked up','18','18 of 100'],['Real conversation','9','9 of 18'],['Meeting booked','4','4 of 9'],['Meeting happened','2','2 of 4']),
  Q('Where would you look first?',['Contact 200 people','Why half of the booked meetings did not happen','Write a new subject line'],1,'Two people said yes and did not come. A reminder, a clearer invitation or a shorter wait could bring them back this week, without one new message.')]),
 ('Change one thing at a time',[
  p('If you change the subject, the first line and the day together, you will never know what helped. Change one, send to a fair number of people, and compare.'),
  Q('Subject A: 3 replies from 10. Subject B: 2 replies from 10. Is A better?',['Yes, clearly','It is too early to know','No, B is better'],1,'One person makes the whole difference here. Send more of both before you decide.')]),
 ('Tools you will meet',[
  T(['Kind of tool','What it does','Careful'],['CRM','Remembers people and next steps','Only as good as your notes'],['Sequence tool','Sends planned messages','Must stop when someone replies'],['Data tool','Finds business contacts','Check that it is correct and allowed'],['AI assistant','Drafts, sums up, practises calls with you','Invents facts. Do not paste private customer data']),
  p('Do not learn ten tools. Learn one CRM well, and say in interviews: ‘I can learn yours in a week.’')]),
 ('Do it: your first pipeline',[
  ol('Put 20 of your prospects into HubSpot.','Give each one a stage, a note and a next step with a date.','Write a weekly report in five lines: contacted, replied, talked, booked, happened.','Under it, write one sentence: ‘Next week I will change…, because…’.')]),
],'20 records, each with a next step and a date, and one report that ends in a decision. Nobody needs to ask you ‘what is happening with this one?’'),

P('Capstone and Career','WEEKS 6–8','Build the Meeting Machine for a company you choose, then use it to get hired.','The Meeting Machine, in one link',[
 ('THE CAPSTONE: The Meeting Machine',[
  p('Choose a real company and product that you can explain, or a small business that says yes. Build everything an SDR needs for one month.'),
  T(['Piece','What it holds','From'],['The customer page','Who fits, who does not, what hurts','Parts 1 and 2'],['The list','50 people, true facts, links','Part 2'],['The messages','10 first emails, one five-step sequence','Parts 3 and 4'],['The call','An opener, six questions, one recording with a friend','Part 5'],['The answers','Five objections','Part 6'],['The meeting','An invitation and a handover note','Part 7'],['The numbers','A CRM view, a weekly report, one decision','Part 8']),
  p('<strong>Send nothing for a real company without its permission.</strong> You can show all of this work with made-up names and a friend on the phone. Hide private details before you share it.')]),
 ('Put it in one link',[
  ol('Make one Google Doc. Start with three lines: the company, the customer, the problem.','Add the seven pieces, with the best first.','Add the recording. Many people will write that they are good on the phone. You will be the one they can hear.','Set it so that anyone with the link can read. Open it on a phone, signed out.')]),
 ('Finding the job',[
  p('Search for these titles: <em>SDR</em>, <em>BDR</em>, <em>appointment setter</em>, <em>lead generation specialist</em>, <em>outbound sales virtual assistant</em>. Read three things first:'),
  ul('<strong>Where</strong> they hire. ‘Remote’ may still mean one country.','<strong>How</strong> they pay. Ask for the fixed part and the commission in writing.','<strong>What</strong> they count. Meetings booked, or meetings that happened?'),
  Q('‘Commission only. Pay ₦20,000 for your training kit first.’ What is this?',['A good chance','A reason to walk away','Normal in sales'],1,'A real employer does not ask you to pay to start. Commission-only work exists, and it means that you carry all of the risk.')]),
 ('Use the job to get the job',[
  p('Your application is a first message. Four lines: them, their problem, you, one small ask.'),
  X('Hi Dana,\nYou are hiring your third SDR this year, so the first two must be busy.\nI built a full month of outreach for a product like yours: list, emails, calls and numbers. It is one link: [link]\nThe call recording is on page 4.\nWould ten minutes on Thursday help?'),
  p('In the interview they may ask you to sell them something, or to call them on the spot. You have done ten of those with a harder audience: your friends.')]),
],'The Meeting Machine opens from one link on any phone, and you have sent it with five applications that each start with a true first line.'),

P('Cheat Sheets','REFERENCE','The whole course on three small pages: messages, calls and numbers.','Always open in a second tab',[
 ('Messages on one page',[
  T(['Line','Job'],['1','Them: a true fact with a source'],['2','The problem it may cause'],['3','You, in one line'],['4','One small question']),
  ul('Under 60 words. Subject of two to five words.','Days 1, 3, 6, 9 and 14. Each one adds something.','Any reply stops the sequence. ‘Stop’ means never again.')]),
 ('Calls on one page',[
  ol('Name, company, ‘you were not expecting my call’.','The true reason, in one line.','A question that starts with what or how.','Be quiet. Count to three.','Need, person, time, money.','Two times to choose from, in their time zone.','Send the invitation before you hang up.'),
  T(['They say','You'],['Too expensive','Agree, then ask what the problem costs'],['Send an email','Yes, and ask what should be in it'],['We have something','Ask what they wish it did better'],['Take me off your list','Do it, thank them'])]),
 ('Numbers on one page',[
  X('contacted → replied → talked → booked → happened'),
  ul('Look for the step where most people fall out.','Change one thing at a time.','Small numbers lie. Wait for more.','Every record has a next step and a date.')]),
],None),

P('Study Plan','STUDY PLAN','A week-by-week plan at about one hour a day, with one rest day.','Your week-by-week schedule',[
 ('The plan',[
  p('One hour a day is enough. Practise aloud on the days marked with a phone.'),
  T(['Week','Read','Make'],['1','Parts 0 and 1, begin 2','Tools, the company map, the first 20 rows'],['2','Finish Part 2, begin 3','50 rows, the first five messages'],['3','Parts 3 and 4','Ten messages, the five-step sequence'],['4 📞','Part 5, begin 6','Ten practice calls'],['5 📞','Parts 6 and 7','Objection sheet, invitation, handover note'],['6','Part 8','CRM with 20 records, the weekly report'],['7','Part 9','The Meeting Machine'],['8','Part 9','Five applications, each with a true first line'])]),
 ('If you fall behind',[
  ul('Skip nothing in Part 5. The calls are what most people avoid, and what employers want to hear.','Half an hour is better than nothing.','Bad day? Do one call with a friend, and stop there.'),
  Q('You have only fifteen minutes today. What is the best use?',['Watch a video about sales','One practice call, out loud','Tidy the sheet'],1,'You improve at the thing that you practise. One real minute of speaking beats fifteen of watching.')]),
],None),
]
