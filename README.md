# citations-bargraph-GScholar 

`citations-bargraph-GScholar` is a Python3 script to scrap a Google Scholar web profile, get citations per year, and generate a bargraph (similar to the one you can get in a Google Scholar profile when clicking on the image at the right-side panel). It only needs the Google Scholar ID of the profile that you want to retrieve!

This script relies on `BeautifulSoup` to scrap the HMTL and `matplotlib` to generate the bargraph. In addition, the bargraph also shows other statistical data, such as the citation average of last 5 years, the total number of citations, h-index, and i10-index. It also shows the URL scrapped and the date when data was fetched on.

[![License: GPL v3](https://img.shields.io/badge/License-GPLv3-blue.svg)](https://www.gnu.org/licenses/gpl-3.0)

## Requirements

- Python 3.10 or later (see `requirements.txt` for the Python dependencies: BeautifulSoup, lxml, requests, numpy, and matplotlib)
- A working LaTeX installation (the bargraph text is rendered with `text.usetex`)

## Usage

```
usage: citations-bargraph-GScholar.py [-h] [-f FILENAME] [-s start_year] [-e end_year] [-l] [-r degrees] [-u GSCHOLAR_URL] GSCHOLAR_ID
Gets the citation bargraph of a Google Scholar profile 


Options:
    -h, --help
            List all available options.
    -f, --filename=STARTYEAR_ENDYEAR_SCHOLARNAME.pdf
            Output filename of the bargraph (default value is composed by STARTYEAR, ENDYEAR, and abbreviated SCHOLARNAME).
    -s, --year-start=2017
            Init year of the bargraph
    -e, --year-end=2021
            End year of the bargraph
    -l, --last-5-years
            Plot the last 5 complete years plus the current year, as in Google Scholar's 'Since YYYY' column (cannot be combined with -s/--year-start or -e/--year-end).
    -r, --rotation=DEGREES
            Rotate the year labels counterclockwise in degrees (default: 90).
    -u, --gscholar-url=https://scholar.google.es/citations?user=
            Google Scholar URL. If it changes, you can use it this parameter
```
## Usage example

```
$ python3 citations-bargraph-GScholar.py HlQC1OcAAAAJ
```

It will generate a PDF file, containing the bargraph with citations per year of the Google Scholar profile indicated as parameter. For instance, the previous command will generate a PDF as [this example](images/2010_2021_RJRodriguez.pdf).

### Rotating the year labels

By default, the year labels are drawn vertically (90 degrees). Use `-r`/`--rotation` to set another angle, in degrees counterclockwise:

```
$ python3 citations-bargraph-GScholar.py -r 45 HlQC1OcAAAAJ
```

This command draws diagonal year labels, each anchored to its tick, as in [this example](images/2012_2026_RJRodriguez_rotation45.pdf). Use `-r 0` for horizontal labels. Negative angles rotate the labels clockwise (for instance, `--rotation=-45`).

### Plotting only the last 5 years

Use `-l`/`--last-5-years` to plot the last 5 complete years plus the current year (matching Google Scholar's "Since YYYY" column and keeping the 5-year average in the title):

```
$ python3 citations-bargraph-GScholar.py -l HlQC1OcAAAAJ
```

At the time of writing (December 2026), this command plots the years 2021–2026, as in [this example](images/2021_2026_RJRodriguez_last5years.pdf). If the profile has fewer than 6 years of citation data, all available years are plotted. This option cannot be combined with `-s`/`--year-start` or `-e`/`--year-end`.

## License

Licensed under the [GNU GPLv3](LICENSE) license.
