import json
P='ledger/docket.json'
T='2026-12-23'
d=json.load(open(P))
by={i['id']:i for i in d['items']}
def note(i,n):
    i['history'].append({'date':T,'note':n}); i['last_updated']=T
def src(i,url,outlet,date):
    if not any(s['url']==url for s in i['sources']):
        i['sources'].append({'url':url,'outlet':outlet,'date':date})

# FNSB ordinance
i=by['fnsb-ordinance-2026-42-data-center-moratorium']
for k in i['key_dates']:
    if k['date']=='2026-12-17':
        k['label']='Assembly introduces the ordinance and sends it to a January 14th public hearing'
    if k['date']=='2027-01-14' and k['kind']=='milestone':
        k['label']='Assembly public hearing, where residents can testify'
src(i,'https://fnsb.api.civicclerk.com/v1/Meetings/GetMeetingFileStream(fileId=13556,plainText=false)','Fairbanks North Star Borough Clerk, action memorandum for the December 17th Assembly meeting','2026-12-21')
note(i,"Updated. The Clerk's action memorandum dated December 21st records that on December 17th the Assembly advanced Ordinance 2026-42, sponsored by Mayor Hopkins and Assemblymember Armstrong, to a public hearing on January 14th, 2027, and referred it to the Committee of the Whole on January 7th. Three other ordinances, including the Regional Comprehensive Plan update, go to the same hearing.")

# Petersburg
i=by['petersburg-data-center-moratorium']
i['title']='Petersburg adopts a data center pause through September 2027'
i['access_note']='The Assembly adopted the moratorium on December 14th. It ends on its own at 11:59 p.m. on September 30th, 2027 unless the elected Assembly votes to extend it, and the zoning rules it started on October 5th still have to come back to the Assembly for hearings.'
i['summary']=("On December 14th the Petersburg Borough Assembly adopted Ordinance 2026-24A, a temporary moratorium on data center permits, after first reading 5 to 1 on November 2nd, second reading as amended 7 to 0 on November 16th and approval of the amended version 4 to 3 on November 30th. "
 "KFSK reported the final vote as 5 to 2, with Bob Lynn and Donna Marsh voting against. The ordinance defines a data center to include facilities for artificial intelligence computing, applies even to permit applications already pending, asks the Borough Manager for findings and recommendations by June 21st, 2027, and expires at 11:59 p.m. on September 30th, 2027 unless the Assembly extends it. "
 "Mazzella Alaska's president told the Assembly on November 30th that its project at the former Ocean Beauty cannery remains a 2 megawatt facility. KTOO reported that the Southeast Alaska Power Agency board decided on December 2nd not to sell power directly to the developer.")
for k in i['key_dates']:
    if k['date']=='2026-11-30':
        k['label']='Assembly approves the amended moratorium 4 to 3 at third reading'
    if k['date']=='2026-12-14':
        k['label']='Assembly adopts Ordinance 2026-24A, the temporary moratorium on data center permits'
        k['kind']='decision'
for dt,lab in [('2027-06-21',"Borough Manager's findings and recommendations due to the Assembly"),('2027-09-30','Moratorium expires at 11:59 p.m. unless the Assembly extends it')]:
    if not any(k['date']==dt for k in i['key_dates']):
        i['key_dates'].append({'date':dt,'label':lab,'kind':'milestone'})
src(i,'https://petersburgak.api.civicclerk.com/v1/Meetings/GetMeetingFileStream(fileId=2031,plainText=false)','Petersburg Borough Assembly, December 14th agenda packet, Ordinance 2026-24A','2026-12-14')
src(i,'https://www.kfsk.org/2026/12/18/petersburg-borough-assembly-adopts-temporary-data-center-moratorium/','KFSK','2026-12-18')
src(i,'https://www.ktoo.org/2026/12/21/southeast-alaska-hydropower-company-declines-sale-to-data-center-developer/','KTOO','2026-12-21')
note(i,"Updated. The December 14th agenda packet lists Ordinance 2026-24A for final reading, with an automatic end at 11:59 p.m. September 30th, 2027 and findings due June 21st, 2027, and KFSK reported on December 18th that the Assembly adopted it. The packet's 4 to 3 count is the November 30th vote. KFSK reported the final vote as 5 to 2.")

# RCA
i=by['rca-chugach-lng-bru-dockets']
i['status']='pending-decision'
i['access_note']='Public comments closed at 5 p.m. December 23rd. The commission decides both petitions, and its notice names no hearing or decision date.'
note(i,'Re-read the commission notice today. The comment window on dockets U-26-030 and U-26-031 closed at 5 p.m. December 23rd, and the notice gives no hearing or decision date. The commission now decides.')

FR='Searched the Federal Register today for Alaska documents published December 16th to December 23rd, 34 in all, and found '
for k,what in [('eielson-oklo-microreactor','no Air Force, Oklo or reactor notice'),
 ('eo-14318-data-center-permitting','none citing Executive Order 14318'),
 ('deepgreen-cook-inlet-subsea-data-center','nothing in FERC project P-15423. No order or permit decision has been published'),
 ('fcc-usf-ai-administration','nothing citing WC Docket No. 26-173'),
 ('dot-great-corridors-rfi-2026','no Department of Transportation corridors notice'),
 ('aogcc-class-vi-carbon-storage',"no EPA final approval of Alaska's Class VI program and no extension. EPA's decision is pending")]:
    note(by[k],FR+what+'. Checked and unchanged.')
note(by['hr-9340-ratepayer-protection-act'],"The bill's status record on GovInfo, read today, still ends with the September 30th Senate action withdrawing the motion to proceed. No Senate-passed or enrolled text. Checked and unchanged.")
note(by['aklng-row-lease-conversion'],'The Division of Oil and Gas newsroom, read today, lists items through December 23rd and no final decision on the Alaska LNG right-of-way lease conversions. Checked and unchanged.')
note(by['ana-ai3-action-institute'],'The Grants.gov listing for HHS-2026-ACF-ANA-NAI-0035, read today, is archived with one expected award of up to $3.5 million and no recipient named. Checked and unchanged.')
i=by['gvea-lm6000-turbine-purchase']
src(i,'https://fm.kuac.org/energy','KUAC','2026-12-23')
note(i,"GVEA's own site would not load today. KUAC's energy page, read today, carries GVEA's December 1st rate cut and no turbine decision since its August 27th report that the board voted to keep studying the $80 million purchase. Checked and unchanged.")

# New item
if 'ferc-cook-inlet-lng-import-terminal' not in by:
    u='https://www.govinfo.gov/content/pkg/FR-2026-12-21/html/2026-25940.htm'
    d['items'].append({
     'id':'ferc-cook-inlet-lng-import-terminal',
     'title':'An LNG import terminal in Cook Inlet opens for public scoping',
     'kind':'regulatory-docket','status':'open-for-comment',
     'decider':'Federal Energy Regulatory Commission',
     'public_access':'open',
     'access_note':'FERC is taking scoping comments on what its environmental review should cover until 5 p.m. Eastern on January 15th, 2027. Reference docket PF26-11-000.',
     'summary':('FERC published a notice of scoping for the Cook Inlet LNG Project, docket PF26-11-000, in the Federal Register on December 21st. The import terminal would sit about 2 miles offshore of the West Foreland, convert the existing Osprey platform, and use a floating storage and regasification unit moored with up to 30 anchors over about 250 acres of seafloor. '
        'Gas would come ashore through three existing subsea pipelines and a new 7.7 mile onshore line, with about 421 acres affected during construction and about 534 acres used for operation.'),
     'key_dates':[{'date':'2026-12-21','label':'FERC notice of scoping published in the Federal Register','kind':'milestone'},
                  {'date':'2027-01-15','label':'Scoping comments due by 5 p.m. Eastern','kind':'deadline'}],
     'location':{'name':'West Foreland, Cook Inlet','lon':-151.7,'lat':60.71},
     'sources':[{'url':u,'outlet':'Federal Register, FERC notice of scoping','date':'2026-12-21'}],
     'first_seen':T,'last_updated':T,
     'history':[{'date':T,'note':'Added. Read today against the FERC notice of scoping in the Federal Register, document 2026-25940, published December 21st. Comments are due by 5 p.m. Eastern on January 15th, 2027.'}]})
json.dump(d,open(P,'w'),indent=2,ensure_ascii=False); open(P,'a').write('\n')
print('ok',len(d['items']))
