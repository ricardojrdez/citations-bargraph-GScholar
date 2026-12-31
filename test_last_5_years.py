import io
import unittest
from contextlib import redirect_stderr
from importlib import import_module
from unittest.mock import patch

import matplotlib

matplotlib.use('Agg')
chart = import_module('citations-bargraph-GScholar')


class Last5YearsTest(unittest.TestCase):
    @patch.object(chart, 'generate_citation_bargraph')
    @patch.object(chart, 'get_citations_years')
    def test_last_5_years_slices_years_and_citations(self, fetch, generate):
        soup = chart.BeautifulSoup('<div id="gsc_prf_in">Example Author</div>', 'lxml')
        years = [2019, 2020, 2021, 2022, 2023, 2024, 2025, 2026]
        cit_years = [1, 2, 3, 4, 5, 6, 7, 8]
        fetch.return_value = soup, cit_years, years

        for flag in ('-l', '--last-5-years'):
            with self.subTest(flag=flag):
                generate.reset_mock()
                chart.main([flag, 'example'])
                generate.assert_called_once()
                filename = generate.call_args.args[0]
                kwargs = generate.call_args.kwargs
                self.assertEqual(filename, '2021_2026_EAuthor.pdf')
                self.assertEqual(kwargs['years'], [2021, 2022, 2023, 2024, 2025, 2026])
                self.assertEqual(kwargs['cit_years'], [3, 4, 5, 6, 7, 8])

    @patch.object(chart, 'generate_citation_bargraph')
    @patch.object(chart, 'get_citations_years')
    def test_last_5_years_with_fewer_than_6_years_available(self, fetch, generate):
        soup = chart.BeautifulSoup('<div id="gsc_prf_in">Example Author</div>', 'lxml')
        fetch.return_value = soup, [10, 20, 30, 40, 50], [2022, 2023, 2024, 2025, 2026]

        chart.main(['--last-5-years', 'example'])
        generate.assert_called_once()
        filename = generate.call_args.args[0]
        kwargs = generate.call_args.kwargs
        self.assertEqual(filename, '2022_2026_EAuthor.pdf')
        self.assertEqual(kwargs['years'], [2022, 2023, 2024, 2025, 2026])
        self.assertEqual(kwargs['cit_years'], [10, 20, 30, 40, 50])

    @patch.object(chart, 'get_citations_years')
    def test_last_5_years_conflicts_with_explicit_year_bounds(self, fetch):
        conflict_cases = [
            ['-l', '-s', '2020', 'example'],
            ['-l', '-e', '2025', 'example'],
            ['-l', '-s', '-1', 'example'],
            ['-l', '-e', '-1', 'example'],
            ['--last-5-years', '--year-start=2020', '--year-end=2025', 'example'],
        ]
        for args in conflict_cases:
            with self.subTest(args=args), redirect_stderr(io.StringIO()):
                with self.assertRaises(SystemExit) as error:
                    chart.main(args)
                self.assertEqual(error.exception.code, 2)
        fetch.assert_not_called()
