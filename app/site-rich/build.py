#!/usr/bin/env python3
"""Builds the photo and content blocks added to brichaus.com pages. Run: python3 build.py <css-commit> -> blocks/
Each block goes in one Custom Code element in its own section, after the section named in AFTER."""
import os,sys
SHA=sys.argv[1] if len(sys.argv)>1 else 'main'
CSS=f'https://cdn.jsdelivr.net/gh/ldjacobs72-create/brichaus-ui-kit@{SHA}/app/site-rich/rich.css'
FIN='/post/hoa-monthly-financial-review';BUD='/post/hoa-annual-budget-report';TRANS='/post/hoa-management-transition-checklist'
LEASE='/post/problem-tenants-problem-leases-solution';FED='/post/fed-rate-hike-la-rental-property-value'
APT='6a3977f821502f4c61f65a2a/apartment-buildings.png','Balconies and a garden path between two residential buildings'
OFFICE='6b0471cf8b5100b36aafacbf/16501ventura.jpg','The Brichaus office building at 16501 Ventura Boulevard in Encino'
LA='6a61a00303e461bae0fa3b73/los-angeles-photos.png','Los Angeles skyline above the freeway at sunset'
BINDER='6b0ca1473abd6588553b0b10/hoa-board-resources-blog-cover.png','A board financial binder open on a desk'
BUDPIC='6b0345e9306ac2375188e71b/budget-report-blog.jpg','A printed monthly budget beside a laptop'
BOX='6b00a13017b3903898b42183/0001-8012426533441296710.jpg','Association records, binders and keys on a desk'
GAS='6b0f31c5d58dea3435eb4e73/d728b5c8-8676-41ca-89d2-ed005a4102e8.jpeg','A gas station canopy lit at night'
LARRY='6aadc309ff484614db382b5f/favorite-aragon-photo-larry-don-2026-09-18-29.jpeg','Larry Jacobs, founder and broker of Brichaus Group'
def im(p,w): return f'https://images.leadconnectorhq.com/image/f_webp/q_80/r_{w}/u_https://files.leadconnectorhq.com/file/{p[0]}'
def sec(cls,inner): return f'<section class="{cls}"><div class="w">\n{inner}\n</div></section>'
def head(eb,h,*ps): return f'<p class="eb">{eb}</p>\n<h2>{h}</h2>'+''.join(f'\n<p>{p}</p>' for p in ps)
def lk(t,u): return f'<a class="lk" href="{u}">{t}</a>'
def card(h,p,l=None,n=None): return '<li class="card">'+(f'<span class="num">{n}</span>' if n else '')+f'<h3>{h}</h3><p>{p}</p>'+(lk(*l) if l else '')+'</li>'
def pic(i,h,p,l): return f'<li class="card pic"><img src="{im(i,900)}" alt="{i[1]}" width="900" height="600" loading="lazy"><div><h3>{h}</h3><p>{p}</p>{lk(*l)}</div></li>'
def cards(*c,cls=''): return f'<ul class="cards {cls}">'+'\n'.join(c)+'</ul>'
def nums(*r): return cards(*[card(h,p,None,f'{i:02d}') for i,(h,p) in enumerate(r,1)])
def dates(*r): return '<dl class="dates">'+''.join(f'<div><dt>{a}</dt><dd><b>{b}</b>{c}</dd></div>' for a,b,c in r)+'</dl>'
def qa(*r): return '<div class="qa">'+''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q,a in r)+'</div>'
def split(inner,i,cls=''): return f'<div class="split"><div>{inner}</div><img class="{cls}" src="{im(i,1000)}" alt="{i[1]}" width="560" height="480" loading="lazy"></div>'
HOALAW='<p class="fine">This page is general information, not legal advice. Confirm current law with your association’s counsel.</p>'
RENTLAW='<p class="fine">This page is general information, not legal or tax advice. Confirm current law with your own attorney or tax advisor.</p>'
P={};AFTER={}
def page(k,after,*b): P[k]=b;AFTER[k]=after

page('home','section-idhGkNrXwf',
 sec('warm',head('Start here','What do you need managed?')+cards(
  pic(APT,'A rental property','Rent, repairs, notices and reporting for rental homes, small multifamily and apartment buildings, with a fee set by the work your property takes.',('Property management','/property-management')),
  pic(BOX,'An association','Accounting and compliance for a board that runs its own community, or full-service management under the board’s direction. Fees are published.',('HOA management','/hoa-management')),
  pic(LA,'A lender-held property','Registry, code and occupied-building work for lenders, servicers and receivers holding property in Los Angeles.',('Lender services','/lender-services')))),
 sec('light',head('Common questions','Before you call')+qa(
  ('Who will we deal with?','A broker. Larry Jacobs, a California licensed real estate broker, supervises every account and stays involved with the owners and boards Brichaus works for.'),
  ('Where do you work?','The San Fernando Valley, Glendale and Pasadena, from one office in Encino. If your property is somewhere else, ask. If we cannot serve it well, we will say so.'),
  ('What does management cost?','HOA fees are published by association size. A rental property gets its own proposal, because the fee depends on the work the property takes. The proposal is free and carries no obligation.'),
  ('What if we are not the right fit?','We tell you in the first conversation. If your property or association needs more than the published scope, you hear that before anyone signs.'))))

page('markets','section-market-detail-valley',
 sec('warm',head('What we do here','Three kinds of property, one office')+cards(
  pic(APT,'Rental property','Rental homes, small multifamily, apartment buildings, mixed-use and neighborhood retail.',('Property management','/property-management')),
  pic(BOX,'Associations','Accounting and compliance for self-managed boards, or full-service management.',('HOA management','/hoa-management')),
  pic(LA,'Lender-held property','Registry, code and occupied-building work for lenders, servicers and receivers.',('Lender services','/lender-services')))),
 sec('light',head('Common questions','Location questions owners ask')+qa(
  ('Why does the service area stop where it does?','Because someone has to be at the property when it matters. An inspection, a repair decision or a vendor meeting goes better in person, so we take work we can reach from Encino.'),
  ('My building is in the City of Los Angeles. Does that change the work?','Yes. City rules apply on top of state law. For the buildings we manage, we handle rent stabilization registration, code inspections and Los Angeles Housing Department compliance, and keep the records.'),
  ('My property is just outside the area. Should I still call?','Yes. Tell us where it is and what it is. We will say plainly whether we can manage it well.'),
  ('Can we meet at your office?','Yes, by appointment, at 16501 Ventura Blvd, Suite 400, in Encino.'))+RENTLAW))

page('valley','section-local-knowledge',
 sec('light',split(head('City of Los Angeles rentals','The city rules behind a Valley rental','A rental inside the City of Los Angeles answers to the Los Angeles Housing Department as well as the state. These are the programs an owner here meets first.')+lk('See residential management','/property-management/residential'),APT)
  +dates(('Rent stabilization','Generally, rentals first built on or before October 1, 1978','The rules reach duplexes, condominiums, townhomes and accessory units as well as apartment buildings. A single home that is the only residence on its parcel is generally outside them.'),
  ('Annual registration','No registration, no rent','For a covered property, the city says a landlord cannot legally collect rent until the annual registration fees are paid.'),
  ('Code inspection','Multifamily rentals, once every four years','The city inspects through its Systematic Code Enforcement Program, known as SCEP. Owners normally get 30 days’ written notice.'),
  ('Just cause','Newer buildings have rules too','A unit outside rent stabilization may still fall under the city’s Just Cause Ordinance.'))),
 sec('warm',head('Common questions','What Valley owners ask')+qa(
  ('How do I know whether my building is rent stabilized?','Start with the date it was first built and how many homes are on the parcel. The Los Angeles Housing Department can confirm the status of a specific address.'),
  ('What does the inspector look at?','Habitability: roofs, walls and windows, plumbing and hot water, electrical, light and ventilation, and smoke and carbon monoxide detectors. A walk-through before the inspection finds most of this early.'),
  ('Who keeps the records if Brichaus manages the building?','We do. Registration, inspections and corrections are documented, and the records are there when you need to show what was done.'))+RENTLAW))

page('brokerage','section-when-to-call-cards',
 sec('light',split(head('Before you decide','What we look at first','A decision to hold, refinance, reposition or sell comes down to a few records. We go through them with you before anyone talks about a price.')+'<ol class="steps"><li>The rent roll and the leases behind it</li><li>What the property costs to run, line by line</li><li>Its condition, and the repairs that have been put off</li><li>The capital a change would take</li><li>What you want the property to do for you</li></ol>',OFFICE)),
 sec('warm',head('Common questions','What owners ask us')+qa(
  ('Do you take any listing?','No. Brokerage is a limited part of what we do, mainly for owners and associations we already work with. If another broker suits the property better, we will say so.'),
  ('Do I have to be a management client?','No, but it is where most of this work starts. Tell us about the property and we will tell you whether we are the right fit.'),
  ('What should I have ready for the first conversation?','The rent roll, the current leases, the last year of income and expenses, and a list of known repairs. If you do not have all of it, start with what you have.'),
  ('I own a gas station. Is this the right page?','Station owners have their own site. <a class="lk" style="padding:0;min-height:0" href="https://brichausfueladvisors.com">Go to Brichaus Fuel Advisors</a>'))))

page('pm','section-uibmWGHcqE',
 sec('light',split(head('Every month','What reaches you as the owner','You should not have to ask how the property is doing. This is what management puts in front of you.')+'<ol class="steps"><li>A monthly owner statement: rent collected, bills paid</li><li>Your distribution</li><li>Work orders, open and closed</li><li>Portal access to your financials and documents</li><li>A recommendation when a decision is yours to make</li></ol>',BUDPIC)),
 sec('warm',head('Common questions','Questions rental owners ask')+qa(
  ('Who decides on repairs?','You set an approval limit in the management agreement. We handle routine work inside it and bring anything above it to you first.'),
  ('How do tenants pay and report problems?','Through their own online portal. Every maintenance request has a record from submission to completion.'),
  ('Will you take my building?','Single-family homes and buildings of two to four units are most of our work, and we manage apartment buildings of 5 to 50 units. Mixed-use and small commercial property we take case by case.'),
  ('Why is there no flat rate on this page?','Because two buildings of the same size can take very different amounts of work. The proposal sets the fee from turnover, maintenance, compliance and administration at your property.'),
  ('What if I want to sell later?','We already know the rents, the leases and the condition. Our <a class="lk" style="padding:0;min-height:0" href="/brokerage-advisory">brokerage and advisory work</a> picks up from there.'))))

page('residential','section-EKmnXwjczC',
 sec('light',split(head('Who decides what','You keep the decisions. We do the work.','The management agreement sets the line between the two, including the amount we can spend on a repair without asking.'),OFFICE)+cards(
  card('What you decide','The approval limit itself, any repair above it, larger improvements, and whether to hold or sell.'),
  card('What we handle','Marketing, screening, leases, rent, routine repairs, inspections, notices, records and your monthly statement.'),cls='two')),
 sec('warm',head('Common questions','Before you hand over the keys')+qa(
  ('I have a tenant in place. Can you take over mid-lease?','Yes. We review the lease and the condition of the property, agree the start date with you, and tell the tenant where to pay and who to call.'),
  ('I live out of the area. Is that a problem?','No. Your statements, documents and work orders are in the owner portal, and inspections are documented with photos.'),
  ('What do you need from me to start?','The lease, the deposit records, keys, any open repairs and the vendors you want to keep.'),
  ('What does the online assessment commit me to?','Nothing. It is free, and the proposal it produces states the fee and what it covers.'))))

page('hoa','section-Ul7xAFQaeW',
 sec('warm',head('The board’s year','What has to happen, and when','These dates are for an association whose fiscal year ends December 31. If yours ends on another date, count back from that date instead.')+dates(
  ('Every month','Review the financial package','Every director reviews it, or the treasurer and at least one other director do.'),
  ('Before the report goes out','Adopt the budget','The board reviews the draft and adopts it at a properly noticed meeting.'),
  ('October 2 to December 1','Send the annual budget report','The full report, or a summary with notice that the full report is available.'),
  ('November 2 to December 2','Give notice of a January 1 increase','Each owner gets written notice 30 to 60 days before the increase is due.'),
  ('Once a year, starting in 2027','Review what the manager charged','The statement separates base fees, other charges and reimbursed costs.'))),
 sec('light',head('For the board','Start with the task in front of you')+cards(
  pic(BINDER,'Review the monthly financials','What to check on each report in the package.',('Read the article',FIN)),
  pic(BUDPIC,'Prepare the budget report','What goes in the report and how to keep it on schedule.',('Read the article',BUD)),
  pic(BOX,'Change management companies','Five phases, from before notice is given through the first 60 days.',('Open the checklist',TRANS)))),
 sec('warm',head('Common questions','Questions boards ask')+qa(
  ('Can a management company do the monthly review for us?','No. A management company can prepare the package. The review stays with the board.'),
  ('Which track do we need?','You do not have to know. Tell us how the association runs today and what the board wants handled differently, and we will say which track fits, or whether neither does.'),
  ('Can we start with accounting and add management later?','Yes. The accounting carries over as it is.'),
  ('Are your fees public?','Yes. Rates are published by association size, along with the fixed fees for work outside the monthly fee.'))+HOALAW))

page('full','section-3Tj9hdPL_n',
 sec('warm',split(head('In practice','A month under full-service management','The board sees the work as it happens and decides what is the board’s to decide.')+'<ol class="steps"><li>Vendors scheduled and work orders tracked to completion</li><li>Owner questions answered from one place</li><li>Violation notices and architectural applications processed</li><li>Accounts reconciled and the financial package delivered</li><li>Agenda and notices prepared, the meeting attended, minutes drafted</li></ol>',BOX)),
 sec('light',head('Common questions','Questions boards ask')+qa(
  ('Who comes to our meetings?','Larry Jacobs or a Brichaus manager, monthly or as your governing documents require.'),
  ('How often is the property inspected?','The common areas are walked once a quarter, and the board gets a report of what was found.'),
  ('Who do owners call after hours?','The association has a dedicated emergency number and written emergency protocols.'),
  ('Can you sign a vendor contract for us?','We gather the bids and prepare the contract. The board approves it.'),
  ('Do you mark up association costs?','No. Bank, merchant, postage and printing costs are passed through at cost.'))))

page('accounting','section-LBWbuFn806',
 sec('light',head('The monthly package','Six reports, and what each one tells the board')+nums(
  ('Reconciliations','The balance agrees with the bank statement, and every open item is listed.'),
  ('Bank statements','The bank’s own record, for every account the association holds.'),
  ('Budget comparison','Actual results against the budget, for the month and the year to date.'),
  ('Income and expense','Reserve contributions made as planned, and reserve money spent only on reserve items.'),
  ('Check register and ledger','Who was paid, how much and for what.'),
  ('Delinquency report','Who is behind, by how much, for how long, and what changed since last month.'))+lk('Read how to use the package',FIN)),
 sec('warm',split(head('Common questions','Questions self-managed boards ask')+qa(
  ('Our books are behind. Can you still take them on?','Yes. We review how the records stand before engagement. If cleanup is needed, it is quoted once, with a defined endpoint, and never becomes part of the monthly rate.'),
  ('Does the board still have to review the financials?','Yes. We prepare the package. The review belongs to the directors, and it has to happen every month.'),
  ('Who approves the bills?','The board. We pay bills against spending the board has approved.'),
  ('What happens if the budget report goes out late?','The board can lose the ability to raise regular assessments for the coming year without a vote of the members. That is why we work back from the distribution date.')),BINDER)+HOALAW))

page('changing','section-WWdmLtB7hR',
 sec('light',split(head('The order it happens in','Five phases, start to finish','The risk in a change is the gap between the two companies. Each phase depends on the one before it.')+lk('Open the full checklist',TRANS),BINDER)+dates(
  ('Phase 1','Before the board gives notice','Read the current agreement, confirm the bank signers, get the latest financial package and take the decision at a noticed meeting.'),
  ('Phase 2','Notice and the records request','Send written notice and a written list of what has to be handed over, with a delivery date.'),
  ('Phase 3','What has to transfer','Money, records and operations, item by item, against the list above.'),
  ('Phase 4','Handover','Update bank signers, compare opening balances with the final ledger, and tell owners and vendors who to pay and who to call.'),
  ('Phase 5','The first 60 days','Review the first financial package line by line and chase any record that has not arrived.'))),
 sec('warm',head('Common questions','What boards ask before a change')+qa(
  ('What if our current company is slow to hand over records?','Put the request in writing, with a list and a delivery date, and check what your agreement says the company must deliver. If records are still missing, the association’s counsel can advise on the next step.'),
  ('What if the ledgers are a mess?','We review them before engagement. Cleanup is quoted once, with a defined endpoint, and never becomes part of the monthly rate.'),
  ('What do owners have to do?','Watch for the notice that says who manages the association, where to send payments and who to call. Anyone who pays automatically should check that the payment goes to the right place.'),
  ('Do we have to have decided before we call?','No. We can go through what a change would involve while the board is still weighing it.'))+HOALAW))

page('fees','section-1NY8WK2a1h',
 sec('warm',split(head('Common questions','What boards ask about the fee')+qa(
  ('Is there a long contract?','The term is twelve months, and either side can end it with thirty days’ notice.'),
  ('Is there a discount for paying annually?','Yes. Annual prepayment reduces the monthly fee by 5 percent.'),
  ('We have more than 120 units. What then?','Full-service pricing is published to 120 units. Above that, we quote by proposal.'),
  ('Do you mark up association costs?','No. Bank, merchant, postage and printing costs are association expenses at cost.'),
  ('What could change the published rate?','Unreconciled books, heavy delinquency, litigation, a reserve deficiency or overdue inspections. We check for these first and put any difference in writing before anyone signs.')),BINDER)))

page('about','section-operational-philosophy',
 sec('light',split(head('Where we work','One office, on Ventura Boulevard','Every account is run from Encino, close enough to be at the property when it matters. We work in the San Fernando Valley, Glendale and Pasadena.','Meetings at the office are by appointment.')+lk('See where we work','/markets'),OFFICE)),
 sec('warm',head('Common questions','What people ask about the firm')+qa(
  ('Who holds the license?','Brichaus Group, Inc. holds the company license, DRE #02247407. Larry Jacobs, DRE #01224649, is the designated officer.'),
  ('Who is Brichaus for?','Owners of rental homes, small multifamily, apartment buildings and mixed-use property, HOA boards, and lenders and receivers holding property.'),
  ('Is Brichaus a full brokerage?','No. The main work is management. We take on brokerage and advisory work on a limited basis, mainly for owners and associations we already serve.'),
  ('How does an engagement start?','With a conversation about the property or association. We look at its condition and records, put the scope and fee in writing, and only then does anyone sign.'))))

page('larry','section-YOIm_Z37UJ',
 sec('light',head('On your account','What Larry does himself')+nums(
  ('Before you sign','Looks at the property or the association, says whether Brichaus fits, and puts any conditions in writing.'),
  ('While we manage','Supervises the account as broker and stays involved with the owner or the board.'),
  ('When you have a decision','Brings the rents, records and condition to it, whether you are weighing a repair, a refinance or a sale.'))),
 sec('warm',split(head('Working with Larry','How to reach him','Book a 30-minute call. Tell him what you own, how it is managed today and what you want handled differently. Meetings at the Encino office are by appointment.')+'<div class="acts"><a class="btn gold" href="/contact">Schedule a Conversation</a></div>',OFFICE)))

page('contact','section-gkSiVgXYdW',
 sec('warm',head('Before we talk','What helps to have ready','None of this is required. It makes the 30 minutes more useful.')+cards(
  card('Rental owners','The address, the current rent and lease dates, who manages it now and what is not working.'),
  card('HOA boards','The unit count, who keeps the books, when the current agreement ends and what the board wants handled differently.'),
  card('Lenders and receivers','The addresses, whether each one is occupied, and any notices or citations you know about.'))),
 sec('light',split(head('Common questions','What happens on the call')+qa(
  ('Who will I speak with?','Larry Jacobs, the broker who supervises every account.'),
  ('How long does it take?','Thirty minutes. Pick a time on the calendar above.'),
  ('What happens afterward?','If Brichaus fits, we look at the property or the records and put the scope and fee in writing. If it does not, we tell you on the call.')),OFFICE)))

os.makedirs('blocks',exist_ok=True)
for k,b in P.items():
    t=f'<!-- brichaus.com {k}: photo and content block. Source: brichaus-ui-kit app/site-rich/build.py -->\n<link rel="stylesheet" href="{CSS}">\n<div class="hs">\n'+'\n'.join(b)+'\n</div>'
    open(f'blocks/{k}.html','w').write(t);print(k,len(t),AFTER[k])
