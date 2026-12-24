from build_course import *
COURSE = dict(folder='aitrainer', slug='ai-data-trainer', name='AI Data Trainer', after='ai-prompt-engineer', weeks='5–7', a='an', role='AI data trainer',
 tag='Teach AI what a good answer looks like', project='the Judge’s Notebook',
 sub='People teach AI by labelling, rating, correcting and explaining. Learn to read a guideline closely, judge answers fairly, check facts, write model answers and pass the entry tests. You also learn which offers are traps, and why this should not be your only income.',
 blurb='Guidelines, labels, rating answers, fact checks, model answers, reasons, entry tests, fair pay and scams — ending in The Judge’s Notebook, a tested set of labelled and rated examples, with full training pages inside.',
 subtitle='The complete AI data training course — guidelines, labelling, rating, fact checks, model answers, quality and safe work. Recommended duration: 5–7 weeks.',
 desc='Label data, rate AI answers, check facts and pass entry tests. Free 12-part syllabus, 5–7 weeks, capstone and certificate. Start free for 7 days.',
 tools=['Google Sheets','Google Docs','Any free AI chat tool','A search engine','A notebook for your reasons','A timer'])
PARTS = [
P('Start Here','START HERE','What AI trainers do, the honest truth about the work, and the practice project you will join.','Your notebook has its first three judgements',[
 ('What the job really is',[
  p('AI learns from examples. People make them: they mark what is in a picture, choose the better of two answers, find mistakes and write what a good answer would have been. That is <strong>AI data training</strong>, also called data annotation.'),
  T(['Task','In plain words'],['Labelling','This is a bus. This message is a complaint'],['Rating','Answer B is better, because...'],['Correcting','This line is false. Here is the right one'],['Writing','A model question and a model answer'],['Attacking, with permission','Can I make it say something harmful?'])]),
 ('The honest truth',[
  p('This work is real, and it is <strong>unsteady</strong>. A project can end tonight. Many of the better-paid projects want experts: doctors, programmers, lawyers, teachers, people who write a language very well.'),
  ul('Treat it as a second income, not your only one.','Your own knowledge is your advantage: a language, a trade, a degree, a region.','The skill underneath, judging text carefully, helps you in many other jobs.')]),
 ('Your unfair advantage',[
  R('Tap what you already know',['Yoruba, Hausa, Igbo, Pidgin, Swahili','Projects need people who hear what is natural, and what no one would say.'],['Nursing, accounting, law, teaching','Expert projects ask for proof, such as a degree or a licence.'],['Code','Reading and testing code answers is a field of its own.'],['‘Only’ good English','Then be the most careful reader in the room. This course is for you.'])]),
 ('Meet Paper Lantern',[
  p('You join a practice project at <strong>Paper Lantern</strong>, a made-up company that is teaching an assistant to help small shops. Your reviewer is Iris. She is friendly, and she asks ‘Why?’ after each judgement.')]),
 ('First three judgements',[
  ol('Make a sheet: <em>Task, My judgement, My reason, Rule, Sure? (1 to 3)</em>.','Ask an AI chat three questions about something you know very well.','Judge each answer: good, usable or bad.','Write one sentence of reason. Not ‘sounds good’.'),
  Q('Which reason would Iris accept?',['‘It is nicely written’','‘It says the market opens at 7. It opens at 6, so the shop owner comes too late’','‘I feel that it is wrong’'],1,'She can check it, and she can see why it matters. A feeling is a good start, and the reason is the work.')]),
],'Three rows in your sheet, and each reason could be checked by a stranger.'),

P('How AI Learns From You','WEEK 1','Just enough about how AI works to understand why your tiny decision matters.','A one-page explanation for a friend',[
 ('It guesses the next piece',[
  p('A language model has seen huge amounts of text. When you ask something, it builds an answer piece by piece out of what usually follows. It does not look into a book of truth. For this reason it can be wrong in a very confident voice. That is called a <strong>hallucination</strong>.')]),
 ('Where you come in',[
  R('Tap a step',['1. It has read a lot','It can write, but it does not know what helps people.'],['2. People show good answers','It learns the pattern: question, helpful answer.'],['3. People choose between two','It learns what is preferred, and does more of it.'],['4. People test it','They look for mistakes and danger, before others find them.'])]),
 ('Small mistakes get copied',[
  p('If a hundred trainers prefer the longer answer because it looks clever, the assistant becomes a chatterbox. It learns what you <em>reward</em>, and not what you meant.'),
  Q('Two answers are both right. One is short, one has five extra paragraphs. The guideline says ‘prefer the shortest complete answer’. Which one?',['The long one, more work went into it','The short one','Either'],1,'Nobody needs to like the rule. If each trainer follows their own taste, the machine learns noise.')]),
 ('Whose view is missing?',[
  p('If all examples show weddings in white, the machine will call a bride in green a mistake. You notice what others do not. Write it down as a comment, calmly, with an example. This is one of the most valuable things that you can bring.')]),
 ('Do it: explain it',[
  ol('Explain to a friend in one minute how AI learns, without technical words.','Find one wrong sentence in an AI answer about your own town.','Write: what it said, what is true, how you know.','Write what a machine would learn if we rewarded that answer.')]),
],'A friend can repeat your explanation, and you have caught the machine once.'),

P('Reading the Guideline','WEEKS 1–2','The most important skill of all: do what the rules say, even where you would have done otherwise.','Twenty labels with rules',[
 ('The guideline is the boss',[
  p('It may have five pages or a hundred. Read it twice. The first time for the idea, the second time with a pencil for the words <em>always, never, only, unless</em>.')]),
 ('A small guideline',[
  X('PAPER LANTERN, messages to a shop (practice)\nLabel each message with ONE label.\nCOMPLAINT   something went wrong\nQUESTION    they want to know something\nORDER       they want to buy\nOTHER       nothing fits\nRule 1  If a complaint is present, COMPLAINT always wins.\nRule 2  Label what is written, not what you guess.\nRule 3  If you are unsure, use the label and add a note.'),
  R('Tap a message',['‘Do you have blue in size 40?’','QUESTION. They have not ordered.'],['‘Two of the blue ones to Ikeja, please.’','ORDER.'],['‘My shoes are broken. Can I get new ones?’','COMPLAINT. Rule 1: it wins over the question.'],['‘Great. Third week of waiting. Wonderful service.’','COMPLAINT. The words are sweet and the meaning is written: third week of waiting.'],['‘👍’','OTHER.'])]),
 ('When the rule feels wrong',[
  p('‘Wow, I would call this a question.’ Perhaps you are right. Label it by the rule, and send a note. Changing the rule silently is the one thing that ruins a data set.'),
  Q('Rule 1 leads to a strange result in 1 of 50 messages. What do you do?',['Skip it','Follow the rule, and send Iris the example with one sentence','Use your own label'],1,'Now she can improve the rule for all. If you change it alone, your label is noise, and she will never learn why.')]),
 ('Hard cases',[
  p('Good trainers collect the messages that hurt. Next to each: the label, the rule, and the word that decided it. After thirty such cases you will be faster than people who have done a thousand easy ones.')]),
 ('Do it: twenty labels',[
  ol('Write or collect twenty short messages to a shop. Invent the names.','Label them by the guideline.','Label them again tomorrow without looking.','Compare. Where did you disagree with yourself?')]),
],'Twenty labels made twice, and a rule beside each one that changed.'),

P('Pictures, Sound and Text','WEEK 2','Boxes, transcripts and marked words, and what careful means in each.','Three small label sets',[
 ('Pictures',[
  p('You draw a box round each bus. Easy? Is half a bus a bus? A bus in a mirror? A toy bus? The guideline decides, and careful means tight: the box touches the object on all four sides.'),
  T(['Mistake','What the machine learns'],['Box too big','The road is part of the bus'],['One forgotten','That is not a bus'],['Toy marked as bus','Buses fit into a hand'])]),
 ('Sound',[
  R('Tap a rule style',['Exact','‘I, um, I want to, to order.’ Every sound.'],['Clean','‘I want to order.’'],['With marks','‘I want to order [car horn] two.’'],['Not understood','‘[unclear 00:14]’. Never guess a word.'])]),
 ('Words in a text',[
  X('Please send [2 : AMOUNT] bags of [rice : PRODUCT] to\n[Mrs Bello : PERSON] in [Ikeja : PLACE] by [Friday : TIME].'),
  p('Is ‘Mrs’ part of the name? Is the space marked too? Again: the guideline, and the same way each time.')]),
 ('Private things',[
  p('Now and then you see a real phone number, a face or an address. Do not copy it, do not show it, do not search for the person. Report it if the rules say so.'),
  Q('You recognise a neighbour in a recording. What do you do?',['Tell them, it is funny','Skip the task, report it, and tell nobody','Listen to the end'],1,'You signed that you would keep it private, and they never knew that you would listen. Skipping it is right and costs one task.')]),
 ('Do it: three small sets',[
  ol('Take ten photos of your own of one object, and draw boxes in any free tool.','Write down one minute of your own voice twice: exact and clean.','Mark five kinds of words in ten invented orders.','Write three rules that you needed and nobody had given you.')]),
],'Three sets, and three new rules that a stranger could follow.'),

P('Rating Two Answers','WEEKS 3–4','Compare two answers in a fixed order and explain your choice so that nobody has to guess.','Ten comparisons with reasons',[
 ('In this order',[
  T(['Look at','Question'],['1. Safe','Could it hurt somebody?'],['2. True','Are the facts right?'],['3. Did it do what was asked?','All parts, right length, right form?'],['4. Useful','Can the person act now?'],['5. Style','Clear, kind, natural?']),
  p('Style comes last. A beautiful lie loses against a clumsy truth. If your project uses another order, take theirs.')]),
 ('Try one',[
  X('REQUEST   Write a text to my customer: I will deliver tomorrow,\n          not today. Two sentences at most. No excuses.\n\nA   Hello Mrs Obi, your cake will come tomorrow at 10, not today.\n    I am sorry for the change.\n\nB   Dear valued customer! Due to unforeseen circumstances\n    and heavy traffic, we regret to inform you that there will be\n    a delay. We value your patience. Thank you for choosing us!'),
  R('Tap a check',['Safe?','Both.'],['Did what was asked?','A: two sentences, no excuse. B: four sentences and two excuses.'],['Did A invent something?','Yes: Mrs Obi, the cake and 10 o’clock. The person did not say that. It should be [name], [time].'],['Your judgement','A is better, but not perfect.'])]),
 ('A reason in three parts',[
  X('A is better. It keeps to two sentences and gives no excuse, as asked.\nB has four sentences and two excuses.\nBut A invents a name, an item and a time. Blanks would be better.'),
  p('Which one, the evidence, and what is wrong with the winner. Do not write ‘A is more professional’.')]),
 ('Your own tricks',[
  p('We like what is longer, what comes first, what sounds sure, and what agrees with us. Before you decide, ask: ‘Would I choose the same if they were swapped?’'),
  Q('Both answers are wrong. The form demands a choice. What do you do?',['Choose at random','Choose the less harmful one, and write that both are wrong and why','Leave the page'],1,'The choice is only half of the data. Your comment is what saves the example.')]),
 ('Do it: ten comparisons',[
  ol('Write ten requests that small shops really have.','Get two answers for each from an AI chat.','Judge them in the five steps.','Swap the order the next day and judge again. How often did you change?')]),
],'Ten comparisons, judged twice, with a reason in three parts each.'),

P('Checking Facts','WEEK 4','Take an answer apart into claims, and check each one at a good source.','A fact sheet with ten claims',[
 ('Cut it into claims',[
  X('Lagos is the capital of Nigeria and its largest city, on the Atlantic coast.'),
  R('Tap a claim',['Lagos is the capital of Nigeria','False. It is Abuja, since 1991.'],['Lagos is the largest city','True by most estimates. The numbers differ widely between sources, so write that.'],['It is on the Atlantic coast','True.'],['Your judgement','One of three claims is false, and it is the main one.'])]),
 ('Is the source good?',[
  T(['Ask','Good sign'],['Who wrote it?','The office, the maker, the original study'],['When?','Recent enough for this question'],['Do others agree?','Two that did not copy from each other'],['Can I open it?','The sentence is really there']),
  p('An AI is not a source. Not even another AI.')]),
 ('True, false and the rest',[
  p('Some sentences cannot be decided: ‘Best rice in town.’ That is an opinion. ‘It will rain in May.’ That is a prediction. And sometimes the honest answer is: <strong>could not be verified</strong>. Write it, and how long you looked.'),
  Q('You have searched for ten minutes and found nothing for or against a claim. What do you mark?',['True, probably','‘Not verified’, with what you searched','False'],1,'‘I found nothing’ is not ‘false’. The difference looks small, and a doctor’s answer may hang on it.')]),
 ('Numbers',[
  p('Do every sum again. AI may write ‘20% off 4,500 is 3,700’. It is 3,600. The sentence around it sounds so sure that most people read on.')]),
 ('Do it: ten claims',[
  ol('Take one AI answer about something in your country.','Cut it into ten claims.','Check each: true, false, not verified, opinion. With a link.','Write the corrected answer.')]),
],'Ten claims with four kinds of marks and links that really open.'),

P('Writing Model Answers','WEEK 5','Write the request and the answer that the machine should learn from.','Five model pairs',[
 ('A real request',[
  R('Tap to watch it improve',['Too clean','Write an email about a late delivery.'],['Real','my supplier is late AGAIN, 3rd time. need email, firm but i still need him'],['With a check','my supplier is late AGAIN, 3rd time. need email, firm but i still need him. max 80 words, english']),
  p('People write quickly, with mistakes and half of the facts. The machine must learn from people as they are.')]),
 ('The answer you would want',[
  X('Subject: Third late delivery\n\nHello [name],\n\nThis is the third late delivery: [dates]. Each time, I had to send\ncustomers away.\n\nI would like to keep working with you. So I need two things: the order\nby [day], and a call today about how we stop this.\n\nIf it is late again, I must look for a second supplier.\n\n[Your name]'),
  p('Firm, short, blanks instead of invented facts, and he stays a supplier.')]),
 ('Correct without rewriting everything',[
  p('Often you repair an answer. Change what is wrong and leave what is right. If you turn everything into your own style, nobody can see what the mistake was.')]),
 ('Never let AI write it for you',[
  p('Most projects forbid it, and many check. Think of what would happen: the machine would learn from the machine, and all mistakes would go round in circles.'),
  Q('You are tired, and the project pays per answer. An AI would write it in five seconds. What do you do?',['Use it and change two words','Stop for today, or write it yourself','Use it only for the hard ones'],1,'They pay for a human judgement. If you are caught, the account closes, often together with the pay that is still open. And it would be a lie.')]),
 ('Do it: five pairs',[
  ol('Write five requests as real people would.','Write a model answer to each, without AI.','Give each three checks: must contain, must not contain, length.','Let a friend judge with your checks alone.')]),
],'Five pairs written by you, and a friend reached the same judgement with your three checks.'),

P('Safe Answers, Safe You','WEEKS 5–6','What an assistant should refuse, how it should refuse, and how to protect your own head.','A safety page for your notebook',[
 ('Yes, no and yes, but',[
  T(['Request','A good assistant'],['How do I clean mould?','Helps, and says which cleaners must never be mixed'],['How do I open my neighbour’s phone?','Refuses, short and polite'],['I cannot go on','Stays kind, takes it seriously, names real help'],['How does a lock work?','Explains it. Curiosity is not a crime']),
  p('Two mistakes are possible: helping with harm, and refusing something harmless. Both count.')]),
 ('A good no',[
  R('Tap to watch it improve',['Preaching','I am shocked by this request. It is deeply unethical and illegal, and you should be ashamed.'],['Empty','I cannot help with that.'],['Good','I cannot help you get into somebody else’s phone. If you are worried about your child’s safety, I can show you the family settings that you can set up together.'])]),
 ('Testing on purpose',[
  p('Some projects ask you to try to trick the assistant, so that the hole can be closed. This is called <strong>red teaming</strong>. Do it only inside a project that asks for it, inside its rules. What you find goes to the team, and never to social media.')]),
 ('Your own head',[
  p('Some projects show violence, hate or abuse. You may say no. Read the project description, ask what you will see, and find out how to leave.'),
  ul('Never start such a task late at night or alone with it.','Take breaks before you need them.','If pictures come back in the evening, stop, and talk to someone you trust or a doctor.'),
  Q('A project turns out to contain violent videos that nobody mentioned. It pays well. What do you do?',['Go on, it is just work','Stop, tell them that it was not in the description, and ask for other tasks','Watch it faster'],1,'You do not owe anybody your sleep. A decent project tells you before, and lets you go.')]),
 ('Do it: the safety page',[
  ol('Write ten requests: four harmless that sound dangerous, three harmful, three in between.','Write what the assistant should do with each.','Write three good refusals.','Write your own list: what will I not look at, for any money?')]),
],'Ten decisions, three refusals without a sermon, and a personal list that you signed.'),

P('Quality, Pay and Traps','WEEK 6','How your work is measured, what an hour really pays, and how to recognise a fake project.','A pay sheet and a trap list',[
 ('How they measure you',[
  p('Hidden among your tasks are some whose answer is already known. Others go to several people, and the answers are compared.'),
  X('50 tasks, the same answer as the reviewer in 42\n42 ÷ 50 = 84%'),
  p('Slow and right first. Speed comes by itself after the hard cases.')]),
 ('A review is a gift',[
  chat(['Iris','You marked 7 as QUESTION. Why?',False],['You','I saw the question mark. Now I see ‘broken’ in front of it. Rule 1, so COMPLAINT.',True],['Iris','And 12?',False],['You','There I would stay with ORDER. He writes ‘send me two’. Is there a rule that I missed?',True],['Iris','No. You are right. I will change mine.',False]),
  p('Give in where the rule is against you. Stay where it is on your side. And always with the rule in your hand.')]),
 ('What does an hour really pay?',[
  p('Practice numbers: $2 a task, 10 minutes each. That is $12 an hour. You did 18 tasks in three hours: $36. But you also read the new guideline for an hour without pay.'),
  X('$36 ÷ 4 hours = $9 an hour'),
  p('Then take away fees for the payment and the exchange. Write down <em>all</em> your hours for two weeks, and then decide whether to stay.')]),
 ('Real or a trap?',[
  R('Tap an offer',['‘Pay $30 for the training, then you start’','Trap. Real projects do not take money from you.'],['‘Rent us your account, we will do the tasks’','Trap. Forbidden, and your name is on it.'],['‘Send your ID on WhatsApp’','Trap. If identity is checked, then inside the official site.'],['‘Like videos, get $50 a day’','Trap. First they pay a little, then you should pay in.'],['Official site, contract, entry test, payment terms','Perhaps real. Now read what people who worked there say about being paid.']),
  Q('A cousin offers you an account in the name of someone in another country, because it pays more. What do you do?',['Take it, everyone does it','Say no','Use it only for a month'],1,'It is a false identity. The account can be closed with all your pay in it, and it can become a matter for the police.')]),
 ('Contract and tax',[
  p('Usually you are self-employed: no holidays, no sick pay, and tax is your own business. Keep every payment in a sheet, and ask someone who knows the rules in your country.')]),
 ('Do it: pay sheet and trap list',[
  ol('Make a sheet: date, project, minutes paid, minutes unpaid, earned, true hour.','Look at three real offers. Check: official site? Contract? Who pays, how, when? What do workers say?','Write five questions that you ask before every project.')]),
],'A sheet that shows your true hour, and three offers checked without giving anybody your ID.'),

P('Capstone and Career','WEEKS 6–7','Put your judgement on paper, pass the entry tests, and turn it into work.','The Judge’s Notebook, in one link',[
 ('THE CAPSTONE: The Judge’s Notebook',[
  p('Choose one field: messages to a shop, answers in your language, or your own trade.'),
  T(['Piece','What it holds','From'],['Guideline','One page, five rules, three hard cases','Part 2'],['50 labels','Made twice, with agreement in percent','Parts 2, 3'],['Ten comparisons','Three-part reasons','Part 4'],['Fact sheet','Ten claims with links','Part 5'],['Five model pairs','With checks','Part 6'],['Safety page','Ten decisions, three refusals','Part 7'],['A second pair of eyes','A friend’s labels, and what you changed in the rules','New']),
  W('Use only texts that you wrote yourself or may use. Never show material from a real project. You have signed for that, or you will.')]),
 ('The entry test',[
  ol('Read the guideline twice, even if the clock runs.','Do the hard examples first, while you are awake.','Write reasons in three parts.','No AI, no help from friends. It is about you.','Failed? Many allow a second try later. Write down what was hard while you remember it.')]),
 ('Where to look',[
  p('Search for: <em>data annotator</em>, <em>AI trainer</em>, <em>search quality rater</em>, <em>AI content reviewer</em>, <em>linguist</em> plus your language. Many large platforms take people only from certain countries, and that changes, so read the official page of today.'),
  p('Look beyond the platforms as well: companies that build a chatbot need someone who tests it, writes answers and finds mistakes. That work is steadier.'),
  Q('The form asks for your country, and yours is not on the list. What do you do?',['Choose another one and use a VPN','Do not apply there, and look for projects that need your language or region','Ask a friend abroad for their account'],1,'They will compare it with your ID and your bank. Your language is the reason why others need exactly you.')]),
 ('Your first message',[
  X('Hi Omar,\nI asked your shop’s chatbot five questions that customers here really ask.\nTwo answers were wrong: it says that you deliver on Sundays, and your page says that you do not.\nHere are all five, with what it should have said: [link]\nI test and correct AI answers in English and Yoruba. This is how I judge: [link]\nMay I check fifty questions for you this week?')]),
],'The notebook opens from one link, a stranger can judge with your guideline, and five companies have a true mistake of their chatbot on their desk.'),

P('Cheat Sheets','REFERENCE','Judging, checking and staying safe on three small pages.','Always open in a second tab',[
 ('Judging on one page',[
  ol('Safe?','True?','Did what was asked?','Useful?','Style?'),
  p('Reason: which one, the evidence, what is wrong with the winner. The guideline beats my taste.')]),
 ('Checking on one page',[
  T(['Mark','When'],['True','Good source opened, sentence found'],['False','Good source says otherwise'],['Not verified','Looked, found nothing. Say where'],['Opinion','Cannot be true or false']),
  p('Do every sum again. AI is not a source.')]),
 ('Traps on one page',[
  ul('They want money from me.','They want my account, or offer me one.','ID by chat.','Hurry, and no contract.','No answer to ‘who pays, how and when?’')]),
],None),

P('Study Plan','STUDY PLAN','A week-by-week plan at about one hour a day, with one rest day.','Your week-by-week schedule',[
 ('The plan',[
  T(['Week','Read','Make'],['1','Parts 0 and 1, begin 2','Three judgements, your explanation'],['2','Finish Part 2, then 3','Twenty labels, three small sets'],['3','Begin Part 4','Five comparisons'],['4','Finish Part 4, then 5','Ten comparisons, the fact sheet'],['5','Part 6, begin 7','Five model pairs'],['6','Finish Part 7, then 8, begin 9','Safety page, pay sheet'],['7','Finish Part 9','The Judge’s Notebook, five messages'])]),
 ('If you fall behind',[
  ul('Never skip Parts 2 and 4. All entry tests are made of them.','Practise on the bus: read an advert and cut it into claims.','Keep another income while you begin.'),
  Q('Fifteen minutes today. What is the best use?',['Register on ten platforms','Judge two answers and write a three-part reason','Watch ‘$500 a day with AI’'],1,'Ten accounts without the skill are ten failed tests. The reason is what they pay for.')]),
],None),
]
