from build_course import *
COURSE = dict(folder='legalassistant', slug='legal-assistant', name='Legal Assistant', after='virtual-assistant', weeks='7–9', a='a', role='legal assistant',
 tag='Keep a law office calm and on time', project='the Case File',
 sub='Learn the office side of legal work: careful first calls, privacy, deadlines, tidy files, clean drafts and honest time records. You carry one made-up case from the first ring to the closing letter. It does not make you a lawyer, and it shows you where that line is.',
 blurb='First calls, privacy, the line you never cross, deadlines, documents, time records and checking AI’s work — ending in The Case File, one matter run from first call to closing letter, with full training pages inside.',
 subtitle='The complete legal assistant training — intake, privacy, deadlines, files, drafts, research support and billing. Recommended duration: 7–9 weeks.',
 desc='Support lawyers remotely with intake, deadlines, files and drafts. Free 12-part syllabus, 7–9 weeks, capstone and certificate. Start free for 7 days.',
 tools=['Google Docs and Sheets','Google Calendar','A PDF reader','Zoom or a phone','A practice management tool (free trial, if one is on offer)','Any AI chat tool, with invented details only'])
PARTS = [
P('Start Here','START HERE','What a remote legal assistant does, what only a lawyer may do, and the case you will carry.','Your case folder is open and the line is written down',[
 ('What the job really is',[
  p('A lawyer thinks, advises and argues. Around that is a mountain of calls, dates, papers and messages. A <strong>legal assistant</strong> keeps the mountain in order, so that nothing is late and nothing is lost.'),
  T(['You may','Only the lawyer may'],['Take down the facts','Say what the law means for this person'],['Prepare a draft','Decide what it should say'],['Enter a deadline','Confirm which rule applies'],['Pass on the lawyer’s message','Say whether they will win'])]),
 ('Be honest about the law',[
  p('This course teaches the office side, which is similar in many places. The law itself is different in every country, and often in every state. Many employers want experience in <em>their</em> system, and some job titles, such as paralegal, have rules of their own in some places.'),
  R('Tap an advert',['‘Two years in California litigation’','Not yet. They need someone who knows those courts.'],['‘Intake specialist, training given’','Yes. Calm calls and clean notes.'],['‘Virtual assistant for a law office’','Yes. Calendar, files, messages.'],['‘Draft and file motions alone’','No. That needs training in that system, and a lawyer who checks it.'])]),
 ('One day at work',[
  R('Tap an hour of the day',['9:00','Deadlines for the next 14 days. Two need an answer today.'],['10:00','A new caller. Facts, names, dates. No promises.'],['13:00','Twelve scans arrive. Name them, file them, list what is missing.'],['15:00','A letter from the lawyer’s notes, marked DRAFT.'],['16:45','Write down today’s time while you still remember it.'])]),
 ('Meet Alder Row',[
  p('You work for <strong>Alder Row Law</strong>, a made-up office with one lawyer, Nora Porter. Your case: <strong>Mr Cole</strong> slipped on a wet floor in a shop and hurt his wrist. He is worried, he talks fast, and he wants to know what he will get.')]),
 ('Set up',[
  ol('Make a folder <em>Case File (practice)</em> with six folders: 1 Intake, 2 Letters, 3 Evidence, 4 Drafts, 5 Dates, 6 Time.','Write on the first page: ‘Practice. All names are invented.’','Write the line where you will see it: <em>I collect and prepare. Nora advises.</em>'),
  Q('Mr Cole asks you: ‘Do I have a good case?’ What do you say?',['‘Yes, it sounds good’','‘That is a question for Ms Porter. I will write it down, so that she answers it’','‘Probably not’'],1,'He might act on your sentence, wait too long or refuse an offer. In many places it is also against the law to advise without a licence.')]),
],'Six folders, one invented case, and one sentence that tells you when to stop talking.'),

P('How a Law Office Works','WEEK 1','The kinds of work, the life of a case, and the words you will hear on day one.','A map of one case',[
 ('Two big worlds',[
  T(['Kind','For example','You help with'],['Disputes','An accident, unpaid money, a dismissal','Dates, evidence, letters'],['Agreements','A house, a company, a will','Forms, signatures, versions']),
  p('An office usually does a few things: family, property, immigration, injury, business. Learn the words of that one field first.')]),
 ('The life of a dispute',[
  R('Tap a step',['1. First call','Facts, names, dates. Is there a conflict?'],['2. Agreement','The client signs what the lawyer will do, and what it costs.'],['3. Letters','Both sides write. Many cases end here.'],['4. Claim','Papers go to the court. Now the clock is strict.'],['5. Evidence','Both sides show documents and name witnesses.'],['6. Settlement or hearing','They agree, or a judge decides.'],['7. Closing','Final letter, final bill, file kept for the time the rules require.'])]),
 ('Words of day one',[
  T(['Word','Plain meaning'],['Matter','One case or job for a client'],['Party','A person or company in the case'],['Plaintiff or claimant','The one who brings the claim'],['Defendant','The one it is against'],['Statute of limitations','The last day on which a claim may be started'],['Affidavit','A written statement that someone swears is true'],['Retainer','Often: money paid at the start, or the agreement itself. Ask which'],['Without prejudice','In some countries: said to reach an agreement, not to be used in court'])]),
 ('Who is who',[
  p('Nora signs and advises. The court office takes papers. The other side has a lawyer too. When the other side has one, Nora’s office speaks to that lawyer, and not to the person.'),
  Q('The shop’s manager rings: ‘Let us settle this between us.’ The shop has a lawyer. What do you do?',['Ask how much they offer','Say politely that you cannot discuss it, and tell Nora at once','Put them through to Mr Cole'],1,'Lawyers have strict rules on speaking to a person who has a lawyer. One friendly chat could become Nora’s problem.')]),
 ('Do it: the map',[
  ol('Draw the seven steps for Mr Cole.','Write under each: which paper, from whom, by when.','Mark where you wait for somebody else.','Choose ten words from this part and explain them to a friend without legal words.')]),
],'A map with seven steps, and a friend understood your ten words.'),

P('Privacy and the Line','WEEK 2','What confidential means, conflicts of interest, and how to say no to a worried person.','A one-page rule sheet',[
 ('Everything stays inside',[
  p('That Mr Cole called at all is already confidential. Not only the wrist.'),
  ul('No names in the family chat, in the bus or on a screen that others see.','No case details in your portfolio. Ever.','A locked screen, two-step login, a private room for calls.','No private email or personal cloud for client papers.')]),
 ('Is it really him?',[
  R('Tap a call',['‘I am his wife. What did the doctor write?’','‘I cannot say whether somebody is a client here. Ask him to call us, please.’'],['‘This is Mr Cole, I have a new number’','Ring the number in the file, and check.'],['‘Nora here, send me the file to this new address, quickly’','Ring Nora on her known number. Hurry plus something new is the oldest trick.'],['‘Our bank details have changed’','Stop. Nobody pays until Nora has rung the known number.'])]),
 ('Conflict of interest',[
  p('Nora cannot help Mr Cole against the shop if the shop is already her client. So names come first, and the story later.'),
  X('CONFLICT CHECK\nCaller:        Daniel Cole\nOther side:    Corner Fresh (shop), owner Ms Hall\nOthers named:  Dr Reyes, witness T. Brown\nSearched in:   client list, old matters\nResult:        no match → to Nora for her decision'),
  Q('You find ‘Hall’ in the list of old clients. What now?',['Ignore it, a common name','Take no more details, and give it to Nora','Tell the caller who the old client was'],1,'It may be another Hall. Nora decides that. If you tell the caller, you break the promise to the old client.')]),
 ('Saying no with warmth',[
  chat(['Mr Cole','Just tell me. Will I win?',False],['You','I understand that you want to know. I am not a lawyer, and a guess from me could hurt you.',True],['Mr Cole','Then who can tell me?',False],['You','Ms Porter. She is free on Thursday at 10. I have written your question at the top, so it comes first.',True]),
  p('A no, a reason, and a door.')]),
 ('Do it: the rule sheet',[
  ol('Write five sentences for five dangerous questions: Will I win? What should I sign? How much will I get? May I wait? What would you do?','Say them aloud until they sound kind.','Add the conflict check form and the call-back rule.')]),
],'Five sentences that end with a door, a conflict form, and a rule for new bank details.'),

P('The First Call','WEEKS 2–3','Take a full story from an upset person, in the right order, and leave nothing important out.','Three intake notes',[
 ('The order that works',[
  ol('Who you are, and that you are not a lawyer.','Names, for the conflict check.','What happened: when, where, who, what.','What papers or pictures exist?','Is there a date coming? A letter, a hearing, a deadline?','What happens next, and when.'),
  W('Ask about dates in every first call. A person may have a letter in a drawer that runs out tomorrow. If it is near, Nora hears it today, and not on Thursday.')]),
 ('Pull the story apart',[
  R('Tap to watch the note improve',['What he said','I was in this shop, terrible place, and I fell, and nobody helped, and my hand, I cannot work!'],['Facts','2 March, about 17:30. Corner Fresh. Wet floor near the fridges. Fell on the right wrist.'],['With source','He says he saw no sign. Witness: T. Brown, a customer (he has the number).'],['With gaps','Not yet known: was there a sign? Is there a camera? Doctor’s letter: he will send it by Friday.'])]),
 ('‘He says’ is not ‘it was’',[
  p('Write what the client reports as a report. You were not there.'),
  T(['Do not write','Write'],['The shop left the floor wet','Mr Cole says that the floor was wet'],['He is obviously lying','Told us 17:30 today, 18:30 in his email. To clarify'],['Severe injury','‘I cannot hold a cup.’ Letter from the doctor to follow'])]),
 ('When someone cries or shouts',[
  chat(['Mr Cole','Nobody cares! I lost two weeks of pay!',False],['You','Two weeks without pay is hard. I am writing that down now. Take a moment.',True],['Mr Cole','Sorry.',False],['You','No need. When you are ready: what did you do right after the fall?',True]),
  Q('Someone tells you on the phone that they are in danger at home right now. What comes first?',['The conflict check','Their safety: the emergency number and the office’s emergency rule, and Nora immediately','An appointment on Thursday'],1,'Forms can wait. Ask on your first day in any office what its rule for danger is.')]),
 ('Do it: three calls',[
  ol('Give three friends a role: Mr Cole, a tenant with a letter, and an angry seller.','Hold each call in 15 minutes.','Write the note in half a page: facts, source, papers, dates, gaps.','Read it to your friend. What is missing?')]),
],'Three notes of half a page. The nearest date is on the first line of each.'),

P('Dates and Deadlines','WEEKS 3–4','How deadlines are counted, checked twice and never forgotten.','A deadline calendar with alarms',[
 ('One missed day can end a case',[
  p('If a paper is due on the 23rd and arrives on the 24th, a client can lose a right for ever. For this reason every date is counted by one person and checked by another.'),
  p('<strong>You count. Nora confirms the rule and the date.</strong> Never the other way round, and never alone.')]),
 ('Counting',[
  p('Here is a <strong>practice rule</strong>, made up for this course: ‘Answer within 21 days. The day of delivery does not count. If the last day is a Saturday, Sunday or holiday, the next working day counts.’'),
  T(['Delivered','Days','Last day'],['Tuesday 2 March 2027','21','Tuesday 23 March'],['Friday 5 March 2027','15','Saturday 20 March → Monday 22 March']),
  p('Real rules differ: some count working days only, some add days for post. Look at the rule each time, and write down which one you used.'),
  Q('A letter came on Friday 5 March, 15 days. You enter Saturday 20 March, and the court is closed. What is the danger if the rule moves the date in the other direction?',['None','You could be late. So Nora confirms the rule, and the work is finished days before','The court will wait'],1,'Some rules move the date forward and some do not move it at all. With a buffer you never need to find out the hard way.')]),
 ('Four alarms',[
  X('DUE    Tue 23 March   Answer to the practice letter\n14 days before   9 March   Do we have everything?\n 7 days before  16 March   Draft to Nora\n 3 days before  20 March   Saturday! → Friday 19 March\n 1 day before   22 March   Sent? Proof saved?'),
  p('Put the alarm in two people’s calendars. One phone can be off.')]),
 ('Finished means proven',[
  R('Tap a sentence',['‘I sent it’','When? How? Did it arrive?'],['‘I uploaded it on Monday, 14:05’','Better. Where is the receipt?'],['‘Accepted 14:07, receipt in 5 Dates, Nora informed’','Now it is finished.'])]),
 ('Do it: the calendar',[
  ol('Enter five invented letters with their delivery days and rules.','Count by hand, then check with a formula in Sheets.','Set the four alarms. Move weekends to the Friday before.','Add a column: ‘Counted by, confirmed by’.')]),
],'Five dates counted twice, four alarms each, and a column that shows who confirmed them.'),

P('Files and Evidence','WEEKS 4–5','Names, versions, lists and scans, so that anyone finds any paper in ten seconds.','A tidy file with an index',[
 ('Names that sort themselves',[
  X('2027-03-02_photo_wet-floor_01.jpg\n2027-03-04_letter_Dr-Reyes_to_Cole.pdf\n2027-03-05_letter_Corner-Fresh_to_Porter.pdf'),
  p('Year, month, day, what, from whom. Then the computer sorts by time. ‘scan(3) final NEW.pdf’ helps nobody.')]),
 ('Never touch the original',[
  p('Keep what the client sent exactly as it came. Work on copies. Do not crop, brighten or rename it before it is saved in its first form, because later somebody may ask when a photo was made.'),
  Q('Mr Cole asks: ‘Can you cut my friend out of the photo? It looks better.’ What do you do?',['Cut the friend out','Leave the original alone, and tell Nora about his request','Delete the photo'],1,'A changed picture can destroy the trust in all his evidence, and changing evidence can be a crime. The friend may even be a witness.')]),
 ('The index',[
  T(['No.','Date','What','From','Missing?'],['1','2 March','Photo, wet floor','Cole',''],['2','4 March','Doctor’s letter','Dr Reyes','Page 2'],['3','','Pay slips, Feb and March','Cole','Asked on 8 March']),
  p('The last column is the most important one. It tells Nora what she does not have.')]),
 ('Asking for papers',[
  R('Tap to watch it improve',['Before','Please send all relevant documents as soon as possible.'],['Clear','Please send me two things:\n1. your pay slips for February and March\n2. page 2 of Dr Reyes’ letter'],['Easy','Please send me two things by Friday:\n1. your pay slips for February and March\n2. page 2 of Dr Reyes’ letter\n\nA clear photo with all four corners is fine. Use our upload link, not normal email.'])]),
 ('Do it: the file',[
  ol('Make twelve invented papers for Mr Cole (one line each is enough).','Name them by the rule.','Write the index, with two gaps.','Ask a friend to find ‘the letter from the shop’. Count the seconds.')]),
],'Twelve papers, an index, and a friend who found any of them within ten seconds.'),

P('Letters and Drafts','WEEKS 5–6','Clear letters from short notes, careful versions, and a last check that catches the wrong name.','Three drafts ready for the lawyer',[
 ('From notes to a letter',[
  R('Tap the steps',['Nora’s note','cole – shop – need cctv 2/3 around 5.30 – keep it! – 7 days'],['The bones','To whom: Corner Fresh, Ms Hall (no lawyer yet)\nWhat: keep and send the camera recording\nWhich: 2 March 2027, 17:00 to 18:00\nBy: 7 days'],['The draft','DRAFT for N. Porter\n\nDear Ms Hall,\n\nWe write for Mr Daniel Cole, who fell in your shop on 2 March 2027 at about 17:30.\n\nPlease keep all camera recordings of that day from 17:00 to 18:00, and send us a copy by 12 March 2027.\n\n[N. Porter to check and sign]'])]),
 ('Plain is stronger',[
  T(['Instead of','Write'],['Pursuant to our telephone conversation','As we said on the phone'],['At your earliest convenience','By Friday 12 March'],['The aforementioned premises','The shop']),
  p('But do not ‘improve’ legal terms or a fixed sentence in a contract. One changed word can change who pays. Ask first.')]),
 ('Versions',[
  X('Cole_letter-to-shop_v1_draft\nCole_letter-to-shop_v2_NP-changes\nCole_letter-to-shop_v3_signed_2027-03-05'),
  p('Use tracked changes, so that Nora sees each one. Before a file leaves the office, accept them and remove the comments. ‘Client seems nervous’ must not travel with it.')]),
 ('The last look',[
  ol('Right person, right spelling, right address?','Every date and amount compared with the source?','Is an old client’s name still in it, from the last letter?','All attachments there, and only those?','‘He’ and ‘she’ correct?'),
  Q('Nora is on a plane. The letter is due today and she has not signed. What do you do?',['Sign for her','Ring the person she named for this, and send nothing without a lawyer’s yes','Send it without a signature'],1,'You had an alarm three days ago for this reason. Never sign for a lawyer. Ask on your first day who decides when she cannot.')]),
 ('Do it: three drafts',[
  ol('Write the letter to the shop.','Write to Mr Cole: what happened this week, what we need, what is next.','Write a short thank-you to the witness that says nothing about the case itself.','Do the last look on paper, the next morning.')]),
],'Three drafts marked DRAFT, and you found at least one mistake of your own the next morning.'),

P('Research Support and AI','WEEK 7','Find and check sources for a lawyer, and use AI without inventing a judge.','A research note in which every line can be checked',[
 ('What is asked of you?',[
  p('Not ‘what is the law?’, but: ‘Find the official text, its date and the page.’ Nora decides what it means.'),
  T(['Good source','Careful'],['The official site of the court or parliament','A blog from 2014'],['The law itself, with its date','A summary without a source'],['The court’s own form','A form from a template shop'])]),
 ('AI invents beautifully',[
  p('AI tools have invented court cases, with names, dates and judges. Lawyers in several countries have been fined because they handed them in. It sounds perfect. That is the problem.'),
  R('Tap a check',['Does the case exist?','Search it in the official collection. Not with a second AI.'],['Does it say that?','Open it, and read the paragraph.'],['Is it still valid?','Laws change, and higher courts overrule. Nora decides, and you show her the date.'],['May I paste this?','Not a client’s facts, unless Nora’s office has approved the tool for exactly that.'])]),
 ('Fine and not fine',[
  T(['Fine','Not fine'],['Explain a word in plain English','Ask it whether Mr Cole will win'],['Suggest a clearer sentence for an invented letter','Paste his doctor’s letter'],['Make a checklist that I then check','Hand in a source that I have not opened']),
  Q('AI gave you five cases. Four exist. What do you send to Nora?',['All five, she will notice','The four that you have opened, and a note that AI invented the fifth','Nothing'],1,'If you also tell her that the tool invented one, she reads the other four with the right eyes.')]),
 ('Do it: the note',[
  X('QUESTION   How long must shops keep camera recordings here?\nSOURCE     official site, title, link\nDATE       opened on..., version of...\nTEXT       the exact words, in quotation marks\nOPEN       what I could not find'),
  p('Choose a small everyday question for the place where you live, and answer it with two official sources. Write ‘not legal advice’ on top.')]),
],'One note, two official sources, exact words and an honest list of what is open.'),

P('Time, Bills and Tools','WEEK 8','Write down time truthfully, keep client money apart, and work in the tools of a law office.','A week of time records',[
 ('The tenth of an hour',[
  p('Many offices count in units of six minutes: 0.1 hours. A 14-minute call is 2.33 units. If the office rounds up, that is 3 units, 0.3 hours. At a practice price of $80 an hour:'),
  X('0.3 × $80 = $24'),
  p('Rounding is a rule of the office and of the agreement with the client. Ask for it, and do not invent it.')]),
 ('A line that a client understands',[
  R('Tap to watch it improve',['Before','Work on file, 1.0'],['Better','Phone call and letter, 1.0'],['Good','Call with Mr Cole about the missing pay slips (0.3). Draft of letter to shop about camera recording (0.7).'])]),
 ('Truth in small numbers',[
  Q('You needed two hours for a letter, because you had to look up how. What do you write down?',['Two hours, and say nothing','Two hours, with a note to Nora that part of it was learning. She decides what the client pays','Half an hour, to look fast'],1,'Hiding it in either direction makes the numbers false. Bills with invented time have ended careers in law offices.')]),
 ('Client money',[
  p('Money that belongs to the client usually has its own account, and strict rules. You may record what came in. You never move it, borrow it, or mix it with the office’s money. If a number does not fit, tell Nora the same day.')]),
 ('Tools you will meet',[
  T(['Tool','For'],['Clio, MyCase, PracticePanther','Cases, dates, time and bills in one place'],['DocuSign, Adobe Sign','Signatures'],['Court portals','Handing in papers, where you are allowed to'],['Westlaw, LexisNexis','Paid legal research']),
  p('You do not need to own them. Learn one through a trial or its free lessons, and say honestly that you know it from practice.')]),
 ('Do it: a week of time',[
  ol('Record five days of this course as if it were client work.','Units of 0.1, one clear sentence each.','Add up by matter. Calculate with $80.','Underline each line that a client would question.')]),
],'Five days of true time records, and no line that says ‘work on file’.'),

P('Capstone and Career','WEEKS 8–9','Run one case from first call to closing letter, and show offices how careful you are.','The Case File, in one link',[
 ('THE CAPSTONE: The Case File',[
  p('Use Mr Cole, or invent a tenant, a buyer or a small company. Every person must be invented.'),
  T(['Piece','What it holds','From'],['Rule sheet','The line, conflict form, call-back rule','Part 2'],['Intake note','Half a page, dates on top','Part 3'],['Calendar','Five dates, four alarms','Part 4'],['File and index','Twelve papers, two gaps','Part 5'],['Drafts','Three letters, versions','Part 6'],['Research note','Two official sources','Part 7'],['Time records','One week','Part 8'],['Closing letter','What was done, what happens to the file','New']),
  W('Write on page one: ‘Training file. Invented people. No legal advice.’')]),
 ('Which jobs fit now?',[
  p('Search for: <em>legal intake specialist</em>, <em>legal virtual assistant</em>, <em>law firm receptionist (remote)</em>, <em>legal secretary</em>, <em>case manager assistant</em>. Read what the advert says about country, state, licence and time zone.'),
  p('Your own country is a market too. A local office where you know the language and the courts is a strong first step.'),
  Q('The form asks: ‘Are you a certified paralegal?’ You have finished this course. What do you answer?',['Yes','No, and I have a practice case file that shows my intake, dates and drafts','Leave it empty'],1,'A law office checks. Honest and careful is exactly what it is looking for, so your answer is already part of the test.')]),
 ('Questions for them',[
  ul('Which lawyer checks my work, and how?','What may I say to clients, and what not?','Which deadlines would be mine to count, and who confirms?','What is your rule if someone is in danger?'),
  p('If an office wants you to advise clients yourself, or to sign for the lawyer, leave.')]),
 ('Your first message',[
  X('Dear Ms Grant,\nYour site says ‘call us any time’. I rang on Sunday and reached a full mailbox. Someone with a letter due on Monday would ring the next office.\nI take first calls calmly: names first, dates on top, no advice. This is a sample with an invented client: [link]\nI could answer your weekend calls from 9 to 5, your time. May I show you how, for ten minutes on Tuesday?')]),
],'The Case File opens from one link, nobody in it is real, and five offices have received a message about something you noticed.'),

P('Cheat Sheets','REFERENCE','The line, the call and the clock on three small pages.','Always open in a second tab',[
 ('The line on one page',[
  T(['They ask','You say'],['Will I win?','Ms Porter answers that. I put it first on her list.'],['Should I sign?','Please sign nothing before she has seen it. I will ask her today.'],['How much will I get?','I do not know, and a guess would not help you.'],['May I wait?','Tell me the date on the letter. I will give it to her now.'])]),
 ('The call on one page',[
  ol('I am not a lawyer.','Names, then conflict check.','When, where, who, what.','Papers and pictures.','Is there a date?','Next step, and when.')]),
 ('The clock on one page',[
  ul('You count, the lawyer confirms.','Write down the rule.','Alarms: 14, 7, 3, 1.','Two calendars.','Finished = receipt saved.')]),
],None),

P('Study Plan','STUDY PLAN','A week-by-week plan at about one hour a day, with one rest day.','Your week-by-week schedule',[
 ('The plan',[
  T(['Week','Read','Make'],['1','Parts 0 and 1','Folders, the map'],['2','Part 2, begin 3','The rule sheet'],['3','Finish Part 3, begin 4','Three intake notes'],['4','Finish Part 4, begin 5','The calendar'],['5','Finish Part 5, begin 6','File and index'],['6','Finish Part 6','Three drafts'],['7','Part 7','The research note'],['8','Part 8, begin 9','Time records'],['9','Finish Part 9','The Case File, five messages'])]),
 ('If you fall behind',[
  ul('Never skip Parts 2 and 4. The line and the clock are the job.','Practise on your own life: file your own papers by the rule.','Read one real official page a week, slowly.'),
  Q('Fifteen minutes today. What is the best use?',['Watch a courtroom series','Count three deadlines by hand and check them','Look for a nicer folder colour'],1,'In the series nobody ever counts days. In the office somebody does it every morning, and it could be you.')]),
],None),
]
