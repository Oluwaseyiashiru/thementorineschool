from build_course import *
COURSE = dict(folder='recruiter', slug='recruiter', name='Recruiter & Talent Sourcer', after='healthcare-analyst', weeks='6–8', a='a', role='remote recruiter',
 tag='Find the right person for the right job', project='the Hiring Kit',
 sub='Learn to fill a job the fair way: understand the role, find people others miss, write messages they answer, interview with a plan and keep everyone informed. You run one complete search for a made-up company. If you are curious about people, you can start.',
 blurb='The intake talk, job adverts, search strings, outreach, screening, fair interviews, offers and hiring numbers — ending in The Hiring Kit, one full search from first call to first day, with full training pages inside.',
 subtitle='The complete recruiter training — role intake, sourcing, outreach, screening, fair interviews, offers and hiring data. Recommended duration: 6–8 weeks.',
 desc='Find people, write to them, screen fairly and fill jobs remotely. Free 12-part syllabus, 6–8 weeks, capstone and certificate. Start free for 7 days.',
 tools=['LinkedIn','Google Search','Google Sheets','Google Calendar','Zoom or Google Meet','An applicant tracking system (free plan or trial)','Any AI chat tool'])
PARTS = [
P('Start Here','START HERE','What recruiters and sourcers do, who they serve, and the search you will run.','Your tools are ready and you have met Harbour Desk',[
 ('What the job really is',[
  p('A company needs someone, and someone needs that company. They do not know each other yet. You make the meeting possible, and you make it fair.'),
  T(['Role','Main work'],['Sourcer','Finds people and starts the conversation'],['Recruiter','Runs the whole search, from first call to offer'],['Recruiting coordinator','Plans interviews and keeps everyone informed'],['HR','Looks after people once they work there']),
  p('Beginners often start as sourcer or coordinator. This course teaches both, and the whole search.')]),
 ('One day at work',[
  R('Tap an hour of the day',['9:00','Answer candidates first. They are waiting and wondering.'],['10:00','Search. Twenty good profiles, with one reason for each.'],['11:30','Write ten messages, each for one person.'],['14:00','Three short calls with candidates.'],['16:00','Tell the hiring manager who is next and what you need. Tell people ‘no’ kindly.'])]),
 ('Meet Harbour Desk',[
  p('You will recruit for <strong>Harbour Desk</strong>, a made-up company. It makes booking software for boat tours, and has 20 people in five countries. Rachel leads customer support, and she needs a <strong>support specialist</strong>.'),
  p('All candidates in this course are invented.')]),
 ('Three rules',[
  ul('<strong>Candidates never pay.</strong> Anyone who takes money for a job or an interview is not doing this work.','<strong>Everyone gets an answer.</strong> A kind no is better than silence.','<strong>Judge the work, not the person.</strong> Same questions, same measure, for all.'),
  Q('Your uncle offers you money to move his son to the top of the list. What do you say?',['Yes, quietly','‘He is welcome to apply, and he will get the same fair look as everyone’','Nothing'],1,'You have been friendly to your uncle, honest to the company, and fair to forty people who will never know about it.')]),
 ('Set up',[
  ol('Complete your LinkedIn profile. Candidates will look at it before they answer you.','Make a sheet called <em>Harbour Desk Search</em>.','Open a calendar with two time zones.','Write the sentence that you want candidates to say about you after a no.')]),
],'A profile that you would trust, an empty search sheet, and three rules in your own words.'),

P('The Intake Talk','WEEK 1','Find out what the job really needs, before you look for a single person.','A one-page role card',[
 ('What they say and what they need',[
  p('Rachel says: ‘I need a rock star, five years’ experience, perfect English, a degree.’ If you search for that, you will find nobody, or the wrong one. Ask what the person will <strong>do</strong>.'),
  R('Tap a wish and hear the question',['‘Five years’ experience’','‘What can someone do after five years that they cannot do after two?’ → ‘Stay calm when three boats cancel.’'],['‘A degree’','‘Who on your team is great? Do they have one?’ → ‘Hm. Two of them do not.’'],['‘Perfect English’','‘Is it for speaking or writing?’ → ‘Writing. We rarely call.’'],['‘A culture fit’','‘What does somebody do who fits?’ → ‘They write things down, so others can help.’'])]),
 ('Must, nice and no',[
  T(['Must have','Can learn here','Not important'],['Writes clearly and kindly','Our software','A degree'],['Stays calm with angry people','Boat words','Which industry'],['Works 9 to 5 London time','Help articles','An accent']),
  p('Keep the musts to five or fewer. Every extra must closes the door to good people.')]),
 ('Four questions that save weeks',[
  ol('What will this person have achieved after three months?','Where may they live, and how are they employed?','What is the pay range, and may I say it?','Who decides, in how many steps, and by when?'),
  Q('Rachel does not want to tell you the pay. What do you do?',['Search anyway','Explain that people will drop out at the end, and ask for a range that you may share','Guess'],1,'Pay is the first thing that candidates want to know. In some places adverts must state it by law. Better one hard minute today than three lost weeks.')]),
 ('Do it: the role card',[
  X('ROLE      Support specialist, Harbour Desk\nWHY NOW   Bookings doubled, answers take two days\nIN 3 MONTHS   Answers 40 messages a day, alone\nMUSTS     (five or fewer)\nCAN LEARN\nWHERE, HOURS, CONTRACT\nPAY       range, may be shared: yes\nSTEPS     call → writing task → talk with Rachel → offer\nDECIDES   Rachel, by 30 April'),
  p('A friend plays Rachel. Fill the card in 20 minutes, and read it back to them. They will correct something, and that is why you read it back.')]),
],'One card, five musts at most, a pay range and a date. ‘Rachel’ read it and said yes.'),

P('The Job Advert','WEEK 2','Write an advert that the right person recognises as their own.','An advert that you would answer',[
 ('A letter to one person',[
  T(['People ask','The advert answers'],['What will I do?','Three real tasks from one week'],['Could I do it?','Five musts, in plain words'],['What do I get?','Pay, hours, days off, what I learn'],['Where?','Which countries, which time zone'],['Then what?','The steps, and when they will hear from you'])]),
 ('Repair this advert',[
  R('Tap to watch it improve',['Before','We are a dynamic, fast-paced company seeking a customer support ninja who is a native speaker with a young spirit and can work under pressure. Competitive salary.'],['Say the work','You will answer about 40 messages a day from people who run boat tours. Some are worried: it is Saturday, and a booking has disappeared.'],['Say who','You write clearly and kindly. You stay calm. You work 9 to 5, London time. No degree needed, and we teach you the boats.'],['Say the deal','Pay: [range]. Remote from Nigeria, Kenya, Ghana or the UK.\nThree steps: a call, a short paid writing task, a talk with Rachel.\nEveryone gets an answer within a week.'])]),
 ('Words that shut people out',[
  p('Words can tell good people that they are not meant, and some of them are against the law.'),
  T(['Avoid','Write'],['Native speaker','Excellent written English'],['Young team','A team of 20'],['Ninja, rock star','Support specialist'],['Must be healthy','Say what the task needs, and offer adjustments']),
  Q('Rachel asks for ‘a young mother or a woman without children’. What do you do?',['Write it more nicely','Refuse to put it in, and explain that age, sex and family are not allowed to decide','Filter silently'],1,'In many countries that is discrimination, and it is unfair everywhere. Filtering silently is the same thing, only hidden.')]),
 ('Do it: your advert',[
  ol('Write it from the role card, in under 300 words.','Read it aloud. Remove every word that any company could use.','Ask someone who could do the job: ‘Would you apply? What is missing?’','Make a version of three lines for social media.')]),
],'Under 300 words, with pay and steps. A person who could do the job said ‘I would apply’.'),

P('Finding People','WEEKS 2–4','Search with clever words, look in unusual places, and build a fair list.','A list of 60 people, each with a reason',[
 ('Think of their words',[
  p('The person you need may never call themselves a ‘support specialist’. Collect the words <em>they</em> would use:'),
  ul('Titles: customer support, customer service, help desk, client care, guest relations.','Tools: Zendesk, Intercom, Freshdesk.','Places where people learn this: hotels, airlines, telecom shops, NGOs.')]),
 ('Search strings',[
  p('Three small words do most of the work. This is called <strong>Boolean search</strong>.'),
  T(['Sign','Does','Example'],['AND','Both must be there','support AND writing'],['OR','One is enough','support OR service'],['NOT or −','Leaves out','NOT manager'],['( )','Groups','(support OR service) AND email'],['‘ ’ straight double quotes','Exact words','"customer support"']),
  R('Build it step by step',['1. The title','"customer support" OR "customer service" OR "client care"'],['2. Add a must','("customer support" OR "customer service" OR "client care") AND (email OR chat)'],['3. Add the place','("customer support" OR "customer service" OR "client care") AND (email OR chat) AND (Lagos OR Accra OR Nairobi)'],['4. Leave out','("customer support" OR "customer service" OR "client care") AND (email OR chat) AND (Lagos OR Accra OR Nairobi) NOT (manager OR director)'])]),
 ('The same in Google',[
  X('site:linkedin.com/in ("customer support" OR "customer service") (email OR chat) Nairobi -manager'),
  p('In Google a space means AND, and a minus means NOT. Tools have limits and rules. Search by hand, and do not use robots that copy whole websites.')]),
 ('Look where others do not',[
  R('Tap a place',['Your own old lists','Someone who came second last time may be perfect now.'],['Communities','Support groups on Slack, Facebook or WhatsApp. Read the rules, and ask before you post.'],['Colleagues','‘Who is the calmest person you ever worked with?’'],['Other jobs','A hotel receptionist writes kindly to angry people all day long.']),
  Q('Your first 30 people went to the same two universities. What now?',['Good, they are clever','Widen the search: other cities, other paths, other words','Take only the best 10'],1,'Your list decides who can get the job at all. If it is narrow, the most honest interview cannot repair it.')]),
 ('Do it: 60 people',[
  p('Practise with public work profiles, keep the list private, and delete it when you have finished.'),
  ol('Make columns: name, link, now, reason, doubt, status, date.','Use at least three strings and three places.','Write one reason in ten words for each. ‘Looks good’ is not a reason.','Keep only what the search needs. Nothing about age, family, religion or health.')]),
],'60 rows from three places, each with a real reason, and nothing that you could not show to the person.'),

P('The First Message','WEEK 4','Short messages that show you looked, and follow-ups with manners.','Ten messages worth answering',[
 ('Four lines',[
  T(['Line','Example'],['1. Why you','You wrote about calming a guest whose room was given away.'],['2. The job','Harbour Desk needs exactly that, for people who run boat tours.'],['3. The facts','Remote, 9 to 5 London time, [pay range].'],['4. A small ask','Would you like to see the advert?'])]),
 ('Repair this message',[
  R('Tap to watch it improve',['Before','Dear Candidate, I came across your impressive profile and have an exciting opportunity. Kindly send your updated CV.'],['Say why them','Hi Daniel, you wrote about calming a guest whose room was given away. That is a rare skill.'],['Say what','Hi Daniel, you wrote about calming a guest whose room was given away. That is a rare skill.\n\nI am looking for a support specialist for Harbour Desk: software for boat tours, 20 people, remote, 9 to 5 London time, [pay range].'],['Ask little','Hi Daniel, you wrote about calming a guest whose room was given away. That is a rare skill.\n\nI am looking for a support specialist for Harbour Desk: software for boat tours, 20 people, remote, 9 to 5 London time, [pay range].\n\nWould you like to see the advert? If not, no problem at all.'])]),
 ('Follow up, then stop',[
  p('One reminder after four or five days, with something new in it. One goodbye a week later. Then stop.'),
  Q('Daniel answers: ‘Not now, my daughter was just born.’ What do you do?',['Ask again next week','Congratulate him, ask if you may write in six months, and set a reminder','Delete him'],1,'You are not filling only this job. You are building a circle of people who like to hear from you.')]),
 ('Their data, their choice',[
  p('Say where you found them if they ask. Stop when they say stop. Delete them when they want it. In Europe, the UK, Nigeria and many other places the law gives them such rights. Your company should tell you how long you may keep a list.')]),
 ('Do it: ten messages',[
  ol('Choose your ten strongest rows.','Write ten first lines. No two may be alike.','Keep each message under 80 words.','Mix them up. Can a friend match each message to the right profile?')]),
],'Your friend matched all ten. That is what ‘personal’ means.'),

P('Screening','WEEK 5','Read CVs with care, hold a 20-minute call, and write a note that others can trust.','Three screening calls and three notes',[
 ('Reading a CV',[
  p('Read for the musts, and nothing else. A gap is a gap: it may be a child, an illness, or a year of learning.'),
  Q('Two CVs. One is beautiful and vague. One is plain and says: ‘Answered 50 emails a day, trained two new people.’ Whom do you ring?',['The beautiful one','The plain one, and perhaps both','Neither'],1,'The job is answering messages, not designing CVs. Proof beats polish.')]),
 ('The 20-minute call',[
  ol('<strong>2 min:</strong> who you are, how the call goes, ‘is now still good?’','<strong>3 min:</strong> the job, honestly, with the hard part in it.','<strong>10 min:</strong> three questions on the musts.','<strong>3 min:</strong> their questions, pay, hours, start.','<strong>2 min:</strong> what happens next, and when.'),
  chat(['You','Tell me about a time when a customer was angry and you could not give them what they wanted.',True],['Daniel','A guest wanted a refund, but it was outside the rules...',False],['You','What did you say first?',True],['Daniel','I said: I would be angry too. Then I told him the two things I could do.',False])]),
 ('Ask about the past',[
  T(['Weak','Better'],['Are you good under pressure?','Tell me about your worst day at work this year'],['Do you like teamwork?','When did you last need help? Whom did you ask?'],['What are your weaknesses?','What would your last boss want you to do more of?']),
  p('Listen for four things: the situation, their task, what <em>they</em> did, and how it ended. Many people call it <strong>STAR</strong>.')]),
 ('What you do not ask',[
  R('Tap a question',['‘Do you plan to have children?’','Never. Ask nobody.'],['‘Where are you really from?’','Never. If the law requires a work permit, ask everyone the same: ‘Are you allowed to work in …?’'],['‘How old are you?’','Not needed. Only a legal minimum age may matter.'],['‘What did you earn before?’','Forbidden in some places, and it carries old unfairness along. Ask what they hope for.'])]),
 ('Notes that others can trust',[
  X('Daniel O.        Screened 14 April\nWrites clearly:  yes, two emails before the call, short and warm\nCalm:            ‘I would be angry too’, then gave two options\nHours:           fine\nOpen question:   has never used a ticket system\nPay hope:        inside the range\nNext:            writing task'),
  p('Facts and quotes. Never ‘nice voice’, ‘seems young’ or ‘not our type’. Imagine that Daniel will read it. In many countries he may ask to.')]),
 ('Do it: three calls',[
  ol('Three friends each invent a person who wants the job.','Ask all three the same questions.','Write each note within ten minutes.','Compare them by the musts. Would a stranger choose the same one?')]),
],'Three calls with the same questions, and three notes without one word about looks, age or ‘feeling’.'),

P('Fair Interviews','WEEKS 5–6','Same questions, same measure, a small real task, and a decision that you can explain.','A scorecard and a task',[
 ('Why a plan is fairer',[
  p('Without a plan we like people who are like us. With a plan we compare answers. Everyone gets the same questions, in the same order, and points before anyone talks about it.')]),
 ('The scorecard',[
  T(['Must','1','3','5'],['Writes clearly','I had to read it twice','Clear','Clear, warm and short'],['Stays calm','Blames the customer','Stays polite','Names the feeling, offers a way'],['Shares knowledge','Keeps it in their head','Tells others','Writes it down for others']),
  R('Give points to an answer about an angry customer',['‘I told him to read the rules’','1. He may be right, and the customer is gone.'],['‘I apologised and passed him to my boss’','3. Polite, and it ended for him there.'],['‘I said I would be angry too, gave him two options, and wrote a note so the next one would be easier’','5. The feeling, a way, and something for the team.'])]),
 ('A small, real task',[
  p('Give a task that looks like the job, takes less than an hour, and does not produce free work for the company. If it is longer, pay for it.'),
  X('Three customer messages are attached. Please answer each in under 80 words.\nTime: about 40 minutes. You may use any help you normally use. Tell us which.\nWe look at: clarity, warmth, a next step.'),
  Q('A candidate says that they used AI for the task. What do you do?',['Reject them','Look at the result by the same scorecard, and ask in the talk how they checked it','Ignore it'],1,'You said that they may use help. The question is whether they notice when the help is wrong.')]),
 ('Deciding together',[
  ol('Everyone gives points alone, in writing.','Then compare. Start with the biggest difference.','Ask: ‘What did they say that made you give a 2?’','Decide by the musts. Write two sentences of reasons.'),
  W('‘I just have a feeling’ is where unfairness hides. Ask for the sentence behind the feeling. Sometimes there is one, and sometimes there is not.')]),
 ('Help people to be good',[
  p('Send the topics the day before. Test the link. Offer adjustments to everyone: ‘Do you need anything different for the call?’ You want to see their work, not their fear.')]),
 ('Do it: scorecard and task',[
  ol('Write 1, 3 and 5 for each must.','Write four questions and one task.','Two friends score the same recorded answer, separately.','If they differ by more than one point, make your words clearer.')]),
],'Two people scored the same answer with no more than one point between them.'),

P('Offers and Good Goodbyes','WEEKS 6–7','Plan interviews, make an offer that holds, and say no in a way that people remember well.','An offer call and three kind refusals',[
 ('The calendar puzzle',[
  p('Three people in three countries, one hour. Offer times in <em>their</em> time zone, put the zone in the invitation, and send the names of everyone who will be there.'),
  Q('Rachel in London is free from 14:00 to 15:00 in July. When is that for Mercy in Nairobi?',['14:00 to 15:00','16:00 to 17:00','12:00 to 13:00'],1,'In July, London is one hour ahead of world time and Nairobi is three. That is two hours. In winter it is three, so check each time.')]),
 ('The offer',[
  chat(['You','Daniel, we would love you to join us. Shall I go through it?',True],['Daniel','Yes! Yes, please.',False],['You','[Pay], 25 days off, start on 1 June, 9 to 5 London time. You will have it in writing within the hour. What would you like to think about?',True],['Daniel','I have another offer. I need until Thursday.',False],['You','Of course. What matters most to you in the choice?',True]),
  p('Never promise what is not in the contract. Never push with ‘only today’.')]),
 ('Checks',[
  p('References and other checks come at the end, with the candidate’s permission, and only what the job and the law allow. Let the company say which.')]),
 ('A kind no',[
  R('Tap a no',['After the CV','Hi Tom, thank you for applying. We chose people who have already answered customers in writing. If you gain that, please try again. I wish you luck.'],['After the task','Hi Ann, your answers were warm. Others gave a clearer next step, and that decided it. Thank you for your time.'],['After the last talk','Ring first. ‘Mercy, I am sorry, it is a no this time. It was very close. May I tell you what Rachel liked?’']),
  p('One true reason, one kind sentence, on time. Ask the company how much detail you may give.')]),
 ('Until the first day',[
  ul('One message each week between yes and the first day.','Laptop, accounts and contract ready a week before.','On day one: a name, a face and a first small task.','After two weeks, ask both sides: ‘Is it what you expected?’')]),
 ('Do it: call and letters',[
  ol('Practise the offer call. Your friend hesitates.','Write three refusals.','Plan the first week for Daniel on half a page.')]),
],'An offer without pressure, and three refusals that you would not be ashamed to receive.'),

P('Numbers, Tools and Trust','WEEK 7','See where a search gets stuck, keep people’s data safe, and use AI without handing over the decision.','A one-page search report',[
 ('Read the search',[
  p('Practice numbers for Harbour Desk:'),
  T(['Step','People'],['On the list','120'],['Got a message','60'],['Answered','21'],['Screening call','12'],['Interview with Rachel','5'],['Offer','1'],['Said yes','1']),
  p('21 of 60 answered. That is 35%.'),
  Q('Rachel says: ‘Find me more people!’ What do you look at first?',['Another 120 names','How long the five waited for her answer, and why 7 of 12 stopped after the call','A new advert'],1,'There are enough people at the top. If the middle leaks, more names will leak as well.')]),
 ('Tracking systems',[
  p('An <strong>applicant tracking system</strong>, or ATS, keeps each person, step, message and note in one place. Greenhouse, Workable, Lever and others look different and work in the same way. Every person has a step, a next action and a date.')]),
 ('AI: helper, not judge',[
  T(['Fine','Not fine'],['Make this advert shorter','‘Sort these CVs from best to worst’, and accept it'],['Suggest other job titles to search','Upload CVs to a free chat'],['Draft questions for a must','Guess a person’s mood or character from a video']),
  p('Tools learn from the past, and the past was not always fair. Some places have special laws for AI in hiring. A person decides, and that person can explain why.')]),
 ('Your weekly line to Rachel',[
  X('Harbour Desk, week 3\n5 people in talks, 2 strong: Daniel, Mercy\nStuck: Mercy has waited 6 days for a time with you\nI need: 30 minutes on Wednesday or Thursday\nRisk: Daniel has another offer')]),
 ('Do it: the report',[
  ol('Put the numbers in a sheet. Work out the percentage for each step.','Mark the weakest step.','Write one change, and how you will know if it helped.','Write the five lines to Rachel.')]),
],'A page with seven steps, one weak point, one change and one clear request.'),

P('Capstone and Career','WEEKS 7–8','Run one full search, build the Hiring Kit, and use it to be hired yourself.','The Hiring Kit, in one link',[
 ('THE CAPSTONE: The Hiring Kit',[
  p('Choose a new role: a bookkeeper, a designer, a nurse. Run it from start to end with friends as candidates.'),
  T(['Piece','What it holds','From'],['Role card','Five musts, pay, steps','Part 1'],['Advert','Long and short','Part 2'],['Search','Strings, places, how you widened it','Part 3'],['Messages','Ten first lines','Part 4'],['Screening','Questions, three notes','Part 5'],['Interview','Scorecard and task','Part 6'],['Offer and no','Call plan and letters','Part 7'],['Report','Numbers and one change','Part 8']),
  p('<strong>Take out every real name, photo and link before you share it.</strong> A recruiter who shows other people’s data will not be trusted with more.')]),
 ('Know your market',[
  p('Companies hire recruiters in three ways: in their own team, through an agency, or as a freelancer for one role. Ask how you are paid, by the hour, by month or per hire, and when.'),
  Q('An agency wants you to charge candidates a ‘registration fee’. What do you do?',['Accept, it is small','Refuse. The employer pays for recruiting','Ask for a share'],1,'Charging people for work is forbidden in many countries, and it hits those who have the least. It is also a well-known sign of a job scam.')]),
 ('Finding the work',[
  p('Search for: <em>talent sourcer</em>, <em>recruiting coordinator</em>, <em>junior recruiter</em>, <em>recruitment virtual assistant</em>, <em>talent acquisition</em>.'),
  X('Hi Sarah,\nYou have three support roles open, and the first one has been up for two months.\nI ran a full practice search for a role like it: card, search strings, messages, scorecard and numbers: [link]\nThe strings on page 3 may help you today.\nCould I source for you for two weeks?')]),
 ('You are the candidate now',[
  p('You know what the other side needs: proof for each must. Write your CV like Daniel’s note. In the interview, tell short stories with a situation, a task, what you did and how it ended. And ask them: ‘What will this person have achieved after three months?’')]),
],'The Hiring Kit opens from one link, contains no real person’s data, and has gone out with five personal messages.'),

P('Cheat Sheets','REFERENCE','Search, calls and fairness on three small pages.','Always open in a second tab',[
 ('Search on one page',[
  X('(title OR title OR title) AND (must OR must) AND (place) NOT (level)\n\nGoogle:  site:linkedin.com/in "title" must place -manager'),
  ul('Three strings, three places.','A reason in ten words for each person.','Is the list narrow? Change words, cities and paths.')]),
 ('Calls on one page',[
  ol('Who I am, how it goes, is now good?','The job, with the hard part.','Three questions about the past.','Their questions, pay, hours.','What comes next, and when.'),
  p('Situation, task, what <em>you</em> did, how it ended.')]),
 ('Fairness on one page',[
  T(['Always','Never'],['Same questions, same points','Age, family, religion, health, looks'],['Points before talking','‘I have a feeling’ without a sentence'],['A reason in writing','Money from candidates'],['An answer to everyone','Silence'])]),
],None),

P('Study Plan','STUDY PLAN','A week-by-week plan at about one hour a day, with one rest day.','Your week-by-week schedule',[
 ('The plan',[
  T(['Week','Read','Make'],['1','Parts 0 and 1','The role card'],['2','Part 2, begin 3','The advert, the first string'],['3','Part 3','40 people'],['4','Finish Part 3, then 4','60 people, ten messages'],['5','Part 5, begin 6','Three calls, three notes'],['6','Finish Part 6, begin 7','Scorecard, task'],['7','Finish Part 7, then 8','Offer call, refusals, report'],['8','Part 9','The Hiring Kit, five messages'])]),
 ('If you fall behind',[
  ul('Keep Part 1. A wrong role card spoils every later week.','60 people are too many? Do 30, and do them well.','Calls need other people, so book your friends early.'),
  Q('Fifteen minutes today. What is the best use?',['Build one new search string and test it','Buy a course on psychology','Follow 50 recruiters'],0,'A better string finds people whom nobody else has written to. That is the craft.')]),
],None),
]
