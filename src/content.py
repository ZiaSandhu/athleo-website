"""Every word on the Athleo site, in one place.

Sources, and nothing else (Ali, 17 Dec 2026: "don't misinform the portfolio"):
  - the approved Athleo page on optimaventures.ae (src/parts/40_athleo.html in optimaventures_v2)
  - goathleo.com (the old product site), read on 17 Dec 2026
  - Ali's answers on 17 Dec 2026:
      AI Assistant: live; answers questions and gives reports, creates and updates records, sends broadcasts and
      reminders, writes development reviews for coaches; used by owners and managers (web console) and coaches
      (coach app); always asks before it changes or sends anything.
      Court booking, promotions, MVP awards and white label are all live.
      No app screens anywhere (as for Optima CRM). WhatsApp +971 50 875 0960.
  - the Athleo feature list, December 2026 (Athleo-Features-Dec-2026.pdf, sent by Ali on 18 Dec 2026): every feature
    built and in the product today, in eight areas and six apps and portals. Ali: update the site to match, without
    marking anything new. Where it differs from the 17 Dec answers, the list wins (Ali, 18 Dec: "you decide"):
      the AI Assistant answers questions from the academy's live data in the web admin and the admin app, only sees what
      the person asking may see, and can be connected to outside AI apps. The site no longer says it changes records,
      sends messages, writes reviews or runs in the coach app.
Rules: plain English, no dashes as connectors, no numbers or results we cannot back up, no faces in photos.
"""

WA = '971508750960'
WA_SHOW = '+971 50 875 0960'
EMAIL = 'info@optimaventures.ae'
PLAY = 'https://play.google.com/store/apps/details?id=com.optimageeks.academyPro'
PRIVACY = '#privacy-policy'  # our own legal pages, built from src/legal.py
TERMS = '#terms'


# ---------- home ----------
HERO = dict(
    eb='Sports academy software for the UAE',
    h1='Just ask.<br> <em>Athleo does<br> the admin.</em>',
    lead='You get back to coaching. Athleo is the academy app for any sport, from football and swimming to padel and martial arts: families, fees, training, tournaments, court booking and your shop in one place, in English and Arabic, with an AI Assistant built in.',
    # The hero reel: one sport at a time behind the words, each with one thing Athleo just did for it.
    # (sport, photo, how the photo zooms (transform origin), card icon, card label, card line, card note)
    reel=[('Football', 'hero-pitch-night', '60% 55%', 'coin', 'Fees', 'Monthly fee paid', 'By card or bank transfer'),
          ('Basketball', 'hero-basketball', '66% 70%', 'cast', 'Broadcast', 'Saturday moved to court 2', 'Every family told at once'),
          ('Swimming', 'hero-swimming', '70% 50%', 'check', 'Attendance', 'Marked at the poolside', 'Parents see it straight away'),
          ('Tennis', 'hero-tennis', '68% 48%', 'spark', 'AI Assistant', 'Who hasn\u2019t paid?', 'Answered from your live data'),
          ('Padel', 'hero-padel', '66% 40%', 'court', 'Court booking', 'Court booked and paid', 'Online, with no app to download'),
          ('Athletics', 'hero-athletics', '75% 60%', 'chart', 'Progress', 'Skill assessment saved', 'Measured the same way every time'),
          ('Cricket', 'hero-cricket', '64% 60%', 'trophy', 'Tournament', 'Consent given', 'And the fee paid in the app')],
)

# Ali's list, 17 Dec 2026 (hockey from his earlier message). "motorcade" waits for Ali to confirm what he meant.
ALL_SPORTS = ['Football', 'Basketball', 'Tennis', 'Padel', 'Pickleball', 'Badminton', 'Swimming', 'Cricket', 'Baseball', 'Volleyball',
              'Rugby', 'Hockey', 'Athletics', 'Gymnastics', 'Martial arts', 'Karate']
SPORTS = dict(
    eb='Any sport',
    h2='Built for <em>the way you train</em>',
    lead='Squads by age group, classes by level, or courts rented by the hour: groups, sessions, venues and fees follow the way your sport runs.',
    # One photo card for every sport on Ali's list, in his order.
    tiles=[('Football', 'football-aerial-tile', 'Squads by age group, every pitch in one calendar.'),
           ('Basketball', 'basketball-hoop', 'Teams, court times and season stats for every player.'),
           ('Tennis', 'tennis-ball', 'Lessons on every court, and free hours booked online.'),
           ('Padel', 'padel-court', 'Courts booked and paid online, next to your coaching.'),
           ('Pickleball', 'pickleball-paddles', 'Group lessons, and courts rented out by the hour.'),
           ('Badminton', 'badminton-court-tile', 'Coaching on your courts, and spare hours rented out.'),
           ('Swimming', 'swimming-pool', 'Groups by level, with attendance marked poolside.'),
           ('Cricket', 'cricket-ball-tile', 'Nets and match days in one calendar.'),
           ('Baseball', 'baseball-balls', 'Teams by age, with practice and game days in one place.'),
           ('Volleyball', 'volleyball-sand', 'Squads, training times and tournament entries in the app.'),
           ('Rugby', 'rugby-posts', 'Age group squads, and parent consent for every tournament.'),
           ('Hockey', 'hockey-goal-tile', 'Training and match days, with attendance marked pitch side.'),
           ('Athletics', 'athletics-track', 'Training groups by age, and every athlete\u2019s progress.'),
           ('Gymnastics', 'gymnastics-rings', 'Classes by age and level, with progress parents can see.'),
           ('Martial arts', 'martial-arts-mats', 'Classes, progress reviews and MVP awards in one place.'),
           ('Karate', 'karate-belt', 'Classes by age and belt, with monthly fees paid in the app.')],
    more='Coach something else? We set Athleo up for it too. <a class="go" href="#contact">Tell us your sport</a>',
)

AI = dict(
    eb='AI Assistant \u00b7 built in',
    h2='Ask about your academy <em>in plain words</em>',
    lead='Athleo\u2019s AI Assistant is in the web admin and the admin app. Ask it a question the way you would ask a colleague, and it answers from your academy\u2019s own live data.',
    hl='No reports to build and no lists to filter: ask, and the answer is there.',
    who=[('web', 'At the desk', 'In the web admin'), ('phone', 'On the go', 'In the admin app')],
    do_h='Ask about families and fees',
    do=[('coin', 'Fees', 'Who hasn\u2019t paid this month?'),
        ('lead', 'Enrollment', 'Which enrollment requests are still waiting?')],
    report_h='Ask about training',
    report=[('users', 'Groups', 'Which groups are full?'),
            ('check', 'Attendance', 'Which players missed the last two sessions?')],
    chat=[('you', 'Which groups are full?', 0),
          ('ai', 'The under 10 Saturday group and the girls under 14 group are full. The under 12 Tuesday group still has places.', 0),
          ('you', 'Who hasn\u2019t paid this month?', 0),
          ('ai', 'Five families still owe this month\u2019s fee. Here they are, with what each one owes and when they were last reminded.', 0)],
    points=[('spark', 'Your live data', 'Answers come from your academy\u2019s own records, as they are right now.'),
            ('shield', 'Safe by design', 'It only sees what the person asking is allowed to see, and each academy\u2019s data is kept separate.'),
            ('link', 'Connect other AI apps', 'Personal connections let the AI tools you already use read your academy\u2019s data securely.'),
            ('pin', 'Hosted in the UAE', 'Your academy\u2019s records are kept on servers in the UAE, and they belong to you.')],
)

# the drag comparison: the words are the approved ones from the company site
FAMILIAR = dict(
    eb='Sound familiar?',
    h2='Group chats, paper registers <em>and fees on a spreadsheet?</em>',
    lead='Drag the handle to see the same week with Athleo.',
    before=['Is training on today?', 'Which court are we on?', 'Sorry, I will send the fee tomorrow', 'Was my son at training on Tuesday?'],
    after=[('coin', 'Fees', 'Paid by card or transfer'), ('cal', 'Saturday', 'Moved to pitch 2, everyone told'), ('check', 'Attendance', 'Marked, parents see it'), ('trophy', 'Tournament', 'Consent and fee in the app')],
    pairs=[('Families ask in group chats if training is on.', 'Every session, venue and court is in the app.'),
           ('Fees are chased one parent at a time.', 'Fees are created every month, and parents who owe get a reminder.'),
           ('Transfer screenshots arrive on different phones.', 'Parents pay by card or upload the transfer receipt, and you approve it.'),
           ('Attendance is kept on paper.', 'Coaches mark it on their phone, and parents see it straight away.'),
           ('Tournament consent and fees come on paper and in cash.', 'Parents give consent and pay in the app.'),
           ('Court bookings come by phone.', 'Customers book and pay online.')],
)

# a month at the academy, hand to hand
MONTH = dict(
    eb='Hand to hand',
    h2='One month at the academy, <em>without the chasing</em>',
    lead='Follow one player through a month. Press a moment to jump to it.',
    steps=[('Parent', 'lead', 'Family joins', 'The parent applies from your link on their phone, adds the details, documents and consents, and you approve the request.'),
           ('Athleo', 'coin', 'Fee created', 'This month\u2019s fee is created for every plan, with sibling discounts applied, and parents with a fee due get a reminder.'),
           ('Parent', 'card', 'Fee paid', 'By card in the app, or by bank transfer with a receipt that you approve.'),
           ('Owner and AI Assistant', 'spark', 'Month checked', 'You ask the AI Assistant who still owes this month, and it lists them from your live data.'),
           ('Owner', 'cast', 'Plans change', 'One broadcast tells every family in the group about the new pitch, in their app.'),
           ('Coach', 'check', 'Attendance marked', 'The coach checks in, then marks present, late, absent or excused from the side of the pitch. Parents see it straight away.'),
           ('Coach', 'doc', 'Review written', 'The coach writes the term\u2019s development review with skill ratings, and the family gets it as a clean report.'),
           ('Parent and player', 'trophy', 'Tournament day', 'Consent given and the fee paid in the app, and the fixture is on the player\u2019s phone.')],
)

BENEFITS = dict(
    eb='What Athleo does for you',
    h2='Everything your academy runs on, <em>in one place</em>',
    lead='The main parts, and what they change for your team. The full tour comes with your demo.',
    cards=[('lead', 'Families join with one link', 'Parents apply online from your link, add the details, documents and consents, and you approve each request.', ['Enrollment', 'Onboarding', 'Consents']),
           ('coin', 'Fees without the chasing', 'Fees are created on schedule with discounts applied, families who owe get a reminder, and they pay by card or transfer.', ['Automatic fees', 'Reminders', 'Memberships']),
           ('cal', 'One calendar, one message', 'Every group and session with its venue and coach, and one broadcast to every family when plans change.', ['Groups', 'Broadcasts', 'Notifications']),
           ('check', 'Attendance from the pitch side', 'Coaches check in and mark attendance in seconds, and parents tell you about an absence from the app.', ['Coach check in', 'Absence notices']),
           ('chart', 'Every player\u2019s progress', 'Development reports, skill assessments and match stats, with MVP awards that families can see.', ['Reports', 'Skill assessments', 'MVP awards']),
           ('trophy', 'Tournaments, start to finish', 'Categories, fixtures, results and standings that parents and players follow live in the app.', ['Fixtures', 'Standings', 'Consent']),
           ('court', 'Courts rented by the hour', 'The public books and pays by card from your own booking page, at the peak and off peak prices you set.', ['Booking page', 'Price rules', 'VAT invoices']),
           ('bag', 'An academy shop', 'Kits, balls and equipment sold at the desk and in the parent app, with stock kept for each location.', ['Point of sale', 'Stock', 'Parent app orders']),
           ('target', 'Promotions that fill sessions', 'Offers and announcements in the apps, and trial sessions that turn new players into members.', ['Promotions', 'Trial players'])],
)

ROLES = dict(
    eb='Five roles',
    h2='Everyone sees <em>what they need</em>',
    lead='Owners, managers, coaches, parents and players each have their own app or view, in English or Arabic.',
    # (icon, role, where they work, one line, what they see). Every item comes from the apps list in APPS below.
    cards=[('key', 'Owners and directors', 'Web admin and admin app', 'Today at a glance, at the desk or on the go, and what needs attention.',
            ['Sessions and attendance', 'Fees and who still owes', 'Enrollment requests', 'The shop and venue booking', 'Reports', 'The AI Assistant']),
           ('branch', 'Managers', 'Web admin and admin app', 'The day to day running of their branch, with access set by their role, down to each action.',
            ['Their branch at a glance', 'Fees', 'Enrollment requests', 'Broadcasts', 'Venue bookings', 'The AI Assistant']),
           ('whistle', 'Coaches', 'Coach app', 'Everything for today\u2019s training, from the side of the pitch.',
            ['Today\u2019s schedule', 'Check in and attendance', 'Team rosters', 'Player stats', 'Development reviews', 'Tournaments']),
           ('users', 'Parents and families', 'Parent app', 'All their children in one place, from the schedule to the shop.',
            ['Schedule and attendance', 'Progress reports', 'Fees and payments', 'Tournaments and consents', 'Absence notices', 'The gallery and the shop']),
           ('ball', 'Players', 'Player app', 'Older children can have their own login, which the parent controls.',
            ['Their calendar', 'Their attendance', 'Their stats', 'Their profile'])],
)

APPS = dict(
    eb='Web and mobile',
    h2='A web admin for the office, <em>apps for everyone else</em>',
    lead='Everything stays in step between the office, the coaches, the families and the public.',
    cards=[('web', 'Web admin', 'Any browser', 'Players, families, groups, sessions, fees, the shop, venue booking, reports, settings and the AI Assistant.'),
           ('key', 'Admin app', 'iPhone and Android', 'For owners and managers on the go: the dashboard, fees, enrollment requests, broadcasts, venue bookings and the AI Assistant.'),
           ('whistle', 'Coach app', 'iPhone and Android', 'Today\u2019s schedule, attendance, team rosters, player stats, development reviews and tournaments.'),
           ('home', 'Parent app', 'iPhone and Android', 'Schedule, attendance, fees and payments, reports, tournaments, the gallery, consents, absence notices and the shop.'),
           ('ball', 'Player app', 'iPhone and Android', 'Each player\u2019s own calendar, attendance, stats and profile.'),
           ('court', 'Booking page', 'Any browser', 'The public books and pays for a court online, and can see or cancel their bookings.')],
    trust=[('pin', 'Hosted in the UAE'), ('lock', 'Your data belongs to you'), ('globe', 'English and Arabic'), ('brand', 'Your own branded app')],
)

STEPS = dict(
    eb='Getting started',
    h2='Set up with you <em>by our Dubai team</em>',
    steps=[('Walkthrough', 'Your academy, then a quote in AED.'),
           ('Setup', 'Players brought in from your spreadsheet, with groups and fees set up.'),
           ('Training', 'Coaches and the office ready before families join.'),
           ('Go live', 'Families invited, with our Dubai team on call.')],
)

FAQ = [
    ('What does Athleo do?', 'Athleo runs the day to day of a sports academy: players and families, enrollment, fees and memberships, groups and attendance, player progress, tournaments, court booking, an academy shop and messages to families, with apps for owners, managers, coaches, parents and players.'),
    ('Which sports does Athleo work for?', 'Football, basketball, tennis, padel, pickleball, badminton, swimming, cricket, baseball, volleyball, rugby, hockey, athletics, gymnastics, martial arts and karate, and any other sport you coach. Groups and sessions are set up the way your academy trains.'),
    ('What can the AI Assistant do?', 'You ask it about your academy in plain words, such as \u201cWho hasn\u2019t paid this month?\u201d or \u201cWhich groups are full?\u201d, and it answers from your academy\u2019s own live data. It is in the web admin and the admin app, and it only sees what the person asking is allowed to see. With a personal connection, the AI tools you already use can read your academy\u2019s data securely.'),
    ('Is Athleo in Arabic?', 'Yes. The whole platform works in English and Arabic, with a full right to left layout in Arabic.'),
    ('How do parents pay?', 'By card in the app, or by bank transfer: parents see your bank details and upload the receipt for you to approve. At the desk you record cash, card or transfer.'),
    ('Do families with more than one child get one view?', 'Yes. Parents see all their children in one place, and sibling discounts are applied for you.'),
    ('How do coaches mark attendance?', 'From today\u2019s session in the app: present, late, absent or excused for each player, or the whole group at once. Parents see it straight away, and they can tell you in advance when a child will miss a session.'),
    ('Can we send urgent messages to every family?', 'Yes. Broadcasts go to everyone, a group or selected families, with types for cancellations, venue changes and safety alerts, and there is an emergency broadcast button on the dashboard.'),
    ('Can we run more than one branch?', 'Yes. You can work in one branch or see all of them together, with ready made and custom roles that set what each person can do.'),
    ('Can the app carry our academy\u2019s brand?', 'Yes. Your academy\u2019s name, logo and colours are across the web, the apps and emails, and Athleo is also available as your academy\u2019s own branded app.'),
    ('Can we rent out our courts?', 'Yes. The public books and pays by card from your own booking page, without downloading an app, at the peak and off peak prices you set. Bookings taken in other booking apps can be kept in step with your calendar.'),
    ('Can we sell kit and equipment?', 'Yes. The academy shop has products with sizes and colours, stock for each location and a till for the desk, where you take cash or card or add the item to the family\u2019s fees. Parents can also order from the parent app.'),
    ('Where is our data kept?', 'Athleo is hosted in the UAE. Your data belongs to you, each academy\u2019s data is kept separate, and people only see what their role allows. Requests to the AI Assistant are worked out by OpenAI and Anthropic. Our Privacy Policy has the details.'),
    ('Which devices does it run on?', 'iPhone, Android and the web: an admin app, a coach app, a parent app and a player app, the web admin for the office, and a booking page for the public.'),
    ('Do you set it up for us?', 'Yes. Our Dubai team brings in your players and families from Excel or CSV, sets up your groups and fees, and shows your coaches how it works before you go live. Short how to guides are built into the admin too.'),
    ('How is it priced?', 'It depends on which parts you use and the size of your academy. Book a demo and we will send you a quote in AED.'),
]

CTA = dict(h2='See Athleo with <em>your own academy</em>', p='A short walkthrough built around your sports, groups and fees, then a quote in AED.')

# ---------- features page (the detail) ----------
FEATURES_HERO = dict(eb='Inside Athleo', h1='Everything your academy <em>runs on, in detail</em>',
                     lead='Every part of Athleo, what it does and what it includes. Jump to yours.')
# Every part shows a drawing (feature_art.py), four short points, and an "Everything in ..." panel.
# seo: paragraphs for search engines. They sit in that panel, which opens on a click and is read by Google.
# Add plain sentences, for example: seo=['Athleo handles monthly fees for sports academies in Dubai ...'].
AREAS = [
    dict(id='families', tab='Families', icon='users', eb='Players and families', h2='Every family, <em>in one place</em>',
         lead='Players, parents and guardians together, from the first online application to the consents you need.',
         pts=[('link', 'Online enrollment link'), ('doc', 'Onboarding with documents'), ('check', 'Consent requests'), ('users', 'One account per person')],
         seo=[],
         flow=[('Link shared', 'Your enrollment link, sent to new families'), ('Parent applies', 'Online, on their phone'), ('Request approved', 'By you, in enrollment requests'),
               ('Onboarding', 'Details, documents and consents, step by step'), ('Player ready', 'In a group, with a coach')],
         inc=[('Player profiles', 'Photo, age group, groups, coach, status, enrollment date, attendance, stats and reports.'),
              ('Families and guardians', 'Parents with their children, a second guardian, app access and what the family owes, in one row.'),
              ('Online enrollment', 'Share a link, parents apply online, and the request waits for your approval.'),
              ('Digital onboarding', 'A step by step guide for new families: details, documents and consents, in the app or on the web.'),
              ('Adult players', 'Adults register as their own family, and older children can have their own login, which the parent controls.'),
              ('Trial players', 'Book trial players into a session, and make them members in one step when they join.'),
              ('Consent requests', 'Photo, travel or medical consent, sent to the right guardian and followed until they answer.'),
              ('Photo approvals', 'Profile photos from families are checked by the academy before they show.'),
              ('Import from a spreadsheet', 'Bring players and families in from Excel or CSV when you move to Athleo.'),
              ('No duplicate accounts', 'One person, one account: an existing parent, coach or player is found by phone or email and linked.')]),
    dict(id='fees', tab='Fees', icon='coin', eb='Fees and money', h2='Fees paid on time, <em>without the chasing</em>',
         lead='Monthly, term or one off fees created on schedule, reminders to the families who owe, and payment by card or transfer.',
         pts=[('card', 'Card, cash or transfer'), ('bell', 'Reminders in one tap'), ('users', 'Memberships you can freeze'), ('doc', 'VAT invoices')],
         seo=[],
         flow=[('Family joins', 'With your link, approved by you'), ('Fee created', 'On schedule, with discounts applied'), ('Reminder', 'One tap or in bulk, with a record'),
               ('Payment', 'By card, or a transfer receipt in the app'), ('Approved', 'You check the receipt and approve it'), ('Up to date', 'Paid, overdue or needs action')],
         inc=[('Fees', 'Monthly, term or one off, each with a due date.'), ('A clear status', 'Overdue, not due yet, paid or receipt to check, with a list of what needs action.'),
              ('Automatic fees', 'Created on schedule for every plan.'), ('Discounts', 'Sibling and other discounts applied for you.'),
              ('Reminders', 'One tap or in bulk, with a record of who was reminded.'), ('Payments', 'Parents pay by card in the app, and you record cash, card or transfer at the desk.'),
              ('Transfer receipts', 'Parents see your bank details, upload the receipt, and you approve it.'), ('Memberships and plans', 'Members can freeze their own plan for holidays or injury.'),
              ('VAT invoices', 'Tax invoices with your VAT details where they are needed.'), ('Petty cash', 'A cash box for each branch, with receipts, approvals, top ups and a full history.')]),
    dict(id='schedules', tab='Schedules', icon='cal', eb='Groups, schedules and messages', h2='One calendar, <em>one message to everyone</em>',
         lead='Groups by sport and age with their days, times, venues and coaches, and one message to every family when plans change.',
         pts=[('cal', 'Groups and schedules'), ('check', 'Checks for coach clashes'), ('cast', 'Broadcasts and notifications'), ('chat', 'WhatsApp and email')],
         seo=[],
         flow=[('Session planned', 'Group, venue, court and time'), ('In everyone\u2019s app', 'Parents and players see the schedule'), ('Plans change', 'A session is cancelled or moved'),
               ('Broadcast', 'Cancellation, venue change or safety alert'), ('Everyone told', 'Every family in the group, at once')],
         inc=[('Groups', 'By sport and age, with training days, times, venue and coaches.'), ('Built in checks', 'Coach clashes, missing coaches and missing schedules are flagged.'),
              ('Session calendar', 'By month, week, day or as a list.'), ('Broadcasts', 'To everyone, a group or selected families, with a sent history.'),
              ('Kinds of broadcast', 'General, cancellation, venue change and safety alert.'), ('Emergency broadcast', 'One button on the dashboard.'),
              ('Notifications', 'For sessions, fees, results and news, and each family chooses what it gets.'),
              ('WhatsApp and email', 'Sign in codes, reminders and invites by WhatsApp, and emails in your academy\u2019s look.'),
              ('Gallery', 'Photos from training and events, shared with families.')]),
    dict(id='attendance', tab='Attendance', icon='check', eb='Sessions and attendance', h2='Attendance marked <em>from the side of the pitch</em>',
         lead='Coaches check in and mark attendance from today\u2019s session, parents see it straight away, and you see which sessions are not marked yet.',
         pts=[('check', 'Four statuses'), ('clock', 'Coach check in'), ('bell', 'Absence notices'), ('star', 'Rates and streaks')],
         seo=[],
         flow=[('Session starts', 'The coach checks in on arrival'), ('Coach marks', 'Present, late, absent or excused'), ('Parents see it', 'Straight away, in the app'),
               ('Streaks update', 'Each player\u2019s rate and streak'), ('You see trends', 'Attendance across the academy')],
         inc=[('Four statuses', 'Present, late, absent or excused.'), ('Mark all', 'Mark the whole group at once, then change the few who differ.'),
              ('Coach check in', 'Coaches check in when they arrive, so you know sessions started on time.'), ('Not marked yet', 'The sessions still waiting for attendance.'),
              ('Absence notices', 'Parents tell you from the app that a child will miss a session.'), ('Visiting players', 'A player can join another group\u2019s session for the day and is counted correctly.'),
              ('Personal training', 'Packs of private sessions, with sessions used, sessions left and the expiry date.'),
              ('Parent view', 'Every session their child attended or missed.'), ('Rates and streaks', 'Each player\u2019s attendance rate, and how many sessions in a row they have attended.'),
              ('Academy trends', 'Attendance across the academy.')]),
    dict(id='progress', tab='Progress', icon='chart', eb='Progress, reports and MVP awards', h2='Every player\u2019s progress, <em>in one place</em>',
         lead='Coach reviews, skill ratings and match stats, shared with parents as a clean report, with appreciations and MVP awards that families can see.',
         pts=[('pen', 'Development reports'), ('target', 'Skill assessments'), ('chart', 'Match stats'), ('star', 'MVP awards')],
         seo=[],
         flow=[('Session', 'The coach records stats'), ('Report cycle', 'The coach writes a development review'), ('Stats', 'Season totals and per game averages'),
               ('Recognition', 'Appreciations and MVP awards'), ('Next match', 'In the player\u2019s app')],
         inc=[('Development reports', 'Coach reviews and skill ratings, shared with parents as a clean report to print or keep as a PDF.'),
              ('Skill assessments', 'Skill checks for each sport, so progress is measured the same way every time.'),
              ('Match stats', 'Recorded by the coach from the session.'), ('Season totals', 'Or switch to per game averages.'),
              ('Appreciations', 'Celebrate a player\u2019s effort and progress.'), ('MVP awards', 'Players of the week or the month, which families see in the app.'),
              ('Player home', 'Next match, streak and progress when they open the app.'), ('Parent view', 'Each child\u2019s sessions and progress in one place.')]),
    dict(id='tournaments', tab='Tournaments', icon='trophy', eb='Tournaments', h2='Fixtures, results and standings, <em>live in the app</em>',
         lead='Categories, rosters, fixtures, results and standings that parents and players follow live, with parent consent in the app.',
         pts=[('users', 'Categories and rosters'), ('check', 'Parent consent'), ('trophy', 'Fixtures and results'), ('chart', 'Live standings')],
         seo=[],
         flow=[('Create', 'Dates, venue and sport'), ('Categories and rosters', 'Squads by age group'), ('Consent and fees', 'Parents say yes and pay in the app'),
               ('Fixtures', 'Opponent, time and venue for every match'), ('Results', 'Recorded as the tournament runs')],
         inc=[('All your tournaments', 'Upcoming and completed, with past ones archived.'), ('Categories', 'Squads by age group.'), ('Rosters', 'Who is playing in each squad.'),
              ('Parent consent', 'Given in the app, so you see who has said yes.'), ('Tournament fees', 'Paid in the app.'), ('Fixtures', 'Opponent, time and venue for every match.'),
              ('Results and standings', 'Recorded as the tournament runs, and followed live by parents and players.'), ('A guide built in', 'Step by step help for setting up a tournament.')]),
    dict(id='courts', tab='Courts', icon='court', eb='Venue and court booking', h2='Rent the hours <em>you are not training</em>',
         lead='Your own booking page, where the public picks a court and a time and pays by card, with the prices, rules and reports you set.',
         pts=[('web', 'Your own booking page'), ('coin', 'Peak and off peak prices'), ('cal', 'Calendar and list'), ('chart', 'Usage and reports')],
         seo=[],
         flow=[('Booking page', 'Your own link, no app needed'), ('Choose', 'Venue, court and time'), ('Pay', 'By card, with VAT shown in the total'),
               ('In your calendar', 'Next to your training sessions'), ('Change of plan', 'Customers manage or cancel their booking')],
         inc=[('Venues and courts', 'Courts or pitches with opening hours, closures and booking limits.'), ('Your booking page', 'The public books and pays by card from your own link, with no app to download.'),
              ('Manage or cancel', 'Customers see their bookings and can cancel them.'), ('Prices and price rules', 'Peak and off peak, by day and time, previewed before you save.'),
              ('Court layout', 'A picture of your courts to pick from.'), ('Calendar and list', 'Every booking by court and time, and bookings added at the desk.'),
              ('Usage and alerts', 'How busy each court is, with alerts on quiet times.'), ('Sync with other booking apps', 'Your calendar stays in step with bookings taken elsewhere.'),
              ('Reports and VAT invoices', 'Revenue and booking reports, and a tax invoice for each booking.')]),
    dict(id='shop', tab='Shop', icon='bag', eb='The academy shop', h2='Kits and equipment, <em>sold at the desk and in the app</em>',
         lead='Kits, balls and equipment with their sizes and stock, a fast till for the desk, and orders from the parent app.',
         pts=[('bag', 'Products with sizes'), ('box', 'Stock for each location'), ('card', 'A till for the desk'), ('phone', 'Orders in the parent app')],
         seo=[],
         flow=[('Product added', 'Sizes, colours, photos, price and VAT'), ('In stock', 'For each venue or store'), ('Sold', 'At the desk or in the parent app'),
               ('Paid', 'Cash, card or added to the family\u2019s fees'), ('Restocked', 'Low stock alert and reorder list')],
         inc=[('Products and sizes', 'One product with its sizes and colours, photos, prices and VAT.'), ('Stock for each location', 'Deliveries, adjustments and transfers between locations.'),
              ('Reorder and suppliers', 'Low stock alerts, suppliers and reorder lists.'), ('Point of sale', 'Product tiles, a size picker, barcode scanning and a basket with VAT.'),
              ('Ways to pay', 'Cash with change, card, or added to the family\u2019s fees.'), ('Orders and reservations', 'Reserve items for a family, send a payment link and follow every order.'),
              ('Shop in the parent app', 'Parents browse, add to the cart and order.'), ('Shop reports', 'Sales, best sellers and the value of your stock.')]),
    dict(id='promotions', tab='Promotions', icon='target', eb='Promotions and campaigns', h2='Fill sessions, <em>bring in new families</em>',
         lead='Offers and announcements in the apps, trial sessions for new players, and one link to enroll.',
         pts=[('target', 'Offers and campaigns'), ('link', 'One enrollment link'), ('users', 'Trial players'), ('lead', 'You approve each family')],
         seo=[],
         flow=[],
         inc=[('Promotions', 'Offers and campaigns to fill sessions and bring in new families.'), ('In app campaigns', 'Announcements and offers shown in the apps.'),
              ('Enrollment link', 'New families apply with one link.'), ('Trial players', 'Book a trial into a session, and make the player a member in one step.'),
              ('Sibling discounts', 'A discount for brothers and sisters.')]),
    dict(id='academy', tab='Academy', icon='branch', eb='Dashboard, branches and your brand', h2='Run the whole academy <em>from one place</em>',
         lead='Today at a glance, one branch or many, in English or Arabic, under your academy\u2019s own name and colours.',
         pts=[('chart', 'Dashboard'), ('branch', 'One branch or many'), ('brand', 'Your own branded app'), ('lock', 'Roles and audit log')],
         seo=[],
         flow=[],
         inc=[('Dashboard', 'Today at a glance: sessions, attendance, fees, requests and what needs attention.'),
              ('Revenue overview', 'Collected against expected, month by month, with your collection rate.'),
              ('Branches', 'Switch between them, or see all of them at once.'), ('Roles and permissions', 'Ready made roles and your own custom roles, down to each action.'),
              ('Audit log', 'Who changed what, and when.'), ('Your brand', 'Your academy\u2019s name, logo and colours across the web, the apps and emails.'),
              ('Your own branded app', 'Athleo can also be your academy\u2019s own app.'), ('English and Arabic', 'The whole platform in both languages, with a full right to left layout in Arabic.'),
              ('Tutorials', 'Short how to guides inside the admin.')]),
]

# Optional text at the foot of the Features page, for search engines. Shown only when paras has something in it.
FEATURES_SEO = dict(h2='', paras=[])

# ---------- book a demo ----------
CONTACT = dict(eb='Book a demo', h1='See Athleo with <em>your own academy</em>',
               lead='Tell us about your academy and our Dubai team will set up a walkthrough around your sports, groups and fees.',
               next=[('We reply', 'A person from our Dubai team contacts you to agree a time.'), ('Your demo', 'A walkthrough built around your own academy.'), ('Your quote', 'In AED, for the parts you use and the size of your academy.')],
               pricing_h='How pricing works', pricing_p='Athleo is priced by the parts you use and the size of your academy. After your demo we send a quote in AED, with no obligation.',
               sports=ALL_SPORTS + ['Multi-sport', 'Other'],
               sizes=['Up to 50', '51 to 150', '151 to 500', 'More than 500'])

PAGES = {
    'home': dict(path='', name='Home', t='Athleo | Sports Academy Software for the UAE',
                 d='Run your sports academy with Athleo: families, fees, training, tournaments, court booking and your shop, in English and Arabic, with an AI Assistant built in.'),
    'features': dict(path='features/', name='Features', t='Athleo Features | Fees, Attendance, Tournaments',
                     d='Every part of Athleo: families, fees, schedules and messages, attendance, progress, tournaments, court booking, the academy shop and branches.'),
    'contact': dict(path='book-a-demo/', name='Book a demo', t='Book a Demo of Athleo | Pricing in AED',
                    d='Book a demo of Athleo with our team in Dubai and get a quote in AED for your academy. WhatsApp +971 50 875 0960.'),
    # legal pages: the words are in src/legal.py, the same file as on optimaventures.ae and Optima CRM
    'privacy-policy': dict(path='privacy-policy/', name='Privacy Policy', og='home', t='Privacy Policy | Athleo',
                           d='How Athleo collects, uses and protects information on this website, in the Athleo apps, the web admin and the booking page.'),
    'terms': dict(path='terms/', name='Terms and Conditions', og='home', t='Terms and Conditions | Athleo',
                  d='The terms for academies that use Athleo, for the coaches, parents and players they invite, and for this website.'),
    'delete-account': dict(path='delete-account/', name='Delete your account', og='home', t='Delete your Athleo account | Athleo',
                           d='How to ask for your Athleo account, or your child\u2019s information, to be deleted from the Athleo apps and the web admin.'),
}
