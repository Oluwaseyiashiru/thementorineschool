from build_course import *
COURSE = dict(folder='customersuccess', slug='customer-success-manager', name='Customer Success Manager', after='community-manager', weeks='6–8', a='a', role='customer success manager',
 tag='Help customers win, so they stay', project='the Success Plan',
 sub='Learn to look after customers once they have paid: get them started, notice when they go quiet, solve what is in their way, and show them what they gained. You take three made-up cafés from their first day to their renewal. Good with people? This is a good place to begin.',
 blurb='The first 30 days, goals, check-in calls, health scores, saving customers who go quiet, renewals and honest upgrades, and the numbers behind them — ending in The Success Plan, one customer from first day to renewal, with full training pages inside.',
 subtitle='The complete customer success training — onboarding, goals, check-ins, health scores, rescue, renewals and numbers. Recommended duration: 6–8 weeks.',
 desc='Start customers well, spot trouble early and earn the renewal. Free 12-part syllabus, 6–8 weeks, capstone and certificate. Start free for 7 days.',
 tools=['Google Sheets','Google Slides','Zoom or Google Meet','A CRM (free plan)','Loom or a screen recorder','Google Calendar','Any AI chat tool'])
PARTS = [
P('Start Here','START HERE','What customer success is, how it differs from support, and the three cafés you will look after.','Your book of three customers is open',[
 ('What the job really is',[
  p('Many companies sell by the month. If the customer gains nothing, they leave. A <strong>customer success manager</strong>, or CSM, makes sure that customers reach what they bought the product for.'),
  T(['Support','Success'],['Waits for a question','Notices before they ask'],['Solves today’s problem','Looks at the next three months'],['‘How do I reset it?’','‘Is it helping you yet?’'],['Counts answers','Counts customers who stay']),
  p('Similar titles: <em>onboarding specialist</em>, <em>account manager</em>, <em>client success associate</em>, <em>implementation specialist</em>.')]),
 ('One day at work',[
  R('Tap an hour of the day',['9:00','Who has gone quiet? One café has not logged in for nine days.'],['10:00','First call with a new customer. One goal, one date.'],['13:00','Tell the product team what three customers said this week, in their words.'],['15:00','Prepare a renewal: what did they gain, in numbers?'],['16:30','Every customer has a next step and a date. If not, fix it now.'])]),
 ('Meet Tidy Shift',[
  p('You work for <strong>Tidy Shift</strong>, a made-up app that plans staff hours for cafés. Your three customers:'),
  T(['Café','Situation'],['Copper Cup','New since Monday. Owner Helen still plans on paper'],['Two Spoons','Three months in. Only the manager uses it'],['Harbour Bakes','Renews in 60 days. Has not logged in for nine'])]),
 ('Three rules',[
  ul('<strong>Their goal, in their words.</strong> Without it you are only being friendly.','<strong>No surprises.</strong> Not at the renewal, not on the bill.','<strong>Honest with both sides.</strong> The customer trusts you, and the company pays you.'),
  Q('Helen asks whether the app can print tips for each waiter. It cannot. What do you say?',['‘Yes, soon!’','‘Not today. Here is how other cafés do it, and I will tell the team that you asked’','Change the subject'],1,'A promise that nobody made becomes your problem in three months. A workaround helps her this evening.')]),
 ('Set up',[
  ol('Make a sheet called <em>My Customers</em>: name, goal, last contact, next step, date, health.','Add the three cafés.','Prepare a one-page slide with your name, your face and what you do.','Practise saying it in 30 seconds.')]),
],'A sheet with three customers, each with a next step and a date.'),

P('Why Customers Stay or Go','WEEK 1','How money by the month works, what makes people leave, and the moment when it clicks.','A leave-and-stay map',[
 ('Paid by the month',[
  p('Winning a customer costs money. A café that pays $50 a month and leaves after two has paid $100, and perhaps cost $300 to win. If it stays two years, it has paid $1,200.'),
  T(['Word','Plain meaning'],['Onboarding','The first steps until they get something out of it'],['Adoption','They really use it'],['Churn','They leave'],['Renewal','They stay for another term'],['Expansion','They take more, because it helps'])]),
 ('Why they really leave',[
  R('Tap a goodbye',['‘It is too expensive’','Often: ‘I do not see what I get for it.’'],['‘We have no time for it’','The start was too hard, and nobody helped.'],['‘Our manager has left’','Only one person knew it. She took it with her.'],['‘We are closing’','A real reason. Wish them well.']),
  p('Most customers do not complain. They get quieter, and then they are gone.')]),
 ('The moment when it clicks',[
  p('For Tidy Shift it is the first week that is planned in the app and that all staff have seen on their phones. Before that moment it is work. After it, it is help. This is called the <strong>first value</strong>, and your job is to get there fast.'),
  Q('Helen has filled in her address, logo, colours and opening hours. Has she reached first value?',['Yes, everything is set up','No. Nobody has seen a plan yet','Almost'],1,'She has only worked for the app so far. The app has not worked for her. Skip the colours, and plan Saturday.')]),
 ('Do it: the map',[
  ol('Think of two apps you stopped using, and two that you kept.','Write for each: when did it click, or when did it stop?','Ask two friends the same.','Draw one line: buy, start, first value, habit, renew. Mark where people fall off.')]),
],'A line with five points and your own examples, and you can name the first value of any app you use.'),

P('The First 30 Days','WEEKS 1–2','A first call that ends with one goal, and a start so easy that people finish it.','A 30-day plan for Copper Cup',[
 ('The first call',[
  ol('Who is who, and how long do we have?','‘What made you look for something like this?’','One goal, with a number and a date.','Do one real thing together, now.','Next step, name, date.'),
  chat(['You','What made you look for an app?',True],['Helen','Sunday evenings. I do the plan on paper, and then my phone rings until ten.',False],['You','How long does it take you?',True],['Helen','Two hours. Three when someone is ill.',False],['You','What would a good Sunday look like?',True],['Helen','Half an hour. And dinner.',False])]),
 ('One goal',[
  X('GOAL    Sunday plan in 30 minutes, not two hours\nBY      Sunday 28 March\nWE KNOW BECAUSE   Helen times it\nWHO     Helen plans, Jack shows the staff\nRISK    Two waiters have old phones'),
  Q('Which goal is better?',['Use all features','Plan Sunday in 30 minutes by 28 March','Be more digital'],1,'Helen can feel it, count it and tell her sister about it. Nobody has ever been happy because they used all features.')]),
 ('Less homework',[
  T(['Day','What happens','Who'],['1','First call, Saturday planned together','You and Helen'],['3','Staff get the plan on their phones','Jack'],['7','15-minute call: what was annoying?','You'],['14','Helen plans alone, you watch','Helen'],['30','Sunday timed. Goal reached?','Both']),
  p('Remove each step that you could do for them, or that can wait.')]),
 ('Messages that move people',[
  R('Tap to watch it improve',['Before','Hi, just checking in to see how things are going! Let me know if you have any questions.'],['With a reason','Hi Helen, four of your seven staff have opened the plan.'],['With one step','Hi Helen, four of your seven staff have opened the plan. The other three have not got the link.\n\nCan you hold up this code at the bar tomorrow? They scan it, done. [picture]'])]),
 ('Do it: 30 days',[
  ol('Write the five questions of your first call.','Hold it with a friend who plays Helen.','Write the goal with its five lines.','Fill in the 30 days. Cross out two steps.')]),
],'A friend played Helen, and you left the call with one goal, one number and one thing already done.'),

P('Good Check-Ins','WEEK 3','Calls that people do not cancel, questions that find the truth, and notes that keep promises.','Three calls and three follow-ups',[
 ('Give before you ask',[
  p('‘Just checking in’ takes their time and gives nothing. Come with something: a number, an idea, a warning.'),
  T(['Bring','Example'],['A number','Your team swapped 14 shifts without calling you'],['An idea','Two cafés near you share one emergency waiter'],['A warning','Three staff have not opened next week’s plan'])]),
 ('Questions that find the truth',[
  R('Tap a question',['‘Is everything okay?’','‘Yes, fine.’ You have learned nothing.'],['‘What was annoying last week?’','‘Well, since you ask...’ People like being asked this.'],['‘If it were gone tomorrow, what would you miss?’','If they need a long time to think, the renewal is in danger.'],['‘Who else works with it?’','If the answer is ‘only me’, you depend on one person.'])]),
 ('Listen for the small word',[
  chat(['You','How was Sunday?',True],['Helen','Good. Mostly.',False],['You','Mostly?',True],['Helen','Jack still makes a paper copy. He says the screen is too small.',False]),
  p('One word opened it. Repeat it, and wait.')]),
 ('The note after the call',[
  X('Helen, thank you. Today:\n- Sunday took 50 minutes (goal: 30)\n- Jack prints it, the screen is too small\nI will send the large view for the tablet today.\nYou will hang the tablet beside the coffee machine by Friday.\nWe talk again on Tuesday, 14:00.'),
  Q('You promised the large view today. At 17:00 you see that it does not work on her tablet. What now?',['Say nothing until Tuesday','Write today: it does not work yet, what you are doing, and when she will hear from you','Send another feature'],1,'She will forgive a delay. She will not forgive having to ask you for something you promised.')]),
 ('Do it: three calls',[
  ol('Prepare one gift for each of the three cafés.','Hold three 15-minute calls with friends.','Ask ‘What was annoying?’ each time, and stay silent.','Send the note within an hour.')]),
],'Three notes, each with a promise from you, a promise from them, and a date.'),

P('Reading the Signs','WEEK 4','A simple health score that tells you whom to ring today.','A health sheet with three colours',[
 ('What shows that they are well?',[
  T(['Sign','Good','Worry'],['Use','Weekly plan made','Nothing for 7 days'],['People','Three or more','Only one'],['Goal','Reached or close','Nobody remembers it'],['Mood','Asks for more','Short answers'],['Bill','Paid','Twice late'])]),
 ('Points and colours',[
  p('Give 0, 1 or 2 points for each sign. Ten is the most.'),
  X('8 to 10   green    share an idea\n5 to 7    yellow   ring this week\n0 to 4    red      ring today'),
  R('Tap a café',['Copper Cup','Use 2, people 2, goal 1, mood 2, bill 2 = 9. Green.'],['Two Spoons','Use 2, people 0, goal 1, mood 1, bill 2 = 6. Yellow: one person holds everything.'],['Harbour Bakes','Use 0, people 1, goal 0, mood 1, bill 2 = 4. Red, and they renew in 60 days.'])]),
 ('A score is a question',[
  p('It does not know that the bakery is closed for holidays. It tells you where to look. Then you ring.'),
  Q('Two Spoons: the manager loves the app and logs in every day. Why is it yellow?',['The score is wrong','If she leaves, nobody else can use it','Because she logs in too often'],1,'Her love is real, and it is one person deep. Next step: get the assistant to plan one week.')]),
 ('Who gets your time?',[
  p('You may have 50 customers or 500. Green ones get a useful message to all. Yellow ones get a short personal video. Red ones get you, today.')]),
 ('Do it: the health sheet',[
  ol('Build the five signs with points and a sum.','Colour the cells by the total.','Add seven invented cafés.','It is Monday, 9:00. Whom do you ring, in which order, and with which first sentence?')]),
],'Ten customers in three colours, and a Monday list of three calls, each with a reason.'),

P('When It Goes Wrong','WEEK 5','Quiet customers, angry customers, and the ones who say they are leaving.','A rescue plan for Harbour Bakes',[
 ('Waking up a quiet customer',[
  R('Tap to watch it improve',['Before','Hi Peter, we noticed you have not been active. Is everything okay?'],['With care','Hi Peter, your bakery has not planned a week since 3 March. Did something get in the way, on our side or yours?'],['With a way back','Hi Peter, your bakery has not planned a week since 3 March. Did something get in the way, on our side or yours?\n\nI have put next week in for you as a draft, from your last plan. Have a look: [link]. If it is easier, I will ring for ten minutes tomorrow at 14:00, after the ovens.'])]),
 ('The angry call',[
  chat(['Peter','Your app deleted my Saturday! Nobody came to work!',False],['You','That is terrible, on a Saturday. I am sorry. Is somebody there now, or do we need to find someone first?',True],['Peter','My brother is here. But why did it happen?',False],['You','I do not know yet. I will look with our engineers and ring you by three, even if I have no answer.',True]),
  p('First the bakery, then the reason. And a time that you can keep.')]),
 ('Bring the bad news yourself',[
  p('What happened, whom it touched, what we did, what we will change. No ‘some users may have experienced’.'),
  Q('You find out that it was your company’s mistake. Your boss says: ‘Tell him it was his internet.’ What do you do?',['Say it was his internet','Say that you will not tell him something untrue, and suggest an honest sentence that you both can sign','Say nothing to Peter'],1,'Peter will ask the next engineer. A true sentence with a repair costs a bad hour. The lie costs the customer, and your name.')]),
 ('‘We want to cancel’',[
  ol('Thank them for telling you.','Ask what changed, and listen.','Is it something you can solve? Offer one thing, with a date.','If not, make leaving easy, and give them their data.','Write down the true reason.'),
  p('Hiding the exit makes enemies, and in some places it is against the law. People who left well come back and tell others.')]),
 ('Do it: the rescue plan',[
  X('WHAT HAPPENED\nWHAT PETER NEEDS NOW\nWHAT WE DO, WHO, BY WHEN\nHOW WE KNOW IT IS BETTER\nNEXT CALL'),
  p('Fill it in for Harbour Bakes. Then play the call with an angry friend.')]),
],'One page, and a friend who began angry and ended with ‘okay, ring me at three’.'),

P('Showing the Value','WEEKS 5–6','Turn use into results, and tell a customer their own story in five slides.','A review for Copper Cup',[
 ('Nobody cares about logins',[
  T(['We count','They care about'],['42 logins','Sunday evenings back'],['14 swaps','14 phone calls that did not happen'],['7 active users','Nobody forgot a shift'])]),
 ('Do the sum with them',[
  p('Helen’s plan took 2 hours and now takes 30 minutes. That is 1.5 hours a week.'),
  X('1.5 hours × 12 weeks = 18 hours\nHelen says her hour is worth $20\n18 × $20 = $360\nShe paid 3 × $50 = $150'),
  Q('May you write ‘You saved $360’?',['Yes','Yes, if her own numbers are shown beside it and you call it an estimate','No, never write numbers'],1,'She timed it and she named the price of her hour. It is her sum. Without that, it would be your advertising.')]),
 ('Five slides',[
  ol('What you wanted: Sunday in 30 minutes.','Where you are: 28 minutes.','What it gave you: 18 hours in 12 weeks.','What is still annoying: Jack’s paper.','What next: holidays in the plan, by June.'),
  p('Big companies call this a <strong>quarterly business review</strong>. For a café it is ten minutes and a coffee.')]),
 ('Carry their voice inside',[
  p('You hear what the product team never hears. Bring facts: who, how many, what it stops them from doing.'),
  R('Tap a message to the product team',['Weak','Customers want a better mobile view!!'],['Strong','4 of my 10 cafés print the plan, because the text is too small on a tablet.\nHelen: ‘Jack does not have his glasses in the kitchen.’\nWithout it, staff see old plans. A larger text size would be enough.'])]),
 ('Do it: the review',[
  ol('Make the five slides for Copper Cup.','Present them in five minutes to a friend.','Stop after slide 3 and ask: ‘Is that how you see it?’','Write one message to the product team.')]),
],'Five slides without the word ‘logins’, and Helen could present them to her sister herself.'),

P('Renewals and Growth','WEEKS 6–7','Begin early, talk about money calmly, and sell more only when it helps.','A renewal plan and a fair upgrade talk',[
 ('Start 90 days before',[
  T(['Days left','You do'],['90','Is the goal reached? Who decides?'],['60','The review with their numbers'],['30','The offer in writing, with no surprise'],['7','Everything signed, or an honest talk']),
  p('A renewal is not won in the last week. It is won in the first thirty days, and only signed in the last.')]),
 ('The price goes up',[
  chat(['You','Helen, from May the price is $55, five more than now. You will get this in writing today, and nothing changes until then.',True],['Helen','Hm. Why?',False],['You','We have added holidays and the tablet view, and our costs have gone up. With your 18 hours, does it still feel worth it?',True],['Helen','Yes. But tell me earlier next time.',False],['You','You are right. I will.',True]),
  p('Say it first, plainly, with the reason. Do not hide it in line 14 of an email.')]),
 ('More, only if it helps',[
  R('Tap a situation',['Helen opens a second café','Yes. Two cafés in one plan is what the bigger package is for.'],['Two Spoons has one user','No. First they must use what they have.'],['Harbour Bakes is angry','No! Not in this call, and not next week.'],['The customer pays for something unused','Tell them, and suggest the smaller package. They will remember it for years.']),
  Q('Your bonus needs one more upgrade this month. Helen would buy anything from you. What do you do?',['Sell her the big package','Offer it only if you can say which of her problems it solves','Ask her for a favour'],1,'She trusts you because you have never done that. In three months she would see an unused feature on her bill, with your name on it.')]),
 ('Ask for a friend',[
  p('The best moment is right after a win: ‘You had dinner on Sunday! Do you know another café owner who plans on paper?’ Ask once, easily, and accept a no.')]),
 ('Do it: plan and talk',[
  ol('Write the 90 days for Harbour Bakes.','Practise the price talk. Your friend says: ‘That is a lot.’','Write one upgrade that you would refuse to sell, and why.')]),
],'A 90-day plan, and a price talk in which you did not apologise and did not hide anything.'),

P('Numbers and Tools','WEEK 7','The three numbers every success team watches, a clean CRM, and AI in its place.','A one-page team report',[
 ('Who stayed?',[
  p('Practice numbers for one quarter:'),
  X('Customers at the start:  100\nLeft:                      6\nCustomer churn:   6 ÷ 100 = 6%')]),
 ('How much money stayed?',[
  X('Monthly income at the start   $50,000\nLost, customers who left      −$2,000\nSmaller packages                −$500\nBigger packages               +$3,500'),
  R('Tap a sum',['Gross retention','50,000 − 2,000 − 500 = 47,500\n47,500 ÷ 50,000 = 95%\nHow much stayed, without growth.'],['Net retention','47,500 + 3,500 = 51,000\n51,000 ÷ 50,000 = 102%\nThe same customers now pay a little more than before.']),
  Q('Net retention is 102%. Is everything fine?',['Yes, it is above 100','Look at the 6 who left too. Growth of a few can hide the goodbye of many','No, it must be 200%'],1,'Two big customers can cover six small ones. Next year the small ones would have been big.')]),
 ('Would you recommend us?',[
  p('Many companies ask: ‘From 0 to 10, how likely are you to recommend us?’ 9 and 10 are fans, 0 to 6 are critics. Fans in percent minus critics in percent is the <strong>NPS</strong>.'),
  p('50 answers: 25 fans, 15 in the middle, 10 critics. 50% − 20% = <strong>30</strong>. The number is for the slide. The ten critics are for your phone.')]),
 ('Tools and AI',[
  T(['Fine','Not fine'],['Sum up my own notes','Upload customer data to a tool that the company has not approved'],['Suggest three ways to say this','Send 200 ‘personal’ messages that nobody read'],['Find a pattern in reasons for leaving','Let it decide who gets help']),
  p('HubSpot, Gainsight, Intercom and others all want the same from you: last contact, next step, date, health.')]),
 ('Do it: the report',[
  ol('Put the sums into a sheet.','Add your three cafés: colour, next step, risk.','Write three sentences to your boss: what stayed, what left and why, what you need.')]),
],'A page with 6%, 95% and 102%, and one sentence that explains each to someone who hates percentages.'),

P('Capstone and Career','WEEKS 7–8','Take one customer from first day to renewal, and show employers how you think.','The Success Plan, in one link',[
 ('THE CAPSTONE: The Success Plan',[
  p('Choose another made-up customer of Tidy Shift, or a real app that you know well, with invented customers.'),
  T(['Piece','What it holds','From'],['Goal','Five lines','Part 2'],['30 days','A start without homework','Part 2'],['Check-ins','Three notes with promises','Part 3'],['Health sheet','Ten customers, three colours','Part 4'],['Rescue plan','One page','Part 5'],['Review','Five slides','Part 6'],['Renewal','90 days and a price talk','Part 7'],['Report','Three numbers, three sentences','Part 8'])]),
 ('You may have done this before',[
  p('Teachers, waiters, nurses, hotel staff and shop assistants keep people happy over a long time. Translate it: ‘30 families, 28 stayed the next year, because I rang when a child was missing twice.’'),
  Q('You have never worked in software. What do you write?',['Nothing about it','That you are new to software, and a true story of how you kept somebody','That you have 3 years of experience'],1,'They can teach you the software in two weeks. They cannot teach you to notice when somebody goes quiet.')]),
 ('Finding the work',[
  p('Search for: <em>customer success associate</em>, <em>onboarding specialist</em>, <em>client success</em>, <em>implementation specialist</em>, <em>junior account manager</em>. Ask how many customers one person has, whether you must also sell, and how the bonus is counted.')]),
 ('Your first message',[
  X('Hi Naomi,\nI started a free trial of your app last night. On step 4 I did not know what to do next, and nobody asked.\nI recorded two minutes that show where I stopped, and one idea: [link]\nThis is how I would look after a customer from first day to renewal: [link]\nYou are looking for an onboarding specialist. May I tell you more on Thursday?'),
  p('You behaved like a CSM before you had the job.')]),
],'The Success Plan opens from one link, the customers are invented, and five companies have received something useful from you.'),

P('Cheat Sheets','REFERENCE','Calls, health and money on three small pages.','Always open in a second tab',[
 ('Calls on one page',[
  ol('Bring a number, an idea or a warning.','What was annoying?','Repeat the small word, and wait.','My promise, your promise, a date.','Note within an hour.'),
  p('Never ‘just checking in’.')]),
 ('Health on one page',[
  T(['Sign','0','2'],['Use','Silent for a week','Every week'],['People','One','Three or more'],['Goal','Forgotten','Reached'],['Mood','Short','Asks for more'],['Bill','Late twice','Paid']),
  p('8 to 10 green, 5 to 7 yellow, 0 to 4 red: ring today.')]),
 ('Money on one page',[
  X('Churn           = left ÷ start\nGross retention = (start − lost − smaller) ÷ start\nNet retention   = (start − lost − smaller + bigger) ÷ start\nNPS             = % fans − % critics')]),
],None),

P('Study Plan','STUDY PLAN','A week-by-week plan at about one hour a day, with one rest day.','Your week-by-week schedule',[
 ('The plan',[
  T(['Week','Read','Make'],['1','Parts 0 and 1, begin 2','Three customers, the map'],['2','Finish Part 2','The goal and 30 days'],['3','Part 3','Three calls, three notes'],['4','Part 4','The health sheet'],['5','Part 5, begin 6','The rescue plan'],['6','Finish Part 6, begin 7','The review'],['7','Finish Part 7, then 8','Renewal, report'],['8','Part 9','The Success Plan, five messages'])]),
 ('If you fall behind',[
  ul('Keep Parts 2 and 5. The start and the rescue are what employers ask about.','Friends make good customers. Give them a role and one secret.','Practise on real life: notice who has gone quiet, and write to them.'),
  Q('Fifteen minutes today. What is the best use?',['Compare ten CRMs','Play one difficult call with a friend','Design your slides again'],1,'Calm is a habit. You get it from being shouted at by someone who loves you.')]),
],None),
]
