from build_course import *
COURSE = dict(folder='bookkeeping', slug='bookkeeper', name='Bookkeeper', after='scrum-master', weeks='7–9', a='a', role='bookkeeper',
 tag='Know where every coin went', project='the Clean Books',
 sub='Learn to keep the books of a small business: record every coin, send invoices, match the bank, close the month and explain the result in plain words. You keep one made-up tailoring studio in order from its first day. No maths beyond plus, minus and percent.',
 blurb='Money in and money out, debits and credits without fear, invoices and bills, matching the bank, monthly reports and bookkeeping software — ending in The Clean Books, a closed month a client can trust, with full training pages inside.',
 subtitle='The complete bookkeeping training — recording, double entry, invoices, bank reconciliation, reports and software. Recommended duration: 7–9 weeks.',
 desc='Record money, send invoices, match the bank and close the month. Free 12-part syllabus, 7–9 weeks, capstone and certificate. Start free for 7 days.',
 tools=['Google Sheets','Bookkeeping software (free trial or demo company)','Google Drive','A calculator','Gmail','A password manager'])
PARTS = [
P('Start Here','START HERE','What a bookkeeper does, where the accountant begins, and the studio whose books you will keep.','Your sheet is ready and you have met Bright Stitch',[
 ('What the job really is',[
  p('A business owner should be able to ask three questions on any day: <strong>What do I have? What do I owe? Did I earn anything?</strong> A bookkeeper makes sure that the answers are true.'),
  T(['Bookkeeper','Accountant'],['Records every movement','Checks and explains the year'],['Matches the bank','Prepares tax returns'],['Sends invoices, follows late ones','Advises on tax and law'],['Closes the month','Signs what the law asks for']),
  W('You do not give tax advice in this job, unless you are qualified where the client is. ‘Let me ask your accountant’ is a strong sentence.')]),
 ('One month at the desk',[
  R('Tap a time of the month',['Every day','Record what came in and went out. Save each receipt.'],['Every week','Send invoices. Remind the late ones. List the bills to pay.'],['Month end','Match the bank. Find what is missing. Close.'],['First days of the next month','Send three small reports and three sentences.'])]),
 ('Meet Bright Stitch',[
  p('You will keep the books of <strong>Bright Stitch</strong>, a made-up tailoring studio. Naomi opened it in January. She sews beautifully and keeps her receipts in a biscuit tin.'),
  p('We use dollars and small round numbers. The method is the same in naira, pounds or euros.')]),
 ('Set up',[
  ol('Make a Google Sheet called <em>Bright Stitch Books</em>.','Make a Drive folder: 01 Receipts, 02 Invoices, 03 Bank, 04 Reports.','Name files so that they sort themselves: <em>2027-01-05_Fabric_300.pdf</em>.','Switch on two-step login. Money data deserves it.'),
  Q('Naomi sends you her bank password, so that you can ‘just look’. What do you do?',['Log in with it','Ask for read-only access or the monthly statement, and ask her to change the password','Write it in the sheet'],1,'If money ever goes missing, you want to be the person who could look and could not touch.')]),
],'A sheet, four folders, and one clear sentence about where your work ends and the accountant’s begins.'),

P('Money In, Money Out','WEEK 1','Record a month in a simple way, sort it, and see why cash is not the same as profit.','Bright Stitch’s January, recorded',[
 ('One line for each movement',[
  T(['Date','What','In','Out'],['2 Jan','Naomi puts in her savings','2,000',''],['4 Jan','Sewing machine','','600'],['5 Jan','Fabric, all used in January','','300'],['15 Jan','Sales, paid at once','1,200',''],['20 Jan','Rent','','400'],['22 Jan','Internet and software','','50'],['28 Jan','Naomi takes money for herself','','200']),
  p('Add the first column, take away the second: 3,200 − 1,550 = <strong>1,650</strong> in the bank.')]),
 ('Two things that did not touch the bank',[
  p('On 25 January she finished uniforms for Lily’s School: <strong>$500</strong>, to be paid in February. On 31 January an electricity bill came: <strong>$80</strong>, to be paid in February.'),
  p('They belong to January, although no money moved. The school owes her, and she owes the power company.'),
  T(['Way of counting','When you record it'],['Cash basis','When the money moves'],['Accrual basis','When it was earned or used']),
  p('In this course we use accrual, because it tells the truer story. Which one a real business may use is a question for its accountant.')]),
 ('Sort it into five boxes',[
  R('Tap a box',['What we have (assets)','Bank, the sewing machine, money that the school still owes.'],['What we owe (liabilities)','The electricity bill.'],['The owner’s part (equity)','Naomi’s 2,000, minus what she took out.'],['What we earned (income)','Sales and the school’s order.'],['What it cost (expenses)','Fabric, rent, internet, electricity.']),
  Q('Naomi’s own 2,000 came into the bank. Is it income?',['Yes, the money came in','No, it is the owner’s part','It is an expense'],1,'She did not earn it from a customer. If you call it income, the shop looks far richer than it is.')]),
 ('Cash is not profit',[
  p('Earned: 1,200 + 500 = <strong>1,700</strong>. Cost: 300 + 400 + 50 + 80 = <strong>830</strong>. Profit so far: <strong>870</strong>. The bank says 1,650. Both are true, and they answer different questions.')]),
 ('Do it: January',[
  ol('Type the seven movements into your sheet with a column for the box.','Add the two that did not touch the bank.','Work out the bank and the profit with formulas.','Explain to a friend why they differ.')]),
],'Your sheet shows 1,650 in the bank and 870 profit, and you can say why both are right.'),

P('Debits and Credits','WEEKS 2–3','The rule behind all bookkeeping, learned with one see-saw and nine small steps.','January in a journal that balances',[
 ('Every movement has two sides',[
  p('Naomi buys fabric. The bank goes down, and the cost goes up. One event, two sides. That is <strong>double entry</strong>, and it is why mistakes show themselves.'),
  X('What we have  =  what we owe  +  the owner’s part\n\nAssets        =  Liabilities   +  Equity')]),
 ('Left and right',[
  p('<strong>Debit</strong> means left. <strong>Credit</strong> means right. Nothing more. They do not mean good and bad.'),
  T(['Box','Goes up on the','Goes down on the'],['Assets','left (debit)','right (credit)'],['Expenses','left (debit)','right (credit)'],['Liabilities','right (credit)','left (debit)'],['Equity','right (credit)','left (debit)'],['Income','right (credit)','left (debit)']),
  W('Your bank says ‘we credit your account’ when money arrives. The bank speaks from its own side: it now owes you more. In your books the bank is an asset, so it is a debit.')]),
 ('Say it in three questions',[
  ol('Which two boxes change?','Up or down?','So left or right?'),
  R('Tap an event',['Rent, 400, paid','Rent (expense) goes up: debit 400\nBank (asset) goes down: credit 400'],['Uniforms, 500, not paid yet','Owed by customers (asset) goes up: debit 500\nSales (income) goes up: credit 500'],['The school pays the 500','Bank (asset) goes up: debit 500\nOwed by customers (asset) goes down: credit 500\nNo new income. It was already counted.'],['Naomi takes 200','Owner’s drawings (equity goes down): debit 200\nBank goes down: credit 200']),
  Q('The electricity bill of 80 arrives. You will pay in February. What do you write in January?',['Nothing','Debit electricity 80, credit bills to pay 80','Debit bank 80, credit electricity 80'],1,'The cost happened in January, and now we owe it. The bank does not move until February.')]),
 ('The trial balance',[
  p('Add every debit. Add every credit. They must be equal. If not, look for: one side missing, the same side twice, or two digits swapped.'),
  p('A small trick: if the difference can be divided by 9, you may have swapped digits, such as 54 for 45.'),
  Q('Both sides are equal. Are the books correct?',['Yes, always','No. The amounts match, but something may be in the wrong box or missing','Only at year end'],1,'If you put the sewing machine under rent, both sides still agree. Balance is needed, and it is not proof.')]),
 ('Do it: nine entries',[
  ol('Make columns: date, account, debit, credit, note.','Write the nine January events, each with two lines.','Add up both columns. You should get 5,330 on each side.','If not, find it. That hunt is the lesson.')]),
],'Nine events, 18 lines and 5,330 on both sides.'),

P('Receipts and Accounts','WEEK 3','Proof for every number, a short list of accounts, and what to do when a receipt is missing.','A tidy receipts folder and a chart of accounts',[
 ('The chart of accounts',[
  p('This is only the list of your drawers. Keep it short.'),
  X('1000 Bank\n1100 Owed by customers\n1500 Equipment\n2000 Bills to pay\n3000 Owner’s money in\n3100 Owner’s drawings\n4000 Sales\n5000 Fabric and materials\n6000 Rent\n6100 Internet and software\n6200 Electricity\n6300 Bank fees'),
  p('The first digit tells you the box. A new drawer needs a reason: ‘We want to watch this number.’')]),
 ('What makes a good receipt',[
  ul('Who sold it, what, how much, and when.','A photo on the same day. Thermal paper fades.','The file name says the date, the seller and the amount.','For tax, some countries need more on it. The accountant will tell you what.')]),
 ('Which drawer?',[
  R('Tap a receipt',['A second sewing machine, 600','Equipment. It will be used for years, so it is something we have. The accountant spreads its cost over time.'],['Thread, 12','Fabric and materials.'],['Lunch with her sister, 35','Personal. Owner’s drawings, if the shop paid. Ask her once, kindly.'],['‘Misc. 90’','Not a drawer. Ask what it was, today, while she still remembers.']),
  Q('Naomi pays for her child’s school with the shop’s card. What do you do?',['Put it under training','Record it as owner’s drawings, and suggest a separate card','Delete the line'],1,'Mixing private and business money is the most common mess in small shops. You record it truthfully, and you help to stop it.')]),
 ('When a receipt is missing',[
  p('Ask the seller for a copy. If there is none, write a short note: date, amount, what for, who paid, and signed by the owner. Mark it as ‘no receipt’. Never make one up.')]),
 ('Do it: the biscuit tin',[
  ol('Take 20 real receipts from your home. Cover private details.','Photograph and name them.','Give each a drawer from the list.','Ask someone to name any receipt. Find it within 20 seconds.')]),
],'20 receipts, 20 good names, and any one of them found in 20 seconds.'),

P('Getting Paid','WEEK 4','Invoices that are paid on time, kind reminders, and a list of who owes what.','Three invoices and a reminder ladder',[
 ('An invoice that gets paid',[
  X('INVOICE 2027-001             25 January 2027\nBright Stitch → Lily’s School\n\n10 school uniforms × $50          $500\nPlease pay by 24 February 2027\nBank details: ...\nQuestions? Naomi, ...'),
  p('One number that never repeats, a clear date to pay by, and one way to ask. ‘Due in 30 days’ makes people count. A date does not.'),
  W('Many countries require extra details, a tax number or a special electronic form. Ask the accountant for the list, once, and put it into your template.')]),
 ('Who owes us?',[
  p('This list is called <strong>accounts receivable</strong>. Sort it by age, because old invoices are harder to collect. This one is a practice list from a busier month:'),
  T(['Customer','Not due yet','1–30 days late','More than 30'],['Lily’s School','500','',''],['Garden Café','','120',''],['Mr Webb','','','60']),
  Q('Whom do you ring first?',['Lily’s School, it is the biggest','Mr Webb and the Garden Café','Nobody'],1,'The school is not late. A call would be rude. Mr Webb has waited longest, and each week makes it harder.')]),
 ('The reminder ladder',[
  R('Tap a day',['3 days before','Hi Paul, a small reminder: invoice 002 for $120 is due on Friday. Do you have everything you need?'],['3 days after','Hi Paul, invoice 002 was due on Friday. It may have slipped through. Here it is again: [link]'],['14 days after','Hi Paul, I would like to sort out invoice 002 this week. Is something wrong with it, or shall we agree on two payments?'],['30 days after','I tell Naomi, and she decides what comes next. I do not threaten anyone.']),
  p('Assume that they forgot. Mostly they did.')]),
 ('When the money arrives',[
  p('Match the payment to the invoice, and check the amount. Record: bank up, owed by customers down. <strong>Do not record the sale a second time.</strong>'),
  Q('The school pays 490 for a 500 invoice. What happened, probably?',['They want a discount','A bank or transfer fee was taken off. Check, then record the 10','A mistake that you ignore'],1,'Small differences are often fees. Ask before you decide, and never leave 10 open for years.')]),
 ('Do it: three invoices',[
  ol('Make a template in Sheets or Docs.','Write invoices 001 to 003 for the customers above.','Make the list by age.','Write the reminder that each one needs today.')]),
],'Three clean invoices, one list by age, and a reminder that would make you pay without feeling small.'),

P('Paying Others','WEEK 5','Bills, due dates, safe payments and what to know about wages and sales tax.','A payment calendar and a safety rule',[
 ('Whom do we owe?',[
  p('This list is called <strong>accounts payable</strong>. Before a bill is paid, check three things: did we order it, did we get it, and is the amount right?'),
  T(['Bill','Amount','Due','Checked'],['Power company','80','14 Feb','Meter read'],['Fabric House','260','20 Feb','Delivery counted'],['Thread & Co','45','28 Feb','2 rolls missing, asked'])]),
 ('When to pay',[
  p('Not too early, because cash is air for a small business. Never late, because trust is air as well.'),
  Q('Bank 700. Due this week: rent 400, fabric 260. A fair tempts Naomi with a 200 stand. What do you show her?',['Nothing, it is her money','That 40 would be left before the stand, and which customers pay next week','That she must not go'],1,'You do not decide. You make the choice visible before the money is gone.')]),
 ('The changed bank account',[
  p('An email from Fabric House: ‘We have a new bank account. Please pay the 260 there today.’'),
  R('Tap what you do',['Pay it','This is one of the most common tricks against businesses. The money would be gone.'],['Answer the email','The thief answers: ‘Yes, it is really us.’'],['Ring the number you already had','‘No, we did not change anything!’ You have just saved 260 and a friendship.']),
  p('Rule: a new account is always confirmed by phone, on a known number. One person prepares a payment, and another releases it.')]),
 ('Wages and sales tax: know your limits',[
  p('A shop may collect sales tax or VAT for the state. That money is <strong>not income</strong>. It sits in a drawer called ‘tax to pay’, and it leaves again.'),
  p('Wages also have parts that belong to others: tax, pension, insurance. Rates and dates differ by country and change. The accountant or a payroll service sets them. You record what they give you, and you watch the dates.')]),
 ('Do it: the calendar',[
  ol('Put the three bills into a calendar with a reminder three days before.','Write the bank-change rule in your own words, and get it ‘signed’ by a friend who plays Naomi.','Make a four-week cash plan: start, in, out, end.','Mark the week with the lowest number.')]),
],'A four-week cash plan with the hardest week marked, and one safety rule that the owner has agreed to.'),

P('Matching the Bank','WEEKS 5–6','Compare your books with the bank, line by line, until every difference has a name.','A reconciled January',[
 ('Why they differ',[
  p('Your books say <strong>1,650</strong>. The bank statement says <strong>1,642</strong>. Do not change a number to make it fit. Find the reason.'),
  T(['Reason','Example'],['The bank knew first','Fees, interest'],['You knew first','A payment that has not arrived yet'],['A mistake','Typed twice, swapped digits, forgotten'],['Something wrong','A payment that nobody made'])]),
 ('Tick, tick, tick',[
  R('Tap a statement line',['+2,000   2 Jan','Naomi’s savings. In the books. Tick.'],['−600   4 Jan','The machine. In the books. Tick.'],['+1,200   15 Jan','Sales. In the books. Tick.'],['−200   28 Jan','Naomi’s own money. In the books. Tick.'],['−8   31 Jan, account fee','Not in the books! This is the missing 8.']),
  p('Now record it: bank fees up 8, bank down 8. Your books say 1,642, and so does the bank. This is called <strong>bank reconciliation</strong>.')]),
 ('How much did that change?',[
  p('Costs are now 838, and profit is 1,700 − 838 = <strong>862</strong>. A small line, and a truer story.'),
  Q('The difference is only 0.50. May you leave it?',['Yes, it is nothing','Look for it. It may be two big mistakes that nearly cancel out','Add 0.50 to sales'],1,'One mistake of 300 and another of 299.50 look like 0.50. Look first. If it is truly tiny and cannot be found, the client decides, and you write it down.')]),
 ('When something smells wrong',[
  p('A payment that nobody knows. The same supplier twice in a day. A round sum each Friday night. Do not accuse anyone. Collect the facts, and speak to the owner alone, on the same day.')]),
 ('Do it: reconcile',[
  ol('Type the bank statement into a second tab, with the fee.','Match each line with your books. Colour the matched ones.','Record what is missing.','Write a note: ‘Books 1,642, bank 1,642, matched on …, by …’.')]),
],'Books 1,642, bank 1,642, no uncoloured line, and a note with your name.'),

P('Closing the Month','WEEKS 6–7','Three reports, one page and three sentences that an owner understands.','January, closed and explained',[
 ('Profit and loss',[
  T(['Bright Stitch, January','$'],['Sales','1,700'],['Fabric and materials','−300'],['Rent','−400'],['Internet and software','−50'],['Electricity','−80'],['Bank fees','−8'],['Profit','862']),
  p('It tells the story of a <strong>time</strong>: did we earn anything this month?')]),
 ('Balance sheet',[
  T(['31 January','$'],['Bank','1,642'],['Owed by Lily’s School','500'],['Sewing machine','600'],['What we have','2,742'],['Electricity to pay','80'],['Naomi: 2,000 in − 200 out + 862 profit','2,662'],['Owed + owner’s part','2,742']),
  p('It is a <strong>photo</strong> of one day. Both sides are 2,742. If they are not equal, the month is not closed. The accountant may later lower the value of the machine for wear.')]),
 ('Where did the cash go?',[
  p('Naomi asks: ‘I made 862. Why do I have 358 less than I put in?’'),
  R('Tap a reason',['The machine','600 left the bank, and it is not a cost of January.'],['The school','500 was earned, and has not arrived.'],['The electricity','80 was used, and has not been paid.'],['Her own money','200 went to her.'],['All together','2,000 + 862 − 600 − 500 + 80 − 200 = 1,642\n\nEvery coin has a name.'])]),
 ('Three sentences',[
  X('Naomi, January made a profit of $862.\nThe bank has $1,642, because the machine is paid and the school is not.\nBefore you buy fabric, let us wait for the school’s $500 on 24 February.'),
  Q('What does Naomi need most from your email?',['All 18 entries','What happened, and what to decide','The definition of equity'],1,'She trusts you with the entries so that she does not have to read them. The files are attached if she wants to look.')]),
 ('Do it: close it',[
  ol('Work through a list: receipts in, invoices sent, bills in, bank matched, odd items asked.','Build both reports in your sheet with formulas.','Write your three sentences.','Protect the tab. After closing, corrections are new entries, not silent changes.')]),
],'862, 2,742 on both sides, and three sentences that a tailor understands.'),

P('Software and Working Safely','WEEKS 7–8','Move the books into a program, check what it guesses, and use AI with care.','January in real software',[
 ('What programs do for you',[
  p('QuickBooks, Xero, Zoho Books and others all have the same rooms: customers, suppliers, bank, reports. They write both sides for you. You still have to know if it is right.'),
  p('Look for a <strong>demo company</strong> or a free trial, and read which countries it covers. Practise there, never in a client’s real books.')]),
 ('Bank feeds and rules',[
  R('Tap a suggestion from the program',['‘Fabric House → Materials’','Good. Accept.'],['‘Naomi → Salary’','Wrong. It is owner’s drawings here. Change it.'],['‘Lily’s School 500 → Sales’','Careful! The invoice already counted the sale. Match it to the invoice instead.'],['‘Shell → Fuel’','Or shells for the shop window? Ask.']),
  Q('You accept all suggestions with one click. What is the danger?',['None, it is smart','The school’s 500 is counted as a sale twice','It is slow'],1,'Profit would look 500 too high, and Naomi might spend money that does not exist.')]),
 ('AI in the books',[
  T(['Fine','Not fine'],['Explain this formula','Upload a client’s bank statement to a free chat'],['Make my reminder friendlier','‘What tax do I owe?’, and then file it'],['Quiz me on debits and credits','Let it invent a missing receipt']),
  p('AI adds up wrongly more often than you would think. Numbers come from the books.')]),
 ('Trust is your product',[
  ul('Your own login for each client. Two-step login everywhere.','You can prepare payments, and someone else releases them.','A backup each month, and a test that it opens.','A short agreement: what you do, when, what it costs, who decides about tax.','When you leave, hand everything over, and ask them to remove you.')]),
 ('Do it: January again',[
  ol('Create the accounts in the demo program.','Enter January.','Compare its reports with your sheet: 862 and 2,742.','If they differ, find out which one is wrong. It may not be you.')]),
],'The program and your sheet say the same two numbers, and you can explain one suggestion that you refused.'),

P('Capstone and Career','WEEKS 8–9','Keep a second month alone, build the Clean Books, and find your first client.','The Clean Books, in one link',[
 ('THE CAPSTONE: The Clean Books',[
  p('Now keep Bright Stitch’s <strong>February</strong> without help:'),
  ul('The school pays its 500.','Naomi pays the electricity, 80.','Sales, paid at once: 1,500.','Fabric 260, rent 400, internet 50, all paid.','A new order for the Garden Café: 300, to be paid in March.','Naomi takes 300. The bank takes a fee of 8.'),
  p('Check yourself: the bank ends at <strong>2,544</strong>, and February’s profit is <strong>1,082</strong>.'),
  T(['Piece','What it holds','From'],['Two closed months','Journal, reports, bank match','Parts 2, 6 and 7'],['The system','Accounts, folders, names','Part 3'],['Getting paid','Invoices and reminders','Part 4'],['Paying','Calendar and safety rule','Part 5'],['The words','Three sentences for each month','Part 7'])]),
 ('Show it',[
  p('Put a short tour first: ‘Here is the biscuit tin, and here is the result.’ Say that the company is invented. Never show a real client’s books, not even with the name removed, unless they agreed in writing.')]),
 ('Finding the work',[
  p('Search for: <em>bookkeeper</em>, <em>bookkeeping assistant</em>, <em>accounts payable clerk</em>, <em>accounts receivable</em>, <em>QuickBooks virtual assistant</em>. Some countries have rules about who may offer which service. Read them before you promise anything.'),
  Q('A client says: ‘Leave the cash sales out, the accountant need not know.’ What do you do?',['Do as they say','Say no in writing, and stop the work if they insist','Charge more'],1,'You would be helping to hide income. No fee is worth that, and honest clients will hear that you said no.')]),
 ('Start with a small, clear offer',[
  X('Hi Martin,\nYour advert says that the books are four months behind.\nI can start with one month: sort the receipts, match the bank, send you two reports and three plain sentences.\nHere is a practice company I kept from its first day: [link]\nIf the month helps you, we do the other three.\nIs Thursday good for a call?'),
  p('One month is easy to say yes to, and it lets you see the biscuit tin before you name a price for the rest.')]),
],'February closed at 2,544 and 1,082, everything in one link, and five offers sent to people who are behind with their books.'),

P('Cheat Sheets','REFERENCE','Debits and credits, month end and safety on three small pages.','Always open in a second tab',[
 ('Left and right on one page',[
  X('Have (assets)  =  Owe (liabilities)  +  Owner’s part (equity)'),
  T(['Up on the left (debit)','Up on the right (credit)'],['Assets','Liabilities'],['Expenses','Equity'],['Owner’s drawings','Income']),
  p('Which two boxes? Up or down? Left or right?')]),
 ('Month end on one page',[
  ol('All receipts in, with names.','All invoices sent.','All bills recorded.','Bank matched, to the last coin.','Odd items asked and answered.','Profit and loss, balance sheet, both sides equal.','Three sentences to the owner.','Closed and protected.')]),
 ('Safety on one page',[
  ul('New bank details: ring a known number.','One prepares, another releases.','Never the client’s own password.','Private and business apart.','Tax questions go to the accountant.','Something odd? Facts, the owner, today.')]),
],None),

P('Study Plan','STUDY PLAN','A week-by-week plan at about one hour a day, with one rest day.','Your week-by-week schedule',[
 ('The plan',[
  T(['Week','Read','Make'],['1','Parts 0 and 1','January as money in and out'],['2','Part 2','The first five entries'],['3','Finish Part 2, then 3','The journal, 20 receipts'],['4','Part 4','Invoices and reminders'],['5','Part 5, begin 6','Cash plan, safety rule'],['6','Finish Part 6, begin 7','A matched bank'],['7','Finish Part 7, begin 8','January closed'],['8','Finish Part 8, begin 9','January in software'],['9','Part 9','February alone, five offers'])]),
 ('If you fall behind',[
  ul('Stay with Part 2 until it feels boring. Everything stands on it.','Write entries by hand on paper. It is slower, and it stays.','Your own week is good practice: record what you spend.'),
  Q('Fifteen minutes today. What is the best use?',['Compare five programs','Write three entries, and say aloud why left and why right','Read about tax'],1,'Three small events a day, and in two weeks your hands know the rule.')]),
],None),
]
