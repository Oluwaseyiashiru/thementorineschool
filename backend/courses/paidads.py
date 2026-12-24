from build_course import *
COURSE = dict(folder='paidads', slug='paid-ads-specialist', name='Paid Ads Specialist', after='seo-specialist', weeks='7–9', a='a', role='paid ads specialist',
 tag='Turn a small budget into real buyers', project='the Ad Lab',
 sub='Learn to run adverts on Google, Facebook, Instagram and TikTok without burning money: do the sums first, choose the right people, write ads that earn a tap, test one thing at a time and explain the result honestly. You can practise nearly all of it without spending anything.',
 blurb='The sums before the spend, audiences, offers, ad writing, Meta and Google campaigns, landing pages, tracking, testing and client reports — ending in The Ad Lab, a complete campaign plan with a tested decision, with full training pages inside.',
 subtitle='The complete paid advertising training — budgets, audiences, ad writing, Meta and Google campaigns, tracking, testing and reports. Recommended duration: 7–9 weeks.',
 desc='Plan, write, launch and improve ads on Google, Meta and TikTok. Free 12-part syllabus, 7–9 weeks, capstone and certificate. Start free for 7 days.',
 tools=['Google Sheets','Meta Ads Manager','Google Ads and its Keyword Planner','Meta Ad Library (free)','Google Analytics','Canva or CapCut','Any AI chat tool'])
PARTS = [
P('Start Here','START HERE','What an ads specialist is trusted with, how to practise without spending, and the shop you will work for.','Your sheet is ready and you have met Little Fern',[
 ('What the job really is',[
  p('Somebody gives you their money and says: ‘Bring me customers.’ A <strong>paid ads specialist</strong> decides who sees an advert, what it says, what it may cost, and when to stop.'),
  T(['You promise','You never promise'],['A clear plan','‘Ten times your money’'],['Honest numbers each week','A number of sales'],['To stop what loses money','That the first ad will work']),
  p('Adverts for this job say <em>media buyer</em>, <em>PPC specialist</em>, <em>Meta ads manager</em>, <em>Google ads specialist</em> or <em>performance marketer</em>.')]),
 ('One week at work',[
  R('Tap a day',['Monday','Read last week. What did one sale cost?'],['Tuesday','Write three new ads against the weakest one.'],['Wednesday','Launch the test. Change nothing else.'],['Thursday','Check that every link works and the budget is right. Then hands off.'],['Friday','Five lines to the client: spent, earned, learned, next, what I need.'])]),
 ('Meet Little Fern',[
  p('You will work for <strong>Little Fern</strong>, a made-up shop that delivers easy house plants. Oliver runs it from a greenhouse. He once pressed ‘Boost post’, spent $200, got 900 likes and sold nothing.'),
  p('Your job is to make sure that never happens again.')]),
 ('Practise without spending',[
  ol('Open the <strong>Meta Ad Library</strong> and search for a brand. You can see ads that are running now, free.','Make a sheet called <em>Ad Lab</em> with tabs: Sums, People, Ads, Tests, Report.','Look at Ads Manager and Google Ads when you reach those parts. Build a campaign as a draft, and do not publish it.','Never add a card to an account until you have set a spending limit and understand it.'),
  W('A small real test teaches you a lot. It is not needed for this course. If you do one, use money that you can lose completely.')]),
 ('Three rules',[
  ul('<strong>The account belongs to the client.</strong> They own it, and you get access.','<strong>Sums before spend.</strong> If you do not know what a sale may cost, you are not ready.','<strong>Say it when it fails.</strong> On the same day, with the number.'),
  Q('Oliver wants to give you his Facebook password so that you can start. What do you do?',['Take it, it is quicker','Ask him to give your own account access through the business settings','Make a new account in your name'],1,'With your own access he can see what you do and remove you at any time. If the account were in your name, he would lose his history on the day you leave.')]),
],'An Ad Lab sheet with five tabs, five saved ads from the library, and a sentence about what you never promise.'),

P('The Sums Before the Spend','WEEK 1','Six small calculations that decide whether an advert can work at all.','A sum sheet that says yes or no',[
 ('What may one sale cost?',[
  p('Little Fern’s starter box sells for $60. These are practice numbers:'),
  T(['Where it goes','$'],['Plants and pot','20'],['Box and delivery','10'],['Card fee','2'],['Left before adverts','28']),
  p('So a sale may cost up to <strong>$28</strong> in adverts before Oliver loses money. At $20, he keeps $8.'),
  Q('An ad brings sales at $35 each. Oliver is happy because ‘it sells’. What do you say?',['Great, let us double it','‘Each sale loses $7. Selling more would lose more. Let us fix it first.’','Nothing, he is happy'],1,'35 − 28 = 7. It is a hard sentence on a happy day, and it is the reason he can trust you.')]),
 ('The words in the reports',[
  T(['Short','Plain meaning','Sum'],['CPM','Price for 1,000 views','spent ÷ views × 1,000'],['CTR','Of 100 views, how many tap','taps ÷ views × 100'],['CPC','Price for one tap','spent ÷ taps'],['Conversion rate','Of 100 visitors, how many buy','sales ÷ taps × 100'],['CPA','Price for one sale','spent ÷ sales'],['ROAS','Sales for each $1 spent','sales in $ ÷ spent'])]),
 ('Do it with 25 days at $20',[
  X('Spent $500    Views 50,000    Taps 1,000    Sales 25    Sold for $1,500'),
  R('Tap a sum',['CPM','500 ÷ 50,000 × 1,000 = $10'],['CTR','1,000 ÷ 50,000 × 100 = 2%'],['CPC','500 ÷ 1,000 = $0.50'],['Conversion rate','25 ÷ 1,000 × 100 = 2.5%'],['CPA','500 ÷ 25 = $20'],['ROAS','1,500 ÷ 500 = 3'])]),
 ('Break even',[
  p('At what ROAS does Oliver neither win nor lose? Price divided by what is left: 60 ÷ 28 = <strong>2.14</strong>. Above it he earns, below it he pays.'),
  Q('A friend’s shop is proud of ROAS 3. Is that good for every shop?',['Yes, 3 is good','It depends on what is left from each sale','No, it must be 10'],1,'A shop that keeps only $15 of every $60 needs 4 just to break even. The number means nothing without the margin.')]),
 ('Do it: the sum sheet',[
  ol('Build the six sums with formulas in your sheet.','Choose a product you know and guess its costs. Write ‘guess’ beside them.','Work out the most a sale may cost.','Write one sentence: ‘Ads can work here if…’.')]),
],'A sheet where you type five numbers and it answers: won or lost, and by how much.'),

P('People and Offers','WEEK 2','Who is worth reaching, what they are afraid of, and an offer that gives them a reason today.','Three groups and one offer',[
 ('Three temperatures',[
  T(['Group','They think','Show them'],['Cold','Who are you?','The problem, and who you are'],['Warm','I have seen you','Proof and answers'],['Hot','I nearly bought','A reason to finish']),
  p('Most beginners shout ‘Buy now!’ at cold people. That is a marriage proposal at the bus stop.')]),
 ('Find the real worry',[
  p('Oliver thinks that people want ‘premium plants’. Read reviews, questions and comments, and copy their exact words.'),
  R('Tap what people say',['‘I kill everything green’','They are not afraid of the price. They are afraid of failing.'],['‘I never know when to water’','They want to be told. A text message would help.'],['‘It arrived half dead’','They need to see the box and the promise.'],['‘Is it safe for my cat?’','One missing fact stops the sale.'])]),
 ('An offer is more than a price',[
  p('What do they get, what makes it easy, what takes the fear away, and why now?'),
  X('The Hard-to-Kill Box: three plants, $60.\nWe text you when to water.\nIf one dies in 30 days, we send a new one.\nThis week: order by Thursday, plant on Saturday.'),
  Q('Oliver wants ‘Only 3 left!’ on the ad. There are 400. What do you say?',['Yes, it works','‘We have a true reason: order by Thursday for Saturday’','Write 5 left'],1,'False pressure breaks trust and in many places the rules too. A delivery day is a reason that is also true.')]),
 ('Groups you must handle with care',[
  p('Do not suggest that you know something private about the reader: ‘Struggling with depression?’, ‘Are you in debt?’ Platforms refuse many such ads. Jobs, housing, credit, health, alcohol, gambling and politics have special rules. Read them before you plan.')]),
 ('Do it: three groups, one offer',[
  ol('Collect 20 real sentences from reviews in one market.','Group them into three worries.','Write for each: who, worry, proof that helps.','Write one offer with four true lines.')]),
],'20 real sentences, three worries and an offer in which every word is true.'),

P('Ads That Earn a Tap','WEEKS 2–3','Hooks, pictures and words for people who did not ask to see you.','Nine ads from three ideas',[
 ('The first second',[
  p('People do not hate ads. They skip what is not about them. The first line and the first picture have one job: ‘This is about me.’'),
  R('Tap to watch it improve',['Before','Little Fern: premium quality plants for every home. Shop now!'],['Their words','‘I kill everything green.’'],['The promise','‘I kill everything green.’\n\nGood. We picked three plants that forgive you.'],['The whole ad','‘I kill everything green.’\n\nGood. We picked three plants that forgive you. We text you when to water, and if one dies in 30 days, we send a new one.\n\nOrder by Thursday, plant on Saturday.'])]),
 ('Three ideas, not three commas',[
  T(['Idea','First line'],['The fear','‘I kill everything green.’'],['The moment','That corner behind the sofa has been empty for two years.'],['The proof','We forgot this plant for three weeks. Look.']),
  Q('Which test teaches you more?',['Blue button against green button','‘The fear’ against ‘the proof’','‘Buy now’ against ‘Shop now’'],1,'Big ideas make big differences. Small changes need huge numbers before you can see anything.')]),
 ('Pictures and short video',[
  ul('Show the plant in a normal room, and not in a palace.','A real hand opening the real box works well.','Tall shape for stories and reels. Words in the middle.','Say it in writing too. Many people watch without sound.','Real customers only with their written yes. Never invent one, and never with AI.')]),
 ('Learn from others, honestly',[
  p('In the Ad Library, look for ads that have been running for a long time. Nobody can see their profit, but few companies pay for months for something that fails. Copy the <em>idea behind it</em>, never the words or pictures.')]),
 ('Do it: nine ads',[
  ol('Take the three ideas.','Make three versions of each: a picture, a short video plan, words only.','Read each aloud. Would you say it to a friend?','Check each: is it true, allowed, and clear without sound?')]),
],'Nine ads in a grid. A friend can say in five seconds who each is for.'),

P('Meta Campaigns','WEEKS 3–4','Build a campaign for Facebook and Instagram in the right order, as a draft.','One complete draft campaign',[
 ('Three floors',[
  T(['Floor','You decide'],['Campaign','The goal: sales, leads, visits'],['Ad set','Who, where, when, how much'],['Ad','What they see']),
  p('Names and buttons move often. The three floors have stayed for years.')]),
 ('The goal changes who sees it',[
  p('The system looks for people who do what you ask for. Ask for likes, and you get people who like things.'),
  Q('Oliver wants sales. He chose ‘engagement’, because it was cheap. What happens?',['More sales for less','Many likes and few buyers','Nothing changes'],1,'That was his $200. The machine did exactly what he asked for.')]),
 ('Fewer boxes, more room',[
  p('Beginners cut people into tiny groups: ‘women, 25 to 27, who like ferns and yoga’. The system then has too little to learn from. Start wide with a clear ad, and let the ad choose the people.'),
  R('Tap a question',['How many ad sets?','One or two at the start. With $20 a day, ten ad sets get $2 each and learn nothing.'],['How many ads?','Three to five that are really different.'],['When may I judge?','Not after two hours. Give it several days, and enough money for several sales.'],['May I change it every day?','Big changes start the learning again. Decide on fixed days.'])]),
 ('Before you press publish',[
  ol('Is the spending limit set, for the day and for the account?','Does the link open on a phone, on the right page?','Is the purchase counted? (Part 6)','Is the price in the ad the price on the page?','Did somebody else read it?'),
  p('A zero too many in the budget is a story that every specialist can tell. Let it be somebody else’s.')]),
 ('Do it: the draft',[
  ol('Create a campaign for sales, as a draft.','One ad set: one country, wide age range that fits the product, $20 a day.','Add three of your ads.','Take a screenshot of each floor, with one sentence on why. <strong>Do not publish.</strong>')]),
],'A draft with three floors, a limit and three different ads, and you can explain every choice.'),

P('Google Campaigns','WEEKS 4–5','Reach people in the moment when they search, and stop paying for searches that will never buy.','A search campaign on paper',[
 ('They are looking for you',[
  p('On Instagram you interrupt somebody. On Google they ask. ‘Easy plants for dark room’ is a hand in the air.'),
  T(['They type','They want','Worth paying for?'],['why are my leaves yellow','Help','Perhaps with an article'],['easy house plants for dark rooms','To choose','Yes'],['buy snake plant delivery','To buy','Yes, first'],['snake plant drawing','A picture','No'])]),
 ('Three ways to match',[
  R('Tap a match type',['Exact: [snake plant delivery]','Searches with the same meaning. Few and precise.'],['Phrase: "snake plant delivery"','Searches that contain that meaning, for example ‘cheap snake plant delivery Leeds’.'],['Broad: snake plant delivery','Related searches too, even without your words. Much reach. It needs good tracking and close watching.']),
  p('Google changes how generous each type is. Read what people <em>really</em> typed in the search terms report, every week.')]),
 ('Words you do not want',[
  p('A <strong>negative keyword</strong> says: do not show me here.'),
  X('free, drawing, tattoo, jobs, plastic, wholesale, how to draw'),
  Q('You sell real plants. 40 taps came from ‘plastic snake plant’. What do you do?',['Raise the budget','Add ‘plastic’ as a negative keyword','Rewrite the ad'],1,'At $0.50 a tap those 40 cost $20, one whole sale. One word stops it.')]),
 ('An ad that answers',[
  X('Search:      easy house plants for dark rooms\nHeadline 1:  Plants for Dark Rooms\nHeadline 2:  Hard to Kill, From $60\nHeadline 3:  A New One if It Dies\nText:        Three plants that need little light. We text you when to water.\nPage:        the dark-room page, not the home page'),
  p('Repeat their words, answer their question, and send them to the page that continues the sentence.')]),
 ('Do it: the search plan',[
  ol('Find 30 searches with Keyword Planner, or by reading Google’s own suggestions.','Put them into three groups with the same wish.','Write 15 negative words.','Write one ad for each group.')]),
],'Three groups, 30 searches, 15 negatives and three ads that each answer one question.'),

P('Pages and Tracking','WEEKS 5–6','Where the tap lands, and how you know that a sale came from your ad.','A page check and a tracking plan',[
 ('The page finishes the sentence',[
  p('The ad says ‘three plants that forgive you’. The page must say it too, at the top, with the same picture and price. Otherwise people think that they are in the wrong place.'),
  T(['Look at','Question'],['Speed','Does it open quickly on mobile data?'],['Top','Same promise, same price?'],['Proof','Real reviews, the box, the 30 days'],['Button','Visible without searching?'],['Checkout','Any surprise cost?'])]),
 ('Whose problem is it?',[
  R('Tap what you see',['Many views, few taps','The ad. It does not concern them, or the wrong people see it.'],['Many taps, nobody stays','The page. Slow, or it says something else.'],['Many baskets, few sales','The checkout. Delivery cost, missing payment method, fear.'],['Many sales, no profit','The sums. Price, costs or offer.'])]),
 ('How a sale is counted',[
  p('A small piece of code on the page tells the platform: ‘This person bought, $60.’ Meta calls it a <strong>pixel</strong>, and Google uses a <strong>tag</strong>. Without it, the machine is blind and so are you.'),
  ul('Test it with a real test order before you spend.','Count a purchase once, and not each time the thank-you page loads.','Many countries require consent before tracking. The client decides with their adviser, and you respect the visitor’s no.')]),
 ('Why the numbers never agree',[
  p('Meta says 25 sales, Google says 12, and the shop says 30. Each counts differently: how many days back, seen or tapped, one device or two.'),
  Q('Meta claims 25 sales and Google 12. The shop had 30. How many sales did the ads bring?',['37','Nobody knows exactly. At most 30, and some were claimed twice','25'],1,'25 + 12 is more than the shop sold. Trust the shop’s own total first, and use the platforms to compare ads with each other.')]),
 ('Do it: check and plan',[
  ol('Take a real ad, tap it, and score the page with the five questions.','Name your links: source, campaign, ad.','Write a tracking plan: what is counted, where, who tests it.','Draw the way from view to sale, and mark where you would lose people.')]),
],'One page scored, three links with clear names, and a plan for a test order before the first dollar.'),

P('Testing and Growing','WEEKS 6–7','Change one thing, wait long enough, stop losers early and raise winners slowly.','A test log with three decisions',[
 ('A fair test',[
  ol('One question: ‘Does the fear beat the proof?’','One difference between the ads.','A rule <em>before</em> you start: how long, how much, what wins.','Wait.','Write down what you learned, even if you lost.')]),
 ('Is it a winner, or luck?',[
  T(['Ad','Spent','Sales','Per sale'],['Fear','$100','6','$16.67'],['Proof','$100','4','$25.00']),
  Q('Is ‘Fear’ the winner?',['Yes, stop the other','Not yet. Two sales are the whole difference. Let both run on','No, ‘Proof’ is better'],1,'Throw a coin ten times and you will often see six and four. Let each ad collect many more sales before you believe it.')]),
 ('When to stop',[
  p('Write the rule down on a calm day. For Little Fern: ‘If an ad has spent $60 without a sale, we stop it.’ That is about three times what a sale should cost.'),
  R('Tap a situation',['$10 spent, no sale','Wait. A sale is expected to cost about $20.'],['$60 spent, no sale','Stop. The rule decides, not hope.'],['5 sales at $35','Above $28. Stop or change the offer. Tell Oliver today.'],['20 sales at $18','Works. Raise the budget slowly.'])]),
 ('Growing without breaking it',[
  p('Raise the budget in steps, for example by a fifth, then wait a few days. The next thousand people are often harder to win than the first. When people have seen the same ad too often, taps fall and costs rise. This is <strong>ad fatigue</strong>, and the cure is a new idea.')]),
 ('Do it: the test log',[
  X('Question | Difference | Rule | Result | Learned | Next'),
  p('Fill three rows with the practice numbers in this course. Then plan the next test for each row.')]),
],'Three rows with a rule written before the result, and a decision that follows from it.'),

P('Clients, Reports and Safety','WEEKS 7–8','Explain a week in five lines, give bad news well and protect the account.','A weekly report and an account checklist',[
 ('Five lines',[
  X('Little Fern, first 25 days\nSpent $500, sold $1,500 (25 boxes)\nOne sale cost $20. Oliver keeps about $8 of each, $200 in total\nLearned: ‘I kill everything green’ beats the pretty photo\nNext: the same idea as a video\nI need: ten seconds of you opening a box, by Tuesday')]),
 ('Bad news',[
  chat(['Oliver','How are the ads?',False],['You','The last 15 days lost money. We spent $300 and made 7 sales, about $43 each. We need to be under $28.',True],['Oliver','What?!',False],['You','People tapped and left the page. The new page shows the price only at the end. I have paused the ads. If you agree, I will bring the old page back today.',True]),
  p('The number, the reason, what you did, and what you suggest. He is upset with the result, and not with you.'),
  Q('You notice on Friday that you set $200 a day instead of $20. What do you do?',['Repair it and hope','Stop it, ring Oliver now, and tell him the amount and what you will change','Blame the platform'],1,'He will find it on the bill. If he hears it from you, with a solution, he may stay. Agree in the contract who pays for such a mistake.')]),
 ('Protect the account',[
  ul('Two-step login for everyone. Few people with full rights.','‘Your page will be deleted today, click here’ is nearly always a trap.','The client’s card, the client’s account, a limit on the account.','Remove people who have left.','Read the advertising rules before you write, and not after a ban.')]),
 ('What do you charge?',[
  T(['Way','Good','Careful'],['Fixed monthly fee','Clear for both','Say how many hours and ads'],['Part of the spend','Grows with the work','You must not earn from waste'],['Part of the sales','Sounds fair','Depends on stock, price and page as well']),
  p('Keep your fee and the ad money apart. Oliver should always see what went to Google, and what went to you.')]),
 ('Do it: the report',[
  ol('Write the five lines with the good numbers from Part 1.','Write them again with the bad numbers above.','Read the bad one to a friend. Would they stay your client?','Make a list of who may do what in the account.')]),
],'Two reports, one good and one bad, and both can be read in twenty seconds.'),

P('Capstone and Career','WEEKS 8–9','Build the Ad Lab for one business, show how you decide, and find your first client.','The Ad Lab, in one link',[
 ('THE CAPSTONE: The Ad Lab',[
  p('Choose a business that says yes, or invent one.'),
  T(['Piece','What it holds','From'],['Sum sheet','What a sale may cost','Part 1'],['People and offer','Three worries, one true offer','Part 2'],['Nine ads','Three ideas','Part 3'],['Meta draft','Three floors, explained','Part 4'],['Search plan','Groups, negatives, ads','Part 5'],['Page and tracking','Score, links, plan','Part 6'],['Test log','Three rules, three decisions','Part 7'],['Two reports','A good and a bad week','Part 8']),
  W('Write ‘practice campaign, invented numbers’ on the first page. Never show made-up results as if they were real. In this job it is the lie that ends careers.')]),
 ('If you have never spent a dollar',[
  p('Say so. Then show how you think: why this group, why this rule, when you would stop. An owner who has lost $200 on likes will understand you at once.'),
  p('Meta and Google both offer free training and exams of their own. Check what is on offer today. They do not replace proof, and they help with a first look.')]),
 ('Finding the work',[
  p('Search for: <em>junior media buyer</em>, <em>paid social assistant</em>, <em>PPC assistant</em>, <em>Google Ads specialist</em>, <em>performance marketing</em>. An assistant job in an agency lets you see many accounts quickly.'),
  Q('A client wants ads for a ‘miracle cure’. Good money. What do you do?',['Take it','Say no. The claim is not proven, people could be hurt, and accounts get banned for it','Write it more softly'],1,'Your name is on the campaign. There are enough plants, shoes and dentists to advertise.')]),
 ('Your first message',[
  X('Hi Megan,\nYour ad says ‘free delivery’, and the page asks for $6 at the checkout.\nSome people will leave right there, and you have already paid for their tap.\nI wrote down three small changes, no charge: [link]\nI plan and test ads for small shops. This is how I work: [link]\nCan we talk for ten minutes on Wednesday?')]),
],'The Ad Lab opens from one link, says clearly what is practice, and has gone out with five messages that each name one real leak.'),

P('Cheat Sheets','REFERENCE','Sums, launch checks and repairs on three small pages.','Always open in a second tab',[
 ('Sums on one page',[
  X('CPM   = spent ÷ views × 1,000\nCTR   = taps ÷ views × 100\nCPC   = spent ÷ taps\nCPA   = spent ÷ sales\nROAS  = sold ÷ spent\nBreak-even ROAS = price ÷ what is left before ads'),
  p('First question, always: what may one sale cost?')]),
 ('Before launch on one page',[
  ol('Limit for the day and the account.','The right goal.','Link opens on a phone.','Same promise and price on ad and page.','Test order counted once.','Stop rule written down.','A second pair of eyes.')]),
 ('Repairs on one page',[
  T(['You see','Look at'],['Few taps','The idea, the first line'],['Taps, nobody stays','Page speed and promise'],['Baskets, no sales','Delivery cost, payment, trust'],['Sales, no profit','Price, costs, offer'],['It used to work','People have seen it too often'])]),
],None),

P('Study Plan','STUDY PLAN','A week-by-week plan at about one hour a day, with one rest day.','Your week-by-week schedule',[
 ('The plan',[
  T(['Week','Read','Make'],['1','Parts 0 and 1','The sum sheet'],['2','Part 2, begin 3','Three worries, one offer'],['3','Finish Part 3, begin 4','Nine ads'],['4','Finish Part 4, begin 5','The Meta draft'],['5','Finish Part 5, begin 6','The search plan'],['6','Finish Part 6, begin 7','Page score, tracking plan'],['7','Finish Part 7, begin 8','The test log'],['8','Finish Part 8, begin 9','Two reports'],['9','Part 9','The Ad Lab, five messages'])]),
 ('If you fall behind',[
  ul('Never skip Part 1. The sums are what clients cannot find elsewhere.','No account yet? Draw the three floors in your sheet.','On the bus: each ad you see, ask ‘which worry?’'),
  Q('Fifteen minutes today. What is the best use?',['Watch ‘how I made millions with ads’','Write five first lines for one worry','Change the colours of your sheet'],1,'The first line decides more than any button. And nobody can buy that skill for you.')]),
],None),
]
