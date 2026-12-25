"""Round 2 (fix) patch of scene_plan.json: same 12 cuts and word times, new pictures per the judge's list.
Run once over the round 1 plan; it rewrites the shot fields named below and leaves timing alone."""
import json, sys
P = sys.argv[1]
p = json.load(open(P))

p['hook_question'] = "What can an Alaska rider do about BLM's proposed vehicle rule?"
p['hook_answered_at_s'] = 34.81
p['payoff_frame'] = ("Frame 0's map and 70 MILLION title return; the rider, who has just seen his machine share one "
                     "OFF-HIGHWAY VEHICLE bracket with a robot and a drone, looks up and raises his arm as COMMENTS DUE FEB 26 stamps over the map.")
p['protagonist']['objective'] = 'keep riding the BLM land he has always used, on his own say'
p['protagonist']['obstacle'] = 'a proposed national definition that puts his snowmachine in one class with robots and drones'
p['key_idea_metaphors'] = {
    'candidates': [
        'one tundra line where a rider, a ground robot and a drone sit inside one dashed OFF-HIGHWAY VEHICLE bracket',
        'a rule page with the definition highlighted and its exclusions counted out',
        "a map that fills with BLM's own acreage count and ends with the comment deadline stamped on it",
    ],
    'chosen': 'one tundra line inside one definition bracket',
    'why': ("It is the only one of the three that shows what the words never say: the rider's own machine now sits in one class "
            "with a robot and a drone. The page only repeats the text and the map only repeats the count, so they stay as "
            "supporting inserts and the bracket carries the turns (s2b draws it, s3b fills it, s4a shrinks it and sets the seven exclusions outside it)."),
}
p['notes'] = ('Round 2 fix: picture rebuilt against the judge notes; voice, words and cut times unchanged (Gemini budget spent). '
              'All text inside x 120 to 900, y 240 to 1248 at 48 px or more, key numbers 96 px or more; the corner tag is drawn by '
              'the shot at 48 px and the kit tag is hidden; the story lives in y 200 to 1280 so the square is a real 1080 crop.')
p['ending']['loops_to_frame_0'] = 'the Alaska map lit orange, the 70 MILLION title and the rider on the ground line match frame 0'

B = {b['beat_id']: b for b in p['beats']}
B['b4']['summary'] = 'Yet the definition draws its own edge: seven exclusions, emergency vehicles in emergency use and powered wheelchairs among them, sit outside the bracket.'
B['b5']['summary'] = ('BUT BLM does not draw that edge alone in Alaska: the same dashed exclusion ring closes into the BLM seal, '
                      'and BLM says it will email about 200 Alaska Native Corporations to offer consultation.')
B['b6']['summary'] = 'THEREFORE the people on that land have a say: any Alaskan who rides, flies or works it can comment until February 26th.'

def amb(what, at, why):
    return {'type': 'ambience', 'what': what, 'at_s': round(at, 3), 'why': why}

def ch(cid, words, verb, peak, obj, obs, why):
    return {'cast_id': cid, 'acts_on_words': words, 'verb': verb, 'peak_s': peak, 'objective': obj, 'obstacle': obs,
            'entrance': 'E1', 'entrance_why': why}

RIDER_OBJ = p['protagonist']['objective']
RIDER_OBS = p['protagonist']['obstacle']
ROBOT_OBJ = 'finish its survey run along the track'
ROBOT_OBS = 'a boulder on the track with no driver aboard to see it'

S = {}
for b in p['beats']:
    for l in b['lines']:
        for s in l['shots']:
            S[s['shot_id']] = s

def upd(sid, **kw):
    S[sid].update(kw)

upd('s1a',
    what_the_viewer_sees='Frame 0: 70 MILLION in big orange type over ACRES BLM MANAGES, the Alaska outline, the rider already riding below it; on seventy the outline floods orange left to right',
    what_it_adds_beyond_the_words="Puts BLM's own acreage on the state's shape at frame 0, so the number stops the thumb before it is said",
    action={'who': 'the orange fill', 'verb': 'floods the Alaska outline left to right', 'peak_s': 1.314, 'peak_word': 'seventy'},
    characters=[ch('rider', 'riders', 'throttles forward, snow spraying', 0.732, RIDER_OBJ, RIDER_OBS, 'already riding at frame 0, so the film opens mid-action')],
    carry_into_next_cut='the lit map holds in place while the rule page drops onto it',
    sound=[{'type': 'sfx', 'kind': 'whoosh', 'what': 'snowmachine pass', 'at_s': 0.732, 'why': 'the rider throttles on riders', 'gain_db': -26}],
    caption_chunk='ALASKA RIDERS')
upd('s1b',
    what_the_viewer_sees='The Federal Register page drops onto the lit map, RIN 1004-AF55 highlighted, a red PROPOSED RULE stamp striking on proposed',
    what_it_adds_beyond_the_words='The page lands on the map, so the national rule visibly falls on Alaska ground; the RIN names the document',
    action={'who': 'the red stamp', 'verb': 'strikes PROPOSED RULE onto the page', 'peak_s': 3.836, 'peak_word': 'proposed'},
    carry_into_next_cut='the same page, pushed in to its definition paragraph',
    transition='cut')
upd('s2a',
    what_the_viewer_sees='Close on the definition paragraph, a yellow highlight sweeping over any manned and unmanned, a blue FILED DEC 23 stamp landing',
    what_it_adds_beyond_the_words="The highlight shows where in the rule's own text the change sits",
    carry_into_next_cut='the yellow highlight on manned and unmanned becomes the yellow bracket on the tundra line',
    sound=[{'type': 'sfx', 'kind': 'stamp', 'what': 'filing stamp', 'at_s': 7.652, 'why': 'the filing stamp lands on filed', 'gain_db': -26},
           amb('wind over snow, leading the tundra cut', 7.85, 'J cut: the tundra wind starts 0.3 s before the cut to s2b')])
upd('s2b',
    what_the_viewer_sees='The tundra line: the rider already riding, the ground robot creeping up beside him on unmanned, the drone lifting off the snow on motorized, AIRCRAFT INCLUDED, then a dashed ONE DEFINITION bracket closing round all three',
    what_it_adds_beyond_the_words='The drone shows aircraft count too, and the bracket puts the rider in one class with machines nobody rides',
    action={'who': 'the ground robot', 'verb': 'creeps up beside the rider', 'peak_s': 10.615, 'peak_word': 'unmanned'},
    characters=[ch('rider', 'manned', 'rides along the line', 10.022, RIDER_OBJ, RIDER_OBS, 'already riding when the cut lands, fully in frame'),
                ch('robot', 'unmanned', 'creeps up beside the rider', 10.615, ROBOT_OBJ, ROBOT_OBS, 'already on the line at the cut, creeping')],
    props_and_labels=[{'id': 'drone', 'carries_words': 'motorized vehicle', 'text_on_screen': 'AIRCRAFT INCLUDED', 'at_s': 11.41},
                      {'id': 'bracket', 'carries_words': 'vehicle', 'text_on_screen': 'ONE DEFINITION', 'at_s': 11.9}],
    camera={'angle': 'wide', 'move': 'hold', 'motivated_by': 'holds the three machines on one line so they read together', 'easing': 'inOut'},
    carry_into_next_cut='the robot, cut on its motion to the overhead',
    transition='cut on action',
    sound=[amb('wind over snow', 7.85, 'the tundra wind leads the cut into this shot')],
    caption_chunk='MANNED OR UNMANNED')
upd('s3a',
    what_the_viewer_sees='Overhead, the robot alone on the survey track, a boulder ahead; its sensor rings sweep out on self-driving, ring the boulder, and it steers itself round it',
    what_it_adds_beyond_the_words='Shows what self-driving means on the ground: no driver aboard, the machine itself finds the boulder and steers round it',
    action={'who': 'the ground robot', 'verb': 'senses the boulder and steers round it', 'peak_s': 14.014, 'peak_word': 'self-driving'},
    characters=[ch('robot', 'self-driving', 'senses the boulder and steers round it', 14.014, ROBOT_OBJ, ROBOT_OBS, 'carried from s2b mid-run')],
    props_and_labels=[{'id': 'boulder', 'carries_words': 'vehicles'}],
    carry_into_next_cut='the robot, still rolling, enters the line-up',
    transition='cut on action',
    sound=[amb('motor hum', 12.82, 'J cut: the robot hum starts 0.3 s before the overhead cut')])
upd('s3b',
    what_the_viewer_sees="The line-up: the rider's snowmachine and an ATV inside a dashed OFF-HIGHWAY VEHICLE bracket, the robot rolls in beside them, the drone drops into the bracket on machines, the rider turns his head to look at the robot",
    what_it_adds_beyond_the_words="Answers what changes for a rider: his snowmachine now shares one class with a robot and a drone, which no word says",
    action={'who': 'the drone', 'verb': 'drops into the bracket beside the rider', 'peak_s': 15.89, 'peak_word': 'machines'},
    characters=[ch('rider', 'vehicles', 'turns his head to look at the robot', 14.58, RIDER_OBJ, RIDER_OBS, 'already parked in the bracket when the cut lands'),
                ch('robot', 'machines', 'rolls into the bracket', 15.89, ROBOT_OBJ, ROBOT_OBS, 'carried from s3a still rolling')],
    props_and_labels=[{'id': 'bracket', 'carries_words': 'proposal', 'text_on_screen': 'OFF-HIGHWAY VEHICLE', 'at_s': 14.54},
                      {'id': 'atv', 'carries_words': 'machines'}],
    camera={'angle': 'medium', 'move': 'creep', 'motivated_by': 'leans in as the bracket fills', 'easing': 'inOut'},
    carry_into_next_cut='the bracket and its four machines hold and shrink to make room for the exclusions',
    transition='match cut',
    sound=[{'type': 'sfx', 'kind': 'drop', 'what': 'drone settles', 'at_s': 15.89, 'why': 'the drone drops into the bracket on machines', 'gain_db': -26},
           amb('wind under the line-up', 14.24, 'J cut: the wind of the line-up leads the cut by 0.3 s')],
    caption_chunk='NAMED IN THE PROPOSAL')
upd('s4a',
    what_the_viewer_sees='The bracket shrinks up the frame; on seven, seven tiles drop below it, an ambulance, an official truck, an e-bike, a wheelchair and three plain tiles, each struck out on exclusions, a big 7 with LEFT OUTSIDE',
    what_it_adds_beyond_the_words='Shows the exclusions as machines outside the bracket, and names official use and e-bikes the voice skips',
    action={'who': 'the seven tiles', 'verb': 'drop below the bracket and are struck out', 'peak_s': 19.434, 'peak_word': 'seven'},
    props_and_labels=[{'id': 'tiles', 'carries_words': 'seven exclusions', 'text_on_screen': 'LEFT OUTSIDE', 'at_s': 19.83},
                      {'id': 'count', 'carries_words': 'seven', 'text_on_screen': '7', 'at_s': 19.33}],
    camera={'angle': 'medium', 'move': 'hold', 'motivated_by': 'holds the bracket and the tiles in one frame', 'easing': 'inOut'},
    carry_into_next_cut="the ambulance tile matches the ambulance's spot on the road",
    transition='match cut',
    sound=[{'type': 'sfx', 'kind': 'tick', 'what': 'tiles clicking in', 'at_s': 19.434, 'why': 'the tiles drop on seven', 'gain_db': -26}])
upd('s4b',
    what_the_viewer_sees='The road: the ambulance already rolling, its lights flash on emergency and a dashed ring closes round it; a powered wheelchair rolls in and is ringed on wheelchairs, NOT COUNTED AS OHVS',
    what_it_adds_beyond_the_words='The rings show these machines are outside the definition, on the same land the riders use',
    camera={'angle': 'wide', 'move': 'hold', 'motivated_by': 'holds the road so both excluded machines read', 'easing': 'inOut'},
    carry_into_next_cut="the wheelchair's dashed ring holds its spot and shrinks into the BLM seal",
    transition='match cut',
    sound=[amb('wind and a far siren', 20.21, 'J cut: the road sound leads the cut to s4b by 0.3 s')])
upd('s5a',
    what_the_viewer_sees="The dashed exclusion ring from the road shrinks into a blue BLM seal, an envelope closes round it and flies up and away on email",
    what_it_adds_beyond_the_words='The ring that marked who is left out becomes BLM reaching out, the BUT of the turn',
    action={'who': 'the BLM envelope', 'verb': 'seals and flies up and away', 'peak_s': 26.028, 'peak_word': 'email'},
    carry_into_next_cut='the envelope flies on into the dot grid',
    transition='match cut',
    sound=[{'type': 'sfx', 'kind': 'whoosh', 'what': 'envelope launch', 'at_s': 26.028, 'why': 'the envelope flies on email', 'gain_db': -26},
           amb('soft room tone', 24.89, 'J cut: the room tone leads the cut to s5a by 0.3 s')])
upd('s5b',
    what_the_viewer_sees='The envelope arrives over a grid of 200 dots and the dots light one by one across Alaska Native Corporations, ABOUT 200; the other dots dim and one dot swells',
    what_it_adds_beyond_the_words='The count reads as many separate parties, each one reached',
    action={'who': 'the dot grid', 'verb': 'lights as the envelope arrives', 'peak_s': 28.184, 'peak_word': 'Corporations'},
    carry_into_next_cut='the one swelling dot becomes the low sun over the tundra, same spot',
    transition='match cut',
    sound=[amb('soft room tone', 26.31, 'J cut: the grid tone leads the cut by 0.3 s')])
upd('s6a',
    what_the_viewer_sees='The tundra under a low sun: the rider already riding, a drone already hovering, a field worker already walking; the rider throws snow on rides, the drone climbs on flies, the worker plants his survey staff on works',
    what_it_adds_beyond_the_words='Three different people on the same land, each doing the thing that makes them a commenter',
    action={'who': 'the rider', 'verb': 'throws a snow spray riding the line', 'peak_s': 32.712, 'peak_word': 'rides'},
    characters=[ch('rider', 'rides', 'throws a snow spray riding the line', 32.712, RIDER_OBJ, RIDER_OBS, 'already riding at the cut'),
                ch('worker', 'works', 'plants his survey staff', 33.823, 'mark his survey point on the land', 'frozen ground under the staff', 'already walking at the cut')],
    props_and_labels=[{'id': 'drone2', 'carries_words': 'flies'}, {'id': 'sun', 'carries_words': 'land'}],
    camera={'angle': 'medium', 'move': 'hold', 'motivated_by': 'holds all three at work', 'easing': 'inOut'},
    carry_into_next_cut='the rider, carried onto the map',
    transition='cut',
    sound=[amb('wind over snow', 30.57, 'J cut: the wind leads the cut to s6a by 0.3 s')])
upd('s6b',
    what_the_viewer_sees="Frame 0's map returns, lit orange under 70 MILLION; the rider turns on comment, looks up and raises his arm as COMMENTS DUE FEB 26 stamps over the map, then breathes in the cold as snow falls",
    what_it_adds_beyond_the_words='The stamp gives the deadline on the land itself and the rider claims it; the map returns to frame 0 for the loop',
    action={'who': 'the comment stamp', 'verb': 'lands FEB 26 over the map', 'peak_s': 35.798, 'peak_word': 'February'},
    characters=[ch('rider', 'February', 'looks up and raises his arm at the stamp', 35.798, RIDER_OBJ, RIDER_OBS, 'carried from s6a, back where frame 0 has him')],
    hold='payoff hold from 36.3 s to the last frame: one focal motion, the rider breathing, his breath clouding in the cold, light snow behind',
    sound=[{'type': 'sfx', 'kind': 'stamp', 'what': 'deadline stamp', 'at_s': 35.798, 'why': 'the deadline stamp lands on February', 'gain_db': -26},
           amb('wind over the map', 33.77, 'J cut: the wind of the payoff leads the cut by 0.3 s')])

json.dump(p, open(P, 'w'), indent=1)
print('patched', P)
