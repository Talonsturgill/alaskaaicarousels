import json
P='ledger/agency_ai.json'
T='2026-12-23'
a=json.load(open(P))
if not any(r['id']=='law-outside-counsel-torts-rfi' for r in a['records']):
    a['records'].append({
     "id":"law-outside-counsel-torts-rfi",
     "title":"Department of Law asks outside law firms how they use generative AI",
     "kind":"rfi","agency":"Law","status":"open",
     "summary":("The Department of Law posted a request for information on December 23rd for outside counsel on torts and employment claims. "
        "One of its questions asks each firm to describe its use of technology, including e-discovery tools, matter management systems and generative AI, and how it protects client confidentiality and privilege. "
        "The notice page says the department seeks vendors able to support a confidential, time sensitive data review initiative. Written questions are due January 7th, 2027 and responses January 12th, 2027 at 2 p.m. Alaska time."),
     "detail":["Responses may not exceed 20 pages, not counting attachments.",
        "Firms must list three representative cases from the last five years with outcomes, plus three client references.",
        "The request is for information only and does not obligate the state to run a solicitation or buy anything."],
     "key_dates":[{"date":"2026-12-23","label":"Request posted"},
        {"date":"2027-01-07","label":"Written questions due"},
        {"date":"2027-01-12","label":"Responses due, 2 p.m. Alaska time"}],
     "notice_ids":[226319],
     "sources":[{"outlet":"Alaska Online Public Notices, notice 226319","url":"https://aws.state.ak.us/OnlinePublicNotices/Notices/View.aspx?id=226319","date":T},
        {"outlet":"Department of Law, request for information attachment","url":"https://aws.state.ak.us/OnlinePublicNotices/Notices/Attachment.aspx?id=165953","date":T}],
     "first_seen":T,"last_updated":T,
     "history":[{"date":T,"note":"Added from the state notice and its attachment, read in full."}]})
if 226297 not in a['not_ai']['notices']:
    a['not_ai']['notices'].append(226297)
a['updated']=T
json.dump(a,open(P,'w'),indent=2,ensure_ascii=False); open(P,'a').write('\n')
