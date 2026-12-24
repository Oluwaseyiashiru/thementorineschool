from build_course import *
COURSE = dict(folder='medicalva', slug='medical-virtual-assistant', name='Medical Virtual Assistant', after='customer-support', weeks='6–8', a='a', role='medical virtual assistant',
 tag='Be the calm voice of a busy clinic', project='the Clinic Desk',
 sub='Learn to run the front desk of a clinic from anywhere: calls, bookings, forms, insurance questions and records, with privacy built into every step. You practise on a made-up clinic with made-up patients. You need care and accuracy, and no medical degree.',
 blurb='Patient privacy, medical words, phone calls, scheduling, intake, insurance checks, records and refills, all from a remote desk — ending in The Clinic Desk, a complete front-office kit, with full training pages inside.',
 subtitle='The complete medical virtual assistant training — privacy, medical terms, calls, scheduling, intake, insurance and records. Recommended duration: 6–8 weeks.',
 desc='Answer patients, book visits, check insurance and protect records from a remote desk. Free 12-part syllabus, 6–8 weeks, capstone and certificate. Start free for 7 days.',
 tools=['Google Calendar','Google Sheets','Google Docs','Zoom or a phone','A quiet room','A headset','A password manager'])
PARTS = [
P('Start Here','START HERE','What a medical assistant does from a distance, what you must never do, and the practice clinic you will run.','Your desk is ready and you know your limits',[
 ('What the job really is',[
  p('A doctor should look at patients, and not at a ringing phone. A <strong>medical virtual assistant</strong> does the office work from a distance: answers calls, books visits, collects forms, checks insurance and keeps records tidy.'),
  T(['You may','You never'],['Book, move and confirm visits','Say what an illness might be'],['Pass on exactly what a patient said','Say whether to take a medicine'],['Explain how to prepare, from the clinic’s own sheet','Tell someone ‘it is nothing serious’'],['Call for help by the clinic’s emergency steps','Decide alone that it can wait'])]),
 ('One day at the desk',[
  R('Tap an hour of the clinic’s day',['8:00','Read the overnight messages. Anything urgent goes to the nurse at once.'],['9:00','The phones open. Everyone rang at the same time.'],['11:00','Check insurance for the people who come tomorrow.'],['14:00','Call two people who missed their visit. Offer a new time, without blame.'],['16:30','Hand over: who is waiting, for what, and since when.'])]),
 ('Meet Maple Row Clinic',[
  p('You will practise at <strong>Maple Row</strong>, a made-up family clinic in Dallas, in the United States. Dr Allen sees the patients. Nurse Kim decides what is urgent. You run the desk.'),
  p('Every patient in this course is invented. <strong>Never practise with real people’s details</strong>, not even your own family’s.')]),
 ('Set up a private desk',[
  ol('Choose a room with a door. Others must not hear or see.','Turn your screen away from the window and the family.','Lock the computer each time you stand up. On Windows press Win + L. On a Mac press Control + Command + Q.','Install a password manager and switch on two-step login for your email.','Test your headset. Record one minute and listen.'),
  Q('Your brother walks in during a patient call and reads the screen. What do you do?',['Nothing, he will forget','Lock the screen, finish the call privately, and tell the clinic what happened','Ask him to keep the secret'],1,'It may count as a privacy problem, and the clinic decides that, not you. Reporting a small thing early protects everyone.')]),
],'You have a private place to work, and you can list four things that you never say to a patient.'),

P('How a Clinic Works','WEEK 1','Who does what, what happens around one visit, and how your hours match theirs.','A map of one visit from call to payment',[
 ('The people',[
  T(['Person','Decides about'],['Doctor','Diagnosis and treatment'],['Nurse','What is urgent, and care instructions'],['Practice manager','Rules, hours, staff'],['Biller','Claims and payments'],['You','That everyone has what they need, on time']),
  p('Before you answer a question, ask yourself: <strong>whose question is this?</strong>')]),
 ('One visit, start to end',[
  ol('The patient calls.','You book the time and check who they are.','Forms go out and come back.','Insurance is checked.','Reminder.','The visit.','Notes, prescriptions and referrals.','The claim goes to the insurer.','The bill goes to the patient.'),
  Q('A patient arrives, and the clinic finds that the insurance ended last month. Which step failed?',['The visit','The insurance check','The bill'],1,'A two-minute check on the day before would have saved an awkward talk at the desk and a bill that nobody wants to pay.')]),
 ('Your hours and theirs',[
  T(['When it is 9:00 in Dallas','Lagos'],['Winter','16:00'],['Summer','15:00']),
  p('US clinics open when your afternoon begins. Ask about evenings, holidays and lunch before you accept the job, and put both time zones in your calendar.')]),
 ('Kinds of clinics',[
  R('Tap a clinic',['Family practice','Many short visits. The phone never stops.'],['Dentist','Long visits and strict preparation. Empty chairs cost a lot.'],['Mental health','Few, regular visits. Words matter very much, and so does silence about who comes.'],['Telehealth','Visits by video. You also help people with the link.'])]),
 ('Do it: draw the visit',[
  ol('Draw the nine steps on one page.','Under each, write who does it and what can go wrong.','Mark the four steps that are yours.','Explain the page to a friend in two minutes.')]),
],'One page with nine steps, names and risks. You can point at the four steps that belong to you.'),

P('Privacy First','WEEKS 1–2','What counts as private, whom you may talk to, and what to do when something goes wrong.','A privacy card beside your screen',[
 ('What is private',[
  p('In the United States the main law is called <strong>HIPAA</strong>. It protects <strong>protected health information</strong>, or PHI: health details that can be linked to a person.'),
  T(['Private','Because'],['‘Mrs Hill comes on Tuesday’','It says that she is a patient'],['A photo of the waiting room','Faces'],['A voicemail with a test result','Anyone may hear it'],['A phone number in your notebook','It is linked to a patient']),
  W('Other countries have their own laws, such as GDPR in Europe and the Data Protection Act in Nigeria. The clinic must train you on its rules before you see a real record. This course is practice, not legal advice.')]),
 ('Only what is needed',[
  p('Look only at what this task needs, and say only what this person needs to hear. The law calls it the <strong>minimum necessary</strong>.'),
  Q('You notice that a famous singer is a patient. You are curious. May you open the record?',['Yes, you have access','No. You open only what your task needs','Yes, if you tell nobody'],1,'Clinics can see who opened which record. People have lost their jobs for one curious click.')]),
 ('Who is on the phone?',[
  p('Check at least two details before you say anything, for example the full name and the date of birth. <strong>Ask. Do not offer.</strong>'),
  chat(['Caller','Hi, I am calling about my wife’s results. Mary Hill.',False],['You','Thank you for calling. I cannot say whether someone is a patient here. If she would like us to talk with you, she can ring us herself, and we will tell her how to give permission.',True]),
  p('You were polite, and you did not even confirm that she is a patient.')]),
 ('Safe tools',[
  ul('Use only the systems that the clinic gave you. Patient details never go into your own email, WhatsApp or notes.','A US clinic normally signs a <strong>business associate agreement</strong> with companies and helpers that handle PHI for it. Ask about it before you start.','No patient details in an AI chat, unless the clinic has approved that tool for this purpose, in writing.','Do not work on patient records from a café.')]),
 ('When something goes wrong',[
  R('Tap a mistake',['Email to the wrong person','Tell the clinic now. Write down what was sent, to whom and when. Do not try to hide or repair it alone.'],['Lost phone with work email','Call the clinic at once, so that they can lock it.'],['You said too much on a call','Tell the manager on the same day, in the exact words.']),
  p('Everybody makes a mistake one day. People lose jobs for hiding one.')]),
 ('Do it: your privacy card',[
  ol('Write five lines that you will read before each shift.','Write your sentence for a caller who is not the patient.','Write the name of the person you tell first.','Let a friend ring you and try to trick you into naming a patient.')]),
],'Your friend tried three stories and learned nothing. Your card is beside the screen.'),

P('Medical Words','WEEKS 2–3','Take long words apart, understand common short forms, and spell what you hear.','A word sheet of 60 words',[
 ('Take the word apart',[
  p('Most medical words are built from small pieces. Learn the pieces, and new words open by themselves.'),
  T(['Piece','Means','Word'],['cardi-','heart','cardiology'],['derm-','skin','dermatitis'],['gastr-','stomach','gastritis'],['neur-','nerve','neurology'],['-itis','inflammation','tonsillitis'],['-ectomy','taking out','appendectomy'],['-ology','the study of','biology'],['hyper- / hypo-','too much / too little','hypertension, hypotension']),
  Q('What is ‘gastroenteritis’? (enter- means intestine)',['Removal of the stomach','Inflammation of the stomach and intestine','A heart test'],1,'gastr + enter + itis. You have never studied it, and you just read it.')]),
 ('Short forms',[
  T(['Short','Long'],['BP','blood pressure'],['Rx','prescription'],['Hx','history'],['Dx','diagnosis'],['f/u','follow-up'],['PRN','when needed'],['BID','twice a day'],['NPO','nothing by mouth']),
  W('Some short forms are easy to confuse, and clinics ban a few of them. When you are unsure, write the whole word and ask.')]),
 ('Two words that sound the same',[
  R('Tap a pair',['hyper / hypo','‘Hypertension, high. Is that right?’ One letter turns the meaning around.'],['fifteen / fifty','‘One five, or five zero?’ Always for doses and phone numbers.'],['ileum / ilium','A part of the intestine, and a part of the hip. Spell it.'],['Names of medicines','‘Can you spell that from the label?’ Never guess one.'])]),
 ('Write exactly what they said',[
  p('A patient says: ‘My chest feels like somebody is sitting on it.’ Write that, in quotation marks. Do not turn it into ‘chest pain, maybe stress’.'),
  Q('Which note is best?',['Patient has a migraine','Patient says ‘the worst headache of my life’, began at 7:00 today','Patient is worried about head'],1,'The words and the time help the nurse. And a sudden worst headache is urgent, so she needs to hear it now.')]),
 ('Do it: 60 words',[
  ol('Make a sheet with: word, pieces, meaning, how it sounds.','Add ten words a day for six days. Begin with the ones above.','Say each aloud. A free medical dictionary with sound helps.','Let someone read you ten, and write them down.')]),
],'You can take apart five new words, and you write what a patient said without explaining it.'),

P('Patient Calls','WEEKS 3–4','A warm opening, a clear path through each call, and knowing at once when it is urgent.','Ten practice calls and an urgent-call card',[
 ('The shape of a call',[
  ol('Greeting: clinic, your name, ‘how can I help?’','Listen until they stop.','Check two details.','Do the task, or pass it to the right person.','Repeat it back.','Say what happens next, and when.'),
  chat(['You','Maple Row Clinic, this is Joy. How can I help?',True],['Patient','I have to move my thing on Thursday, my boy is ill, and I do not know if I should bring him as well...',False],['You','I am sorry that he is ill. Let us do both, one after the other. First, may I have your full name and date of birth?',True])]),
 ('Is it urgent?',[
  p('You do not judge. You follow the clinic’s list. A US clinic usually tells you to send people straight to 911 for signs like these:'),
  R('Tap what the caller says',['‘My chest is tight and my arm hurts’','Emergency steps, now. ‘Please hang up and call 911.’ Then tell the nurse at once.'],['‘Her face is hanging on one side’','Emergency steps, now. It may be a stroke, and minutes matter.'],['‘I do not want to live any more’','Stay calm and stay with them. Follow the clinic’s crisis steps and get the nurse. In the US the number 988 is for this.'],['‘My repeat prescription ends on Friday’','Not an emergency. Take the details, and pass them on today.']),
  W('Your clinic’s own list always comes first. Ask for it on day one. If there is none, ask the nurse to write it with you.')]),
 ('Angry, afraid, or both',[
  p('Most angry callers are frightened, or have been waiting too long.'),
  Q('‘I have been on hold for twenty minutes! Is anyone working there?’',['‘We are very busy, sir’','‘Twenty minutes is too long. I am sorry. I am here now. What do you need?’','‘Please calm down’'],1,'You agree with the true part, and you begin to help. ‘Calm down’ has never calmed anyone.')]),
 ('The clear message',[
  X('To: Nurse Kim            Time: 10:42\nPatient: J. Hill, DOB checked\nCall back: number checked\nSays: ‘Dizzy each time I stand up, since Sunday’\nAsked: should she still come on Thursday?\nI told her: you will ring before 12:00'),
  p('Who, when, their words, their question, and what you promised.')]),
 ('Do it: ten calls',[
  ol('Write ten caller cards: three normal, three upset, two urgent, two who are not the patient.','A friend draws a card and rings you.','Write the message after each call, within two minutes.','Listen to one recording, with permission. Did you repeat the date back?')]),
],'Ten calls and ten messages. Both urgent callers were sent the right way within the first minute.'),

P('Scheduling','WEEKS 4–5','Fill the day without breaking it, remind people kindly, and rescue empty places.','One clean clinic week',[
 ('Every visit needs its own size',[
  T(['Visit','Practice length'],['New patient','40 minutes'],['Follow-up','15 minutes'],['Yearly check','30 minutes'],['Procedure','60 minutes, only on Tuesday']),
  p('Learn the clinic’s real rules. Also learn what the doctor hates, for example two new patients one after the other.')]),
 ('Book it',[
  chat(['Patient','I need to see the doctor soon.',False],['You','Of course. Is this a new problem, or a follow-up?',True],['Patient','Follow-up. For my blood pressure.',False],['You','I have Tuesday at 10:15 or Wednesday at 3:30. Which is better?',True],['Patient','Wednesday.',False],['You','Wednesday 10 March at 3:30 in the afternoon, with Dr Allen, at the clinic. Please bring your blood pressure list. You will get a reminder the day before.',True]),
  Q('Dr Allen has one free place today. Who gets it?',['The first who rang','You ask Nurse Kim, who knows what is urgent','The friendliest patient'],1,'Sorting by need is a clinical decision. You bring her the list, and she chooses.')]),
 ('Reminders',[
  X('Maple Row Clinic: you have a visit on Wed 10 March at 3:30 PM.\nReply 1 to confirm or 2 to change.'),
  p('No reason for the visit, and no doctor’s specialty if that gives something away. The phone may lie on a kitchen table.')]),
 ('Empty places',[
  p('Keep a short <strong>waiting list</strong>: who could come at short notice, and when.'),
  R('Tap a moment',['8:05, a patient cancels 10:15','Look at the waiting list. Ring the first who can come within two hours.'],['Someone did not come','Ring the same day: ‘We missed you. Is everything all right? Shall we find a new time?’'],['The same person, third time','Tell the manager. The clinic has a rule for this, and you do not invent one.'])]),
 ('Do it: one clinic week',[
  ol('Make a calendar called Maple Row with made-up names only.','Book 25 visits with the lengths above.','Leave two places each day for urgent visits.','Now cancel three and fill them from a waiting list.','Check: is there one moment when Dr Allen needs to be in two places?')]),
],'25 visits, no clash, two urgent places each day, and three gaps filled again.'),

P('Intake and Insurance','WEEKS 5–6','Collect the right forms, and understand enough about US insurance to prevent surprises.','A check sheet for tomorrow’s patients',[
 ('Forms before the visit',[
  T(['Form','Why'],['Personal details','To reach and identify the patient'],['Health history','So that the doctor can prepare'],['Privacy notice','The patient knows how data is used'],['Consent','Agreement to treatment'],['Insurance card, both sides','To check who pays']),
  p('Send them early, and in the clinic’s own secure system. The day before, look for empty fields.')]),
 ('Insurance in plain words',[
  T(['Word','Plain meaning'],['Premium','What they pay each month to be insured'],['Copay','A fixed amount for each visit'],['Deductible','What they pay in a year before the plan starts to help'],['Coinsurance','Their share after that, in percent'],['In network','The clinic has a contract with the plan'],['Prior authorization','The plan must say yes first'])]),
 ('Do the sum',[
  p('A practice example: the plan’s price for a visit is $150. The patient still has $100 of the deductible left, and then pays 20%.'),
  X('First the deductible:      $100\nWhat is left:              $150 − $100 = $50\n20% of what is left:       $10\nThe patient pays about:    $110'),
  Q('The patient asks: ‘So it will be $110, promise?’',['‘Yes’','‘That is our estimate from what your plan told us today. The final amount comes from the insurer.’','‘I do not know anything about that’'],1,'You are helpful and truthful. Plans change, and other claims may arrive first.')]),
 ('The check, step by step',[
  ol('Is the plan active on the day of the visit?','Is Dr Allen in network?','Copay, deductible left, coinsurance?','Does this visit need a referral or prior authorization?','Write the date, the time and a reference number for each answer.'),
  R('Tap a result',['Active, in network','Note it. Tell the patient what to bring.'],['Not active','Ring the patient today: ‘Your plan shows as ended. Do you have a new card?’'],['Needs authorization','Tell the biller now. The visit may have to wait for the yes.'])]),
 ('Do it: tomorrow’s ten',[
  ol('Invent ten patients with plans. Give three of them a problem.','Make a sheet: name, plan, active, network, copay, authorization, reference, action.','Fill it from a friend who plays the insurer on the phone.','Write one message to each patient with a problem.')]),
],'Ten rows, each with a reference number or an action, and nobody arrives tomorrow to a surprise.'),

P('Records, Refills and Referrals','WEEK 6','Move information without losing it: notes, prescriptions, results and letters.','A tracker where nothing gets lost',[
 ('The electronic record',[
  p('Clinics keep records in an <strong>EHR</strong>, an electronic health record. Each looks different, and all have the same rooms: patient, calendar, messages, orders and results, billing.'),
  ul('Check the name <em>and</em> the date of birth before you type. Two people called John Smith is normal.','Correct a mistake openly, the way the system allows. Never delete it to hide it.','Write facts and quotes, never opinions: ‘patient raised his voice’, and not ‘patient is difficult’.')]),
 ('Repeat prescriptions',[
  p('You collect and you pass on. The doctor decides.'),
  X('Patient and DOB:  checked\nMedicine:         spelled from the label\nStrength:         as on the label\nPharmacy:         name, street, phone\nPills left:       4 days\nAnything new?     ‘A bit dizzy this week’ → to Nurse Kim'),
  Q('‘Just tell them yes, it is the same pill as always!’',['Say yes, it is only a repeat','‘I will send it to Dr Allen now, and you will hear from us today by five’','Ignore the call'],1,'It feels like a small thing, and it is still a medical decision. What you can give is speed and a clear time.')]),
 ('Test results',[
  p('You may say: ‘Your results are here, and Dr Allen will go through them with you.’ You may not say whether they are good or bad. Even ‘do not worry’ is a result.')]),
 ('Referrals: close the circle',[
  R('Tap a step',['Sent','Letter and records went to the heart specialist. Note the date.'],['Received','Ring after two days. ‘Do you have everything?’'],['Booked','The patient has a date. Put it in the tracker.'],['Report back','The specialist’s letter has arrived, and Dr Allen has seen it. Only now is it closed.'])]),
 ('Do it: the tracker',[
  ol('Make a sheet: patient, what, sent on, waiting for, next check, closed.','Add twelve made-up rows: four refills, four referrals, four results.','Colour everything whose next check is today or earlier.','Work through it, as if it were 16:00 on a Friday.')]),
],'Twelve rows, and every open one has a date for the next check. Nothing waits for somebody to remember it.'),

P('Tools, Telehealth and Handover','WEEK 7','Help patients on video, leave a clean handover, and use AI without risking a secret.','A video-visit guide and one handover note',[
 ('Video visits',[
  ol('The day before: test the link with the patient.','Ten minutes before: is the sound on? Is there light? Are they in a private place?','Check who they are, and in which state or country they are now. Doctors may only treat where they are licensed.','Hand over to the doctor, and leave the room.'),
  R('Tap a problem',['‘I cannot hear you’','Look for the small microphone. If two minutes do not help, ring them on the phone.'],['‘The link does not open’','Send it again by the approved way. Ask which phone they use.'],['The patient is driving','‘Please stop somewhere safe first. We will wait five minutes.’'])]),
 ('The handover',[
  X('Friday 16:30, Maple Row\nURGENT: none open\nWAITING: Hill, refill, Dr Allen to answer by 17:00\nWAITING: Reed, authorization, insurer rings on Monday\nMONDAY: 14 visits, 1 form missing (Cole)\nCAREFUL: the phone system restarts at 18:00'),
  Q('What is missing if you write ‘all good, see you Monday’?',['Nothing','Everything the next person needs in order to act','A smile'],1,'‘All good’ is a feeling. A handover is a list of open things, with a name and a time.')]),
 ('AI at a medical desk',[
  T(['Fine','Not fine'],['Make this general reminder friendlier','Here is Mrs Hill’s record, sum it up'],['Explain ‘coinsurance’ simply','Is this chest pain serious?'],['Practise an angry caller with me','Write the doctor’s answer']),
  p('Even a first name with a visit date can point to a person. Leave it out.')]),
 ('Do it: guide and handover',[
  ol('Write a one-page guide for a patient of 75 who has never made a video call. Large letters, five steps.','Test it on the oldest person you can find.','Write the handover for your practice week.')]),
],'Someone who does not like computers joined a video call with your page alone.'),

P('Capstone and Career','WEEKS 7–8','Put the Clinic Desk together, show how you work, and apply with care.','The Clinic Desk, in one link',[
 ('THE CAPSTONE: The Clinic Desk',[
  T(['Piece','What it holds','From'],['Privacy card','Your rules and first contact','Part 2'],['Word sheet','60 words','Part 3'],['Call book','Scripts, urgent card, ten messages','Part 4'],['Clinic week','25 visits and a waiting list','Part 5'],['Insurance sheet','Ten checks','Part 6'],['Tracker','Refills, referrals, results','Part 7'],['Handover','Guide and Friday note','Part 8']),
  p('On the first page write: <em>All patients and details are invented.</em> A careful employer looks for that line.')]),
 ('Show your voice',[
  p('Record two practice calls with a friend: one kind, one difficult. Many employers want to hear you before they read you.'),
  ul('Clear beats fast. You do not need a new accent.','Repeat names, dates and numbers.','Let there be a second of silence after bad news.')]),
 ('Finding the work',[
  p('Search for: <em>medical virtual assistant</em>, <em>remote medical receptionist</em>, <em>patient coordinator</em>, <em>medical scheduler</em>, <em>insurance verification</em>. Read whether they hire in your country, and whether they need a certificate.'),
  p('Ask about training on privacy rules, the agreement you will sign, the hours, the computer and who you ring when something is urgent. Good clinics are glad about these questions.'),
  Q('A ‘clinic’ wants you to send patient lists through your own WhatsApp. What does it tell you?',['They are modern','They do not protect patients, and they will not protect you','It is faster'],1,'If something goes wrong, your phone holds the evidence. Ask for a proper system, or leave.')]),
 ('Your first message',[
  X('Dear Ms Grant,\nYour advert mentions no-shows and insurance checks.\nI built a full practice desk for a made-up clinic: a week of bookings, ten insurance checks, call scripts and a tracker. All data is invented: [link]\nTwo short call recordings are on page 3.\nI can work Dallas hours, 9 to 5.\nMay I show you in ten minutes?'),
  p('Never call yourself a nurse, or ‘HIPAA certified’, unless you really have the training to show. Say what you did: ‘I completed training on patient privacy.’')]),
],'The Clinic Desk opens from one link, contains no real person, and has gone out with five careful applications.'),

P('Cheat Sheets','REFERENCE','Privacy, calls and insurance on three small pages.','Always open in a second tab',[
 ('Privacy on one page',[
  ul('Two details before anything else.','Never confirm to others that someone is a patient.','Open only what the task needs.','Only the clinic’s tools.','A mistake? Tell them now.')]),
 ('Calls on one page',[
  ol('Clinic, name, how can I help?','Listen.','Urgent? Follow the clinic’s steps at once.','Check who it is.','Do it or pass it on.','Repeat it, then say what comes next and when.'),
  T(['They ask','You say'],['Is it serious?','I will ask the nurse to ring you today'],['Are my results good?','Dr Allen will go through them with you'],['Is my sister there?','I cannot say who is a patient here'])]),
 ('Insurance on one page',[
  X('Active on the day?\nIn network?\nCopay | deductible left | coinsurance\nReferral or authorization?\nDate, time, reference number'),
  p('Always an estimate, never a promise.')]),
],None),

P('Study Plan','STUDY PLAN','A week-by-week plan at about one hour a day, with one rest day.','Your week-by-week schedule',[
 ('The plan',[
  T(['Week','Read','Make'],['1','Parts 0 and 1, begin 2','The private desk, the visit map'],['2','Finish Part 2, begin 3','The privacy card, 30 words'],['3','Finish Part 3, begin 4','60 words, the first calls'],['4','Finish Part 4, begin 5','Ten calls, the urgent card'],['5','Finish Part 5, begin 6','One clinic week'],['6','Finish Part 6, then 7','Ten insurance checks, the tracker'],['7','Part 8, begin 9','Video guide, handover'],['8','Part 9','The Clinic Desk, five applications'])]),
 ('If you fall behind',[
  ul('Never shorten Part 2. Privacy is the job.','Practise calls at the hour when the clinic would be open. You will learn how your voice sounds in the evening.','Five words a day is still thirty in six days.'),
  Q('Fifteen minutes today. What is the best use?',['One practice call and its message','Read about surgery','Change the colours of the tracker'],0,'Listening, checking and writing it down is what you will do fifty times a day.')]),
],None),
]
