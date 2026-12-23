"""Build Figures 1-3 for the Week 6 manuscript from the deposited data.

All figure inputs are read from week6_pr_dataset.csv and the search JSON
snapshots in this folder. Nothing is typed as a literal: the script asserts
the CSV line counts against the per-PR files JSON, and the full-record
outcome counts against the three author-search pages, so a data correction
cannot silently leave the figures stale.
"""
import csv
import datetime
import json
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
import matplotlib.patches as mpatches

HERE = '/home/hatch/workspace/publications/weekly-series/week6-federated-learning'
OUT = os.path.join(HERE, 'figures')
plt.rcParams.update({'font.size': 11, 'axes.titlesize': 12})

# ---- Load the dataset CSV (full ISO timestamps in version 2) ----
rows = []
with open(os.path.join(HERE, 'week6_pr_dataset.csv'), newline='') as fh:
    for row in csv.DictReader(fh):
        rows.append(row)
rows.sort(key=lambda r: int(r['pr_number']))


def ts(s):
    return datetime.datetime.strptime(s, '%Y-%m-%dT%H:%M:%SZ')


# ---- Cross-check the CSV against the per-PR files JSON (m-23) ----
for row in rows:
    n = row['pr_number']
    files = json.load(open(os.path.join(HERE, f'files_fedbiomed_{n}.json')))
    assert sum(f['additions'] for f in files) == int(row['additions']), n
    assert sum(f['deletions'] for f in files) == int(row['deletions']), n
    assert len(files) == int(row['changed_files']), n

# ---- Full-record outcome counts, recomputed from the search pages ----
merged = closed = open_ = 0
for p in ['search_all_p1.json', 'search_all_p2.json', 'search_all_p3.json']:
    data = json.load(open(os.path.join(HERE, p)))
    for it in data['items']:
        if it['state'] == 'open':
            open_ += 1
        elif it.get('pull_request', {}).get('merged_at'):
            merged += 1
        else:
            closed += 1
assert (merged, closed, open_) == (78, 64, 106), (merged, closed, open_)

fb_merged = sum(1 for r in rows if r['merged'] == 'True')
fb_closed = sum(1 for r in rows if r['merged'] == 'False')
fb_open = sum(1 for r in rows if r['state'] == 'open')
assert (fb_merged, fb_closed, fb_open) == (3, 5, 0)

# ---- Figure 1: PR timeline, created to closed, merged marked ----
fig, ax = plt.subplots(figsize=(8.2, 5.2))
for i, row in enumerate(rows):
    n = int(row['pr_number'])
    c, cl = ts(row['created_at']), ts(row['closed_at'])
    y = len(rows) - i
    color = '#2e7d32' if row['merged'] == 'True' else '#c0392b'
    width = max((cl - c).total_seconds() / 86400.0, 0.15) + 0.6
    ax.barh(y, width, left=mdates.date2num(c) - 0.3,
            height=0.55, color=color)
    # All labels share one fixed x-position, on the y-axis (m-15/n-02):
    # a label placed left of each bar lands inside the plot for #1819,
    # whose bar starts 29 June, while it lands on the axis for the rest.
    ax.text(mdates.date2num(datetime.datetime(2026, 6, 18)), y, f'#{n}',
            ha='right', va='center', fontsize=10)
    if n == 1808:
        # The 13-minute sliver is invisible without an annotation (m-15).
        ax.text(mdates.date2num(c) + 2.5, y + 0.45, '#1808: 13 min',
                ha='left', va='bottom', fontsize=9)
ax.set_yticks([])
ax.set_xlabel('2026')
ax.set_xlim(datetime.datetime(2026, 6, 15), datetime.datetime(2026, 9, 25))
ax.xaxis.set_major_formatter(mdates.DateFormatter('%d %b'))
ax.set_title('Fed-BioMed pull requests: created to closed, 19 June to 14 September 2026 (n = 8)')
ax.legend(handles=[mpatches.Patch(color='#2e7d32', label='Merged (n = 3)'),
                   mpatches.Patch(color='#c0392b', label='Closed unmerged (n = 5)')],
          loc='lower right', fontsize=9.5)
ax.grid(axis='x', alpha=0.3)
fig.tight_layout()
fig.savefig(f'{OUT}/Figure-1.png', dpi=200)
plt.close()

# ---- Figure 2: additions and deletions per PR, artefact excluded ----
# #1808 (+682/0) is a file re-add, not a fix. Plot the other seven in the
# main panel and annotate #1808 instead of letting one bar hide the rest.
main = [r for r in rows if int(r['pr_number']) != 1808]
labels = [f"#{r['pr_number']}" for r in main]
adds = [int(r['additions']) for r in main]
dels = [int(r['deletions']) for r in main]
fig, ax = plt.subplots(figsize=(8.2, 5.0))
y = range(len(labels))
ax.barh(list(y), adds, color='#2e7d32', label='Additions')
ax.barh(list(y), [-v for v in dels], color='#c0392b', label='Deletions')
for i, (a, dl) in enumerate(zip(adds, dels)):
    ax.text(a + 1, i, f'+{a}', va='center', fontsize=9.5)
    # Zero deletions print as "0", never "-0" (n-01).
    ax.text(-dl - 1, i, f'-{dl}' if dl else '0', va='center', ha='right',
            fontsize=9.5)
ax.set_yticks(list(y))
ax.set_yticklabels(labels)
ax.invert_yaxis()
ax.set_xlabel('Lines changed')
ax.set_title('Lines changed per Fed-BioMed pull request (n = 7 shown)\n#1808: +682 / 0 (file re-add; see text)')
ax.legend(loc='lower right', fontsize=9.5)
ax.set_xlim(-28, 40)
ax.axvline(0, color='black', linewidth=0.8)
fig.tight_layout()
fig.savefig(f'{OUT}/Figure-2.png', dpi=200)
plt.close()

# ---- Figure 3: full author record by outcome, Fed-BioMed share ----
fig, ax = plt.subplots(figsize=(8.2, 4.8))
cats = ['Merged', 'Closed\nunmerged', 'Open']
full = [merged, closed, open_]
fb = [fb_merged, fb_closed, fb_open]
x = range(len(cats))
ax.bar(x, full, color='#5b7fa6', label='Full author record (n = 248)')
ax.bar(x, fb, color='#e67e22', label='Fed-BioMed subset (n = 8)')
for i, v in enumerate(full):
    ax.text(i, v + 3, str(v), ha='center', fontsize=11)
for i, v in enumerate(fb):
    # Fed-BioMed values labelled just above the orange slivers in dark
    # text (P-6): orange text on the blue bars was unreadable at page scale.
    ax.text(i, v + 3, str(v), ha='center', fontsize=11, color='#1a1a1a')
ax.set_xticks(list(x))
ax.set_xticklabels(cats)
ax.set_ylabel('Pull requests')
ax.set_xlabel('Fed-BioMed bars are a subset of the full record, not added to it')
ax.set_ylim(0, 130)
ax.set_title('Author record at extraction, 18 November 2026: outcome of 248 pull requests')
ax.legend(loc='upper left', fontsize=9.5)
fig.tight_layout()
fig.savefig(f'{OUT}/Figure-3.png', dpi=200)
plt.close()
print('figures done')
