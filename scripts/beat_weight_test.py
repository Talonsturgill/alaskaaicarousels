#!/usr/bin/env python3
"""Offline tests for scripts/beat_weight.py. No network."""
import io
import json
import tempfile
import unittest
from contextlib import redirect_stdout
from datetime import date
from pathlib import Path
from unittest.mock import patch

import beat_weight as bw


class BeatWeightTests(unittest.TestCase):
    def test_module_self_test(self):
        with redirect_stdout(io.StringIO()):
            bw.self_test()

    def test_weights_come_from_the_live_scorecard_not_constants(self):
        card = json.loads(bw.SCORECARD.read_text())
        live = card['overall']['beat']
        follows = {b: r for b, r in ((card.get('follows') or {}).get('levers') or {}).get('beat', {}).items()
                   if r['n'] >= 3} if (card.get('follows') or {}).get('total', 0) >= bw.MIN_FOLLOWS else {}
        table = bw.weights()
        for beat, row in live.items():
            if beat in follows:     # follows outrank views (December 8th, 2026)
                self.assertEqual(table[beat]['lift'], follows[beat]['lift'])
                self.assertEqual(table[beat]['basis'], 'follows')
            else:
                self.assertEqual(table[beat]['lift'], row['weighted_lift'])
        # Move the view scorecard and the view weights move with it.
        flipped = {'overall': {'beat': {b: {'n': r['n'], 'weighted_lift': 1 / r['weighted_lift']}
                                        for b, r in live.items()}}}
        table = bw.weights({'overall': card['overall']})
        moved = bw.weights(flipped)
        for beat in live:
            if table[beat]['bonus']:
                self.assertEqual(moved[beat]['bonus'] > 0, table[beat]['bonus'] < 0, beat)

    def test_real_beat_lists_put_maritime_and_science_ahead_of_policy_in_a_close_call(self):
        cands = [{'id': 'policy', 'headline': 'Alaska Legislature AI policy bill', 'editorial': 7.4,
                  'summary': 'The governor and the legislature weigh 3 rules.', 'verified': True},
                 {'id': 'boat', 'headline': 'Saildrone vessel crosses the Arctic in the Bering Sea',
                  'summary': 'The uncrewed vessel spent 90 days at sea.', 'verified': True, 'editorial': 7.1},
                 {'id': 'glacier', 'headline': 'USGS study maps glacier lakes with AI', 'editorial': 7.0,
                  'summary': 'Researchers counted 1,200 lakes.', 'verified': True}]
        # The lifts the owner approved on December 6th, 2026, pinned in a fixture: the live
        # scorecard moves every night (2026-12-24's follows table put science at 0.55), and this
        # test checks how rank() weighs a close call, not what tonight's views happen to say.
        # test_weights_come_from_the_live_scorecard_not_constants covers the live file.
        card = {'overall': {'beat': {'maritime_arctic': {'n': 11, 'weighted_lift': 1.83},
                                     'science_climate': {'n': 40, 'weighted_lift': 1.59},
                                     'government_policy': {'n': 65, 'weighted_lift': 0.30}}}}
        with tempfile.TemporaryDirectory() as tmp:
            fixture = Path(tmp) / 'scorecard.json'
            fixture.write_text(json.dumps(card))
            with patch.object(bw, 'SCORECARD', fixture):
                out = bw.rank(cands, date(2026, 12, 7))
        self.assertEqual(out[-1]['id'], 'policy', out)

    def test_missing_scorecard_means_editorial_alone(self):
        with patch.object(bw, 'SCORECARD', Path('/nonexistent/scorecard.json')):
            self.assertEqual(bw.weights(), {})
            out = bw.rank([{'id': 'a', 'headline': 'x', 'editorial': 6, 'verified': True},
                           {'id': 'b', 'headline': 'y', 'editorial': 7, 'verified': True}],
                          date(2026, 12, 7), lists={})
            self.assertEqual([r['id'] for r in out], ['b', 'a'])

    def test_cli_rank(self):
        with tempfile.TemporaryDirectory() as d:
            path = Path(d) / 'candidates.json'
            path.write_text(json.dumps([{'id': 'a', 'headline': 'Coast Guard vessel in the Arctic',
                                         'editorial': 6, 'verified': True}]))
            buf = io.StringIO()
            with redirect_stdout(buf):
                self.assertEqual(bw.main(['rank', '--file', str(path), '--today', '2026-12-07']), 0)
            self.assertEqual(json.loads(buf.getvalue())[0]['id'], 'a')


if __name__ == '__main__':
    unittest.main()
