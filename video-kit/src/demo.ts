// A three second film with no voice, so the composition opens in the studio and the self-test has a
// complete plan to check. Two shots, two angles of one scene, every event keyed to a word.
import type {FilmData} from './core';

const shot = (id: string, start: number, dur: number, framing: string, angle: string, move: string, peak: number, word: string, verb: string, transition: string) => ({
  shot_id: id, start_s: start, duration_s: dur, framing, purpose: id === 'd1' ? 'hook' : 'proof',
  what_the_viewer_sees: 'the reader at the board', what_it_adds_beyond_the_words: 'which line',
  action: {who: 'reader', verb, peak_s: peak, peak_word: word}, characters: [], props_and_labels: [],
  camera: {move, motivated_by: 'the point', angle}, carry_into_next_cut: 'the arm', transition, sound: [], caption_chunk: '',
});

export const DEMO: FilmData = {
  plan: {
    film_id: 'kit-demo', proposition: 'demo', payoff_frame: 'the marked row', hook_question: 'which row?', hook_answered_at_s: 1.2,
    protagonist: {cast_id: 'reader', named_in_line: 'l1', objective: 'show the row', obstacle: 'none'},
    beats: [{beat_id: 'b1', summary: 'demo', link_to_next: '', lines: [{
      line_id: 'l1', text: 'Three rows, one marked.', start_s: 0.1, end_s: 3.0, accent_word: 'marked', accent_word_s: 1.2, claim_ids: [],
      shots: [shot('d1', 0, 1.5, 'wide', 'front', 'push in', 0.5, 'Three', 'presents', 'cut'),
              shot('d2', 1.5, 1.5, 'medium', 'reverse', 'hold', 1.9, 'marked', 'points', 'cut on action')],
    }]}],
    music: {track_id: '', bpm: 0, in_at_frame: 0, ending: 'cut', edits_on_downbeats: false},
    ending: {last_line_id: 'l1', loops_to_frame_0: 'the board'}, length_s: 3.0,
  },
  kit: {
    scenes: {office: {set: 'office', actors: [{id: 'reader', cast: 'reader', x: 300, y: 1560, scale: 1.5, speaks: true, look_at: 'prop:notice.center'}],
      props: [{id: 'notice', type: 'notice', x: 510, y: 640, args: {ref: 'DEMO', title: 'Three rows', subtitle: 'a demo', rows: ['One row', 'Two row', 'Three row'], wrap_row: 3}}],
      events: [
        {actor: 'reader', gesture: 'present', at: {line: 'l1', word: 'Three'}, target: 'prop:notice.row1'},
        {prop: 'notice', act: 'cascade', at: {s: 0}, until: {line: 'l1', word: 'rows'}},
        {prop: 'notice', act: 'mark', at: {line: 'l1', word: 'marked'}, args: {row: 3, tab: 'THIS'}},
        {actor: 'reader', gesture: 'point', at: {line: 'l1', word: 'marked'}, target: 'prop:notice.row3'},
      ]}},
    captions: true, tag: 'ILLUSTRATION',
  },
  timing: {lines: [{line_id: 'l1', start_s: 0.1, end_s: 2.4, words: [
    {w: 'Three', s: 0.3, e: 0.6}, {w: 'rows,', s: 0.6, e: 1.0}, {w: 'one', s: 1.2, e: 1.5}, {w: 'marked.', s: 1.9, e: 2.4}]}]},
};
