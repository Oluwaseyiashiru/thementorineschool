from build_course import *
COURSE = dict(folder='shopify', slug='shopify-assistant', name='E-commerce & Shopify Assistant', after='operations-manager', weeks='6–8', a='an', role='e-commerce assistant',
 tag='Run the online shop behind the brand', project='the Open Shop',
 sub='Learn to run an online shop for a busy owner: add products, write pages that answer questions, handle orders, calm upset customers and read the numbers. You build one real practice shop, from an empty screen to a full weekly report. No experience needed.',
 blurb='Set up a shop, add products that people can find, handle orders, stock, shipping and returns, answer customers, send simple emails and read the weekly numbers — ending in The Open Shop, a working practice store with its own handbook, with full training pages inside.',
 subtitle='The complete e-commerce assistant training — store setup, products, orders, stock, customers, marketing and numbers. Recommended duration: 6–8 weeks.',
 desc='Add products, handle orders, answer customers and run a Shopify store. Free 12-part syllabus, 6–8 weeks, capstone and certificate. Start free for 7 days.',
 tools=['Shopify','Google Sheets','Canva','A phone camera','Gmail','Any AI chat tool','Google Analytics (later)'])
PARTS = [
P('Start Here','START HERE','What a shop assistant does online, how one day looks, and the practice shop you will build.','Your tools are ready and you have met Clay Lane',[
 ('What the job really is',[
  p('An owner has a good product and no time. You keep the shop open: products are correct, orders leave on time, customers get answers, and the owner knows what sold. That is an <strong>e-commerce assistant</strong>.'),
  p('Adverts for the same job may say <em>Shopify virtual assistant</em>, <em>store manager</em>, <em>product listing assistant</em> or <em>order support</em>.'),
  T(['You do','You ask first'],['Add and correct products','Change a price'],['Answer customers from the handbook','Refund more than your limit'],['Track orders and stock','Install a paid app'],['Report the week','Spend money on adverts'])]),
 ('One day in the shop',[
  R('Tap an hour of the day',['8:00','Read the night’s orders. Is anything strange? An address without a street, or ten of the same item?'],['9:00','Answer customers. Start with the ones who are waiting for a parcel.'],['11:00','Add two new products, with photos, sizes and a clear description.'],['14:00','Check the stock. Tell the owner what will run out this week.'],['16:00','Write three lines to the owner: what sold, what is stuck, what you need.'])]),
 ('Meet Clay Lane',[
  p('You will practise for <strong>Clay Lane</strong>, a made-up shop that sells handmade mugs, bowls and vases. Hannah makes everything in a small studio. She loves clay and hates her inbox.'),
  p('Every task in this course is something Hannah would ask you to do. In the capstone you may choose your own shop.')]),
 ('Set up your practice shop',[
  ol('Look at Shopify’s website for its free trial, and at its partner programme, which has offered free practice stores. Read what is on offer today before you sign up.','Never enter card details for a practice shop unless you have read what it will cost and when.','Name the shop <em>Clay Lane Practice</em>. Keep it behind a password so that nobody can buy.','Make a Google Sheet called <em>Clay Lane Handbook</em>. Everything you decide goes there.'),
  W('No Shopify account today? Do every lesson in the sheet and in Canva first. The thinking is the same, and you can copy it into a store later.')]),
 ('Three rules for this course',[
  ul('<strong>You hold the keys to someone’s shop.</strong> Use your own login, never the owner’s password.','<strong>Test like a customer.</strong> Open every change on a phone.','<strong>Write it down.</strong> A shop that lives in one person’s head closes when that person is ill.'),
  Q('Hannah sends you her own password on WhatsApp. What do you do?',['Save it in your notes','Ask her to add you as a staff user, and to change that password','Use it only once'],1,'A staff account shows who did what, and she can switch it off without changing her own login. It protects both of you.')]),
],'Your sheet and practice shop are open. You can say in two sentences what an assistant decides alone, and what needs the owner.'),

P('How Online Shops Work','WEEK 1','The road from click to doorstep, the money inside one sale, and the words every shop uses.','A map of one order and the profit on one mug',[
 ('The road of one order',[
  T(['Step','What the customer sees','What the shop does'],['Visit','A photo and a price','Nothing yet'],['Cart','‘Add to cart’','Holds the choice'],['Checkout','Address, delivery, payment','Takes the money'],['Order','A thank-you email','Packs the parcel'],['Delivery','A tracking link','Watches for delays'],['After','A mug in their hand','Asks for a review']),
  p('When something goes wrong, first ask: <strong>at which step?</strong> That question alone will solve half of your problems.')]),
 ('The money in one mug',[
  p('A mug sells for $24. These are practice numbers:'),
  T(['Where it goes','$'],['Clay, glaze and time','7'],['Box and postage paid by the shop','2'],['Card payment fee','1'],['Adverts for each sale','6'],['Left for Hannah','8']),
  Q('A customer asks for $10 off one mug. What happens?',['Hannah earns a bit less','Hannah pays $2 to give the mug away','Nothing changes'],1,'Only $8 is left on each mug. That is why you never invent a discount to end a hard conversation.')]),
 ('Words you will hear',[
  T(['Word','Plain meaning'],['SKU','The shop’s own code for one exact item'],['Variant','A version of a product: blue, large'],['Collection','A group of products: mugs, gifts'],['Fulfil','Pack and send an order'],['Conversion rate','Out of 100 visits, how many buy'],['Average order value','What one order is worth, on average'],['Third-party logistics (3PL)','A company that stores and sends for you'])]),
 ('Kinds of shops',[
  R('Tap a kind of shop',['Makes its own','Clay Lane. Few items, slow to make. You watch the stock closely and explain waiting times.'],['Buys and resells','A shoe shop. Many sizes. You watch variants and returns.'],['Dropshipping','A supplier sends the parcel. You never see it, so you check delivery times and quality twice.'],['Digital','Patterns or courses. Nothing to post. You help people who cannot find their download.'])]),
 ('Do it: buy a mug, almost',[
  ol('Choose three real shops that sell something you like.','On your phone, go as far as the checkout. Stop before you pay.','Count your taps. Write down every moment when you were unsure.','Give each shop one sentence: ‘I would have bought it if…’.')]),
],'You can draw the six steps from memory and say how much is left from one $24 mug.'),

P('Products People Can Find','WEEKS 1–2','Titles, descriptions, photos, prices and variants that leave no question open.','Ten finished products in Clay Lane',[
 ('What a product page must answer',[
  p('A person in a shop can pick the mug up. Online, your page has to do that for them.'),
  T(['They wonder','The page says'],['What is it?','Blue stoneware mug, 350 ml'],['Will it fit my life?','Safe in the dishwasher. Not for the microwave.'],['What will I receive?','One mug, made by hand, so each one differs a little'],['When?','Leaves the studio in 3 working days'],['What if I hate it?','Send it back within 30 days'])]),
 ('Repair this description',[
  R('Tap to watch it improve',['Before','Beautiful high quality mug!! Best mug for you and your loved ones. Buy now!!!'],['Say what it is','Blue stoneware mug. Holds 350 ml.'],['Add what it is like','Blue stoneware mug. Holds 350 ml, a proper morning coffee. The handle fits three fingers, and the rim is smooth.'],['Answer the worry','Blue stoneware mug. Holds 350 ml, a proper morning coffee. The handle fits three fingers, and the rim is smooth.\n\n- Safe in the dishwasher\n- Not for the microwave: the glaze has metal in it\n- Made by hand, so yours will differ a little from the photo']),
  W('Never guess a fact such as ‘dishwasher safe’. Ask Hannah. A wrong promise breaks a mug, and then a customer.')]),
 ('Titles, codes and variants',[
  p('Title: what it is, then what makes it different. <em>Stoneware mug, 350 ml, sea blue</em>. That is also what people type when they search.'),
  X('SKU pattern:  TYPE-SIZE-COLOUR\nMUG-350-BLU\nMUG-350-SND\nBWL-L-BLU'),
  Q('The same mug comes in three colours. How do you add it?',['Three products','One product with three variants','One product, and the customer writes the colour in a note'],1,'One page keeps the reviews and photos together, and each colour still has its own stock number. Notes get missed.')]),
 ('Photos with a phone',[
  ul('Stand near a window. Switch the flash off.','First photo: the whole product on a plain background.','Then: in a hand for size, from above, and one close view.','Make every first photo the same shape, so that the shop looks calm.','Write <strong>alt text</strong>: ‘Blue mug with a round handle on a wooden table’. It helps people who cannot see the photo, and search engines.'),
  W('AI can clean up a background. It must not change the colour, the size or the shape. The photo is a promise.')]),
 ('Do it: ten products',[
  ol('In your sheet make these columns: title, description, price, SKU, colour, stock, weight, alt text.','Fill ten rows: mugs, bowls and vases. Use your own cups as models.','Add them to the shop by hand. After three, look for the CSV import and try it with the rest.','Open each one on your phone. Fix what looks wrong.')]),
],'Ten products with a clear title, honest description, own code, correct stock and alt text. A friend can answer five questions from one page alone.'),

P('Building the Store','WEEKS 2–3','A calm home page, a menu that makes sense, and the pages every shop needs.','A practice shop that a stranger can use',[
 ('The home page has one job',[
  p('It must answer three things before anyone scrolls: what do you sell, for whom, and where do I tap?'),
  T(['Place','Clay Lane shows'],['Top','‘Mugs and bowls, made by hand’, one photo, one button'],['Then','Four best sellers'],['Then','Three lines about Hannah and her studio'],['Then','Two real reviews, when there are some'],['Bottom','Delivery, returns, contact'])]),
 ('Themes: change less',[
  p('A <strong>theme</strong> is the shop’s clothes. Choose a free one and change only the logo, two colours, one or two fonts and the photos.'),
  p('Before you touch a live shop, <strong>duplicate the theme</strong> and work on the copy. When it is right, publish it. If something breaks, the old one is one click away.'),
  Q('Hannah wants a pop-up, a spinning wheel, a countdown and music. What do you say?',['Yes to all','‘Let us try one, for two weeks, and see if more people buy’','No to all'],1,'Each extra makes the page slower and shouts over the mugs. One change with a number beside it teaches you both something.')]),
 ('Collections and menu',[
  p('Group things the way that customers think, and not the way that the studio does. ‘Gifts under $30’ helps. ‘Kiln batch 4’ does not.'),
  X('Menu:   Mugs | Bowls | Vases | Gifts\nFooter: Delivery | Returns | Contact | About Hannah'),
  p('A <strong>smart collection</strong> fills itself: ‘everything with the tag gift’. Then your tags must be clean.')]),
 ('The boring pages that sell',[
  T(['Page','It must say'],['Delivery','Where, how long, how much'],['Returns','How many days, who pays, how to start'],['Contact','A real way to reach a person, and when they answer'],['Privacy and terms','What the law asks. The owner approves these, not you']),
  W('Many shops can create a first version of the legal pages. Laws differ by country, so ask the owner to have them checked.')]),
 ('Do it: the stranger test',[
  ol('Build the home page, four collections, the menu and three pages.','Give your phone to someone who has never seen it.','Say: ‘Buy a gift under $30.’ Then be silent and watch their thumb.','Write down every wrong tap. Fix the two worst.')]),
],'A stranger finds a gift under $30 without your help, on a phone, and can tell you when it would arrive.'),

P('Orders, Shipping and Returns','WEEKS 3–4','What to do with every order, from a normal one to a very strange one.','A daily order routine and five handled orders',[
 ('The morning routine',[
  ol('Open the unfulfilled orders, oldest first.','Check the address, the note and the payment.','Print or send the packing list.','Mark the order fulfilled only when it has really left, and add the tracking number.','Look for parcels that have not moved for three days.'),
  p('Same order, every day. You will do it without thinking, and then you will notice what is odd.')]),
 ('Is this order all right?',[
  R('Tap an order',['No house number','Do not send it. Write today: ‘Your mugs are ready. What is the house number?’'],['Paid twice','Two equal orders within a minute. Ask before you send: ‘Did you want two?’'],['12 vases, a new customer, a rushed address in another country','Pause. It may be a stolen card. Look at the shop’s fraud notes and ask Hannah.'],['Note: ‘It is a gift, no price please’','Take the price out of the parcel. Add it to the packing list, not to your memory.'])]),
 ('Shipping without surprises',[
  p('Many people leave at the checkout when a cost appears that they did not expect. Say the cost early.'),
  T(['Choice','Good for','Careful'],['One flat price','Small shops','Heavy items can lose money'],['By weight','Mixed products','Every weight must be correct'],['Free above an amount','Bigger baskets','Hannah pays for it. Do the sum first']),
  Q('Free delivery starts at $60. A normal order is one mug, $24. Is that a good line?',['Yes, always','Perhaps too far away. Test $48, two mugs, if the sums still work','Delivery should be free for all'],1,'A line that is one small step away changes what people buy. Two more mugs is not a small step. Check with Hannah that $48 still leaves a profit.')]),
 ('Returns and refunds',[
  p('Follow the policy, and be kind while you do it. Write what was agreed in the order’s notes.'),
  T(['What happened','What we do'],['It arrived broken','Photo, then a new one or the money back. The customer does not post it back'],['Changed their mind in time','Return address, then a refund when it arrives'],['After 60 days','Ask Hannah. Do not promise']),
  W('A refund is money leaving the shop. Agree on your limit in writing: ‘Up to $30 I decide, above that I ask.’')]),
 ('Do it: five orders',[
  ol('In your practice shop, switch on the test payment and place five orders with a friend.','Give each a problem from the list above.','Handle them. Write your reply and your note for each one.','Refund one, cancel one and exchange one.')]),
],'Five test orders handled, each with a clear note. Someone else could take over in the middle and know what to do.'),

P('Stock and Suppliers','WEEK 4','Know what is there, what will run out and when to order, before a customer tells you.','A stock sheet that warns you',[
 ('The number must be true',[
  p('If the shop says 5 and the shelf has 3, two people will be disappointed. Count one small group each week, instead of everything once a year.'),
  T(['Reason','Fix'],['Broken in the studio','A line in the sheet on the same day'],['Sold at a market','Take it off the shop that evening'],['Returned','Add it only after someone has looked at it'])]),
 ('When to order again',[
  p('You need two numbers: how many you sell in a day, and how many days a new batch takes.'),
  X('Order again at  =  sold per day × days to arrive  +  a little extra\n\nBlue mug:  2 a day × 14 days + 6 extra = 34'),
  Q('Blue mug: 30 left. Is it time?',['No, 30 is plenty','Yes, tell Hannah today','Wait until 10'],1,'Thirty mugs last fifteen days, and a new batch takes fourteen. One good weekend and the shelf is empty.')]),
 ('Writing to a supplier',[
  X('Hi Ben,\nWe need 200 mug boxes, size M, by 12 March.\nIs the price still $0.80 each?\nCan you confirm the date by Friday?\n\nThank you,\nClay Lane'),
  p('What, how many, by when, how much, and one question. Save the answer where Hannah can find it.')]),
 ('When it is sold out',[
  R('Tap an answer',['Weak','Out of stock.'],['Better','Sold out. The next batch leaves the kiln around 20 March.'],['Best','Sold out. The next batch leaves the kiln around 20 March. Leave your email, and we will write to you once, on that day.'])]),
 ('Do it: the warning sheet',[
  ol('Copy your ten products into a sheet with: stock, sold per day, days to arrive, extra.','Add a column that works out the order-again number.','Colour the row when the stock is below it. Look for <em>conditional formatting</em>.','Change a number, and see the colour change.')]),
],'The sheet turns a row red before you run out, and you have one supplier message that needs no second question.'),

P('Customers','WEEK 5','Fast, warm answers, one page of ready replies, and a cool head when someone is angry.','A reply book with ten answers',[
 ('Answer, then explain',[
  p('Put the answer in the first line. People read on a phone, in a queue.'),
  chat(['Olivia','Where is my order??',False],['You','Hi Olivia, your mugs are in Leeds and should reach you tomorrow. Here is the link to follow them. They left us on Monday. If nothing has come by Friday, write to me and I will sort it out.',True])]),
 ('The angry message',[
  chat(['Grace','My vase came in pieces. It was for my mother’s birthday TODAY. Terrible.',False],['You','Grace, I am sorry. That is a bad thing to open on her birthday. I can send a new vase this afternoon, or give you the money back now. Which would you like? I will also send you a photo of the new one, so that you can show your mother today.',True]),
  p('Look at the order: her feeling, two real choices, and one small extra. No excuses about the courier.'),
  Q('She writes back: ‘Money back. And I want $100 for my pain.’ You may decide up to $30.',['Send $100','Refund the vase, and say honestly that you will ask Hannah about the rest and answer by tomorrow','Stop answering'],1,'You do what you can at once, you do not promise what is not yours to give, and she knows when she will hear from you.')]),
 ('The reply book',[
  p('The same ten questions make up most of the inbox. Write each answer once, well. Then change the first line for the person.'),
  ul('Where is my order?','It arrived broken','Can I change the address?','Is it safe in the microwave?','Do you deliver to my country?','Can I return it?','Do you make other colours?','My discount code does not work','I ordered twice','Do you sell to cafés?')]),
 ('Reviews',[
  p('Ask everyone, about a week after delivery, in one line. Never pay for a good review, never write one yourself, and do not hide the bad ones.'),
  R('Tap a review',['5 stars: ‘Lovely!’','Thank you, Emma. Hannah has put your words on the studio wall.'],['2 stars: ‘Smaller than I thought’','Thank you for telling us, Jack. It holds 350 ml, and you are right that the photo does not show it. We are adding one with a hand in it today.'],['1 star: ‘Never arrived’','I am sorry, Ruth. That should not happen. I have written to you just now, and I will stay with it until you have your mug or your money.'])]),
 ('Do it: your reply book',[
  ol('Write the ten answers. The answer comes in the first line, every time.','Ask AI to make each one shorter. Then put the human part back.','Get a friend to play Grace. Answer within five minutes.')]),
],'Ten answers in your own words, and one angry customer who left the conversation calmer than they came.'),

P('Bringing People Back','WEEK 6','Simple emails, honest offers and posts that send people to the right product.','Three automatic emails and one small campaign',[
 ('Three emails that work while you sleep',[
  T(['Email','When','What it says'],['Welcome','When they join','Who Hannah is, and the three favourites'],['Forgotten basket','A few hours later','Your mug is still here. Any question?'],['After delivery','A week later','How is it? One tap to tell us']),
  W('Write only to people who said yes, and make it easy to leave. In many countries that is the law, and everywhere it is good manners.')]),
 ('Write the basket email',[
  R('Tap to watch it improve',['Before','HURRY!!! Your cart is about to EXPIRE! 24 HOURS ONLY!'],['Honest','Subject: Your blue mug\n\nHi Olivia, you left a blue mug in your basket. It is still there.'],['Helpful','Subject: Your blue mug\n\nHi Olivia, you left a blue mug in your basket. It is still there.\n\nPeople often ask: yes, it is safe in the dishwasher, and you can send it back within 30 days.\n\n[Back to my basket]'])]),
 ('Offers that do not hurt',[
  p('Remember the $8. Before any offer, do the sum in front of Hannah.'),
  Q('Which offer is safest for a $24 mug with $8 left?',['50% off today','Two mugs with free delivery','Buy one, get one free'],1,'Two mugs leave more room to pay for one parcel. The other two sell mugs for less than they cost.')]),
 ('One post, one product, one link',[
  p('Send people to the page of the thing they just saw, never to the home page. Give each link a name, so that you know later where buyers came from.'),
  X('claylane.example/products/blue-mug?utm_source=instagram&utm_campaign=march-kiln'),
  p('Those last words are called <strong>UTM tags</strong>. They change nothing for the customer.')]),
 ('Do it: a small campaign',[
  ol('Choose one product and one reason to talk about it now.','Write one email, two posts and one tagged link.','Do the sum: what is left after the offer?','Show it to a friend. Can they say what to do next, in five seconds?')]),
],'Three automatic emails written, and one campaign with a sum that proves it earns money.'),

P('Numbers, Apps and Access','WEEKS 6–7','Read one week, choose one thing to fix, and keep the shop safe and light.','A weekly report with one decision',[
 ('Four numbers a week',[
  p('Practice numbers for one week at Clay Lane:'),
  T(['Step','People'],['Visited','1,000'],['Added to the basket','60'],['Started the checkout','30'],['Bought','18']),
  p('18 of 1,000 is a <strong>conversion rate</strong> of 1.8%. Compare it with your own last week before you compare it with strangers.'),
  Q('Where would you look first?',['More visitors','Why half of the baskets never start the checkout','A new logo'],1,'Those 30 people already chose a mug. Perhaps they met a delivery price that they did not expect. Look at your own phone and find out.')]),
 ('Apps: every one has a price',[
  p('An app may cost money, slow the page and read customer data. Ask four questions:'),
  ol('What problem does it solve, in one sentence?','Can the shop already do this?','What does it cost in a year?','What data does it want to see?'),
  p('Once a month, list the apps. Ask Hannah about each one that nobody can explain.')]),
 ('Keep the shop safe',[
  ul('Two-step login for everyone who works there.','Each person has their own account, with only the rights they need.','When someone leaves, remove their access on the same day.','‘Your store will be closed, click here’ is almost always a trick. Go to the shop by typing its address yourself.'),
  Q('An email from ‘Shopfy Support’ asks you to log in within one hour. What now?',['Log in quickly','Do not click. Open the shop yourself, and tell Hannah','Answer and ask who they are'],1,'Hurry and a strange spelling are the two signs. If there is a real problem, you will see it inside the shop.')]),
 ('The weekly report',[
  X('Clay Lane, week 10\nSold: 18 orders, $540\nBest: blue mug (9)\nStuck: 2 parcels in customs, both customers know\nRuns out soon: sand bowl, about 8 days\nI would like to: show delivery costs on the product page\nI need from you: yes or no by Tuesday'),
  p('Seven lines. Hannah can read it with clay on her hands.')]),
 ('Do it: your report',[
  ol('Use the numbers above, or the ones from your test orders.','Work out the conversion rate and the average order value: $540 ÷ 18 = $30.','Choose the weakest step and one change.','Write the seven lines.')]),
],'A report in seven lines that ends in one question the owner can answer with yes or no.'),

P('Capstone and Career','WEEKS 7–8','Finish the Open Shop, write its handbook, and use both to find your first client.','The Open Shop, in one link',[
 ('THE CAPSTONE: The Open Shop',[
  T(['Piece','What it holds','From'],['The shop','Ten products, collections, pages','Parts 2 and 3'],['The order book','Five handled orders with notes','Part 4'],['The stock sheet','Turns red in time','Part 5'],['The reply book','Ten answers','Part 6'],['The campaign','Three emails, one offer with its sum','Part 7'],['The report','Seven lines and a decision','Part 8'],['The handbook','How to run the shop for one week without you','All']),
  p('The handbook is what an owner pays for. It shows that you think about the day when you are not there.')]),
 ('Record a two-minute tour',[
  ol('Open the shop on your phone and record the screen.','Show one product, one order, one reply and the report.','Say what you decided, and why.','Put the video, the shop pictures and the handbook in one document that anyone with the link can read.'),
  W('Say clearly that Clay Lane is a practice shop. Nobody minds. Pretending it is a client would cost you the job.')]),
 ('Finding the work',[
  p('Search for: <em>Shopify assistant</em>, <em>e-commerce virtual assistant</em>, <em>product listing</em>, <em>order processing</em>, <em>store manager</em>. Small brands on Instagram also need help before they know the job’s name.'),
  Q('An owner asks you to upload 200 fake reviews. What do you do?',['Do it, it is only typing','Say no, and offer to set up a review request for real buyers','Ask for more money'],1,'Fake reviews cheat buyers and are against the law in many places. The honest version is also a service that you can sell.')]),
 ('A first message with a gift in it',[
  X('Hi Laura,\nI tried to buy the green scarf on my phone. The delivery price only appears on the last step, so I nearly left.\nI made a small picture of how it could look on the product page: [link]\nI look after Shopify stores: products, orders, customers and a weekly report. Here is a shop I built to show how I work: [link]\nWould a two-week trial help you?'),
  p('You found a real problem, you gave something, and you asked for something small.')]),
],'The Open Shop opens from one link, someone else can run it for a day with your handbook, and you have sent five messages that each contain one useful thing.'),

P('Cheat Sheets','REFERENCE','Products, orders and numbers on three small pages.','Always open in a second tab',[
 ('Products on one page',[
  ul('Title: what it is, size, colour.','Description: what, how it feels, the worry, when it leaves.','Photos: whole, in a hand, from above, close.','Own code, true stock, correct weight, alt text.','Look at it on a phone.')]),
 ('Orders and customers on one page',[
  T(['Problem','First step'],['Address looks wrong','Hold it, and ask today'],['Strange big order','Fraud notes, then the owner'],['Broken','Sorry, two choices, a note'],['Late','Find the parcel before you answer'],['Above my limit','‘I will ask and answer by…’'])]),
 ('Numbers on one page',[
  X('Conversion rate      = orders ÷ visits × 100\nAverage order value  = sales ÷ orders\nOrder again at       = sold per day × days to arrive + extra\nLeft per sale        = price − making − postage − fees − adverts'),
  p('Find the weakest step. Change one thing. Look again next week.')]),
],None),

P('Study Plan','STUDY PLAN','A week-by-week plan at about one hour a day, with one rest day.','Your week-by-week schedule',[
 ('The plan',[
  T(['Week','Read','Make'],['1','Parts 0 and 1, begin 2','The order map, the first four products'],['2','Finish Part 2, begin 3','Ten products'],['3','Finish Part 3, begin 4','A shop that a stranger can use'],['4','Parts 4 and 5','Five orders, the stock sheet'],['5','Part 6','The reply book'],['6','Part 7, begin 8','Three emails, one campaign'],['7','Finish Part 8, begin 9','The weekly report, the handbook'],['8','Part 9','The Open Shop and five messages'])]),
 ('If you fall behind',[
  ul('Keep Parts 4 and 6. Orders and customers are what owners worry about.','Your free trial has an end date. Take screenshots of everything as you go.','A short day? Improve one product page.'),
  Q('Fifteen minutes left today. What helps most?',['Try five new themes','Open the shop on your phone and fix one thing that annoys you','Read about dropshipping'],1,'Small repairs, seen through a customer’s eyes, are the job itself.')]),
],None),
]
